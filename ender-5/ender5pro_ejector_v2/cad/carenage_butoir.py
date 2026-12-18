# /// script
# requires-python = ">=3.10"
# dependencies = ["manifold3d>=3.0", "numpy"]
# ///
"""Génère le carénage Micro Swiss NG REVO avec butoir intégré (stl/carenage_butoir.stl).

Usage :  uv run cad/carenage_butoir.py [--screw-to-tip 26] [--gap 2] ...

Le carénage d'origine (stl/REVO_FanShroud_NGR4010A_STL.stl) est repris tel quel. Une barre
de poussée est soudée sous sa face avant, sur l'extérieur du conduit d'air de la soufflante.
Les cotes d'accrochage sont relevées sur le maillage, puis le résultat est contrôlé :
carénage d'origine intact, conduit d'air inchangé, ajout imprimable sans support.

Repère (celui du fichier Micro Swiss, qui est aussi l'orientation d'impression) :
  x = X machine (droite, vu de face)
  y = Z machine (haut)
  z = vers l'avant de la machine ; la face arrière (z = 0) se pose sur le plateau d'impression
"""

import argparse
import math
import struct
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold, Mesh

ROOT = Path(__file__).resolve().parent.parent
PETG_DENSITY = 1.27  # g/cm3
FAN_HOLE_PITCH = 32.0
FAN_THICKNESS = 10.0
WALL_INSET = 0.5  # pénétration des ancrages dans les parois du carénage (épaisses de 1 à 1,2 mm)
RISE_PER_RUN = 1.1  # pente mini des dessous : 1,1 mm de montée par mm de débord (42° de la verticale)
MAX_OVERHANG_DEG = 50.0  # seuil du contrôle d'imprimabilité
GUARD_DEPTH = 16.5  # zone contrôlée derrière le pied du chanfrein ; plus loin, les bouches du conduit s'ouvrent


@dataclass
class Reference:
    """Cotes relevées sur le carénage d'origine."""

    z_front: float  # face avant
    fan_x: float  # centre du ventilateur, pris comme X de la buse
    fan_low_y: float  # vis basses du ventilateur
    fan_face_z: float  # face avant du ventilateur une fois monté
    bottom_y: float  # dessous du conduit avant
    chamfer_foot_z: float  # z où le chanfrein avant rejoint le dessous
    chamfer_slope: float  # dy/dz du chanfrein
    leg_left_x: float  # ancrages dans les angles bas des deux jambes du conduit
    leg_right_x: float

    def chamfer_y(self, z):
        return self.bottom_y + self.chamfer_slope * (z - self.chamfer_foot_z)


def load_stl(path):
    data = path.read_bytes()
    count = struct.unpack("<I", data[80:84])[0]
    if len(data) != 84 + 50 * count:
        raise SystemExit(f"{path.name} : STL binaire attendu")
    facet = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    corners = np.frombuffer(data, dtype=facet, count=count, offset=84)["v"].reshape(-1, 3)
    verts, index = np.unique(corners, axis=0, return_inverse=True)
    solid = Manifold(Mesh(vert_properties=verts, tri_verts=index.reshape(-1, 3).astype(np.uint32)))
    if solid.status().name != "NoError" or solid.is_empty():
        raise SystemExit(f"{path.name} : maillage non fermé ({solid.status()})")
    return solid


def write_stl(solid, path, title):
    mesh = solid.to_mesh()
    verts = np.asarray(mesh.vert_properties, dtype=np.float64)[:, :3]
    tris = verts[np.asarray(mesh.tri_verts)]
    normals = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    lengths = np.linalg.norm(normals, axis=1, keepdims=True)
    normals = np.divide(normals, lengths, out=np.zeros_like(normals), where=lengths > 0)
    facet = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    out = np.zeros(len(tris), dtype=facet)
    out["n"], out["v"] = normals, tris
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.write(title.encode("ascii").ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        f.write(out.tobytes())
    return len(tris)


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def prism_x(points_zy, x0, x1):
    """Extrude le long de x un profil donné en (z, y)."""
    points = np.array([(y, z) for z, y in points_zy], dtype=np.float64)
    turn = np.sum(points[:, 0] * np.roll(points[:, 1], -1) - np.roll(points[:, 0], -1) * points[:, 1])
    section = CrossSection([points if turn > 0 else points[::-1]])
    return Manifold.extrude(section, x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def contains(solid, point, size=0.2):
    h = size / 2
    probe = box(point[0] - h, point[0] + h, point[1] - h, point[1] + h, point[2] - h, point[2] + h)
    return (solid ^ probe).volume() > 0.99 * size**3


def crossings(section, axis, value):
    """Abscisses où la droite coord[axis] = value coupe les contours d'une section."""
    found = []
    for contour in section.to_polygons():
        p = np.asarray(contour)
        q = np.roll(p, -1, axis=0)
        a, b = p[:, axis] - value, q[:, axis] - value
        hit = (a > 0) != (b > 0)
        t = a[hit] / (a[hit] - b[hit])
        found += list(p[hit, 1 - axis] + t * (q[hit, 1 - axis] - p[hit, 1 - axis]))
    return sorted(found)


def signed_areas(section):
    areas = []
    for contour in section.to_polygons():
        p = np.asarray(contour)
        areas.append((0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]), p))
    return areas


def locate(shroud):
    z_front = shroud.bounding_box()[5]

    holes = []
    for area, p in signed_areas(shroud.slice(z_front - 12.0)):
        perimeter = np.sum(np.linalg.norm(np.roll(p, -1, axis=0) - p, axis=1))
        diameter = 2 * math.sqrt(abs(area) / math.pi)
        if area < 0 and 4 * math.pi * abs(area) / perimeter**2 > 0.95 and 2.5 < diameter < 3.3:
            holes.append(p.mean(axis=0))
    holes = np.array(holes)
    if len(holes) != 4:
        raise SystemExit(f"Trous du ventilateur introuvables ({len(holes)} trouvés au lieu de 4)")
    span = holes.max(axis=0) - holes.min(axis=0)
    if np.abs(span - FAN_HOLE_PITCH).max() > 0.3:
        raise SystemExit(f"Entraxe des vis du ventilateur inattendu : {span.round(2)}")
    fan_x, fan_low_y = holes[:, 0].mean(), holes[:, 1].min()

    # Plancher de la poche du ventilateur, sondé à côté d'une vis basse
    side = shroud.transform([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]])  # coupe à x constant : (z, y)
    floor_z = crossings(side.slice(-(holes[:, 0].max() + 1.5)), 1, fan_low_y - 1.5)[1]

    def outer_y(z):
        return crossings(shroud.slice(z), 0, fan_x)[0]

    bottom_y = outer_y(z_front - 10.0)
    za, zb = z_front - 5.0, z_front - 2.0
    slope = (outer_y(zb) - outer_y(za)) / (zb - za)
    foot_z = za - (outer_y(za) - bottom_y) / slope

    legs = crossings(shroud.slice(foot_z - 8.0), 1, bottom_y + WALL_INSET)
    return Reference(z_front, fan_x, fan_low_y, floor_z + FAN_THICKNESS, bottom_y, foot_z, slope,
                     legs[0] + WALL_INSET, legs[-1] - WALL_INSET)


def build_bumper(shroud, ref, p):
    """Barre de poussée et ses appuis. Retourne le solide et ses cotes."""
    tip_y = ref.fan_low_y - p.screw_to_tip
    y0, y1 = tip_y + p.gap, tip_y + p.gap + p.bar_height
    z_front = ref.z_front + p.protrusion
    z_tip_back = z_front - p.tip_depth
    x0, x1 = ref.fan_x - p.blade_left, ref.fan_x + p.blade_right
    anchor_y = ref.bottom_y + WALL_INSET

    # Profil central en (z, y) : son bord arrière reste dans l'épaisseur des parois du conduit
    ramp_z = ref.z_front - 0.3
    ramp = (ramp_z, ref.chamfer_y(ramp_z) + WALL_INSET + 0.1)
    knee_z = ref.chamfer_foot_z + 0.5
    knee = (knee_z, ref.chamfer_y(knee_z) + WALL_INSET + 0.1)
    heel = (ref.chamfer_foot_z - 4.2, anchor_y)
    toe = (z_front - p.bottom_depth, y0)

    if p.protrusion > p.front_clearance - 3:
        raise SystemExit(f"Dépassement {p.protrusion} mm trop grand pour {p.front_clearance} mm libres devant "
                         "le ventilateur (3 mm de marge exigés).")
    if y0 > ref.bottom_y - 1.0:
        raise SystemExit(f"La barre ne dépasserait pas sous le carénage : réduire --gap sous "
                         f"{ref.bottom_y - 1.0 - tip_y:.1f} mm.")
    if y1 > ramp[1] - 2.0:
        raise SystemExit("Barre trop haute pour le chanfrein du carénage : réduire --bar-height.")
    if toe[0] - heel[0] < RISE_PER_RUN * (anchor_y - y0) or toe[0] > z_tip_back:
        raise SystemExit("--bottom-depth incompatible avec un dessous imprimable sans support.")

    xm0, xm1 = max(x0, ref.leg_left_x), min(x1, ref.leg_right_x)
    front_top, front_bottom = (z_front, y1), (z_front, y0)
    parts = [prism_x([front_bottom, front_top, ramp, knee, toe], xm0, xm1), prism_x([knee, heel, toe], xm0, xm1)]
    anchors = [(xm0, anchor_y, heel[0]), (xm1, anchor_y, heel[0]), (ref.fan_x, anchor_y, heel[0])]

    # Débords latéraux : pyramide dont la pointe part de l'angle bas d'une jambe du conduit
    apex_z = z_tip_back
    for tip_x, leg_x in ((x0, ref.leg_left_x), (x1, ref.leg_right_x)):
        run = abs(tip_x - leg_x)
        if abs(tip_x - ref.fan_x) <= abs(leg_x - ref.fan_x):
            continue
        apex = (leg_x, anchor_y, min(heel[0], z_tip_back - RISE_PER_RUN * max(run, anchor_y - y0, y1 - anchor_y)))
        end = [(x, y, z) for x in (tip_x, leg_x) for y in (y0, y1) for z in (z_tip_back, z_front)]
        parts.append(Manifold.hull_points(np.array(end + [apex], dtype=np.float64)))
        if apex[2] < ref.chamfer_foot_z - GUARD_DEPTH + 1.0:
            limit = abs(leg_x - ref.fan_x) + (z_tip_back - ref.chamfer_foot_z + GUARD_DEPTH - 1.0) / RISE_PER_RUN
            raise SystemExit(f"Débord latéral trop grand pour être imprimé sans support : {limit:.0f} mm au plus "
                             "de chaque côté de la buse.")
        anchors.append(apex)
        apex_z = min(apex_z, apex[2])

    for point in anchors:
        if not contains(shroud, point):
            raise SystemExit(f"Ancrage hors de la matière du carénage en {np.round(point, 2)} : "
                             "réduire --blade-left / --blade-right.")

    bumper = parts[0]
    for part in parts[1:]:
        bumper += part
    if bumper.is_empty() or min(part.volume() for part in parts) <= 0:
        raise SystemExit("Butoir vide : profil dégénéré")
    return bumper, {"tip_y": tip_y, "y0": y0, "y1": y1, "z_front": z_front, "x0": x0, "x1": x1,
                    "z_min": min(apex_z, heel[0]), "y_max": ramp[1]}


def duct_cavities(shroud, bumper, ref):
    """Volumes d'air du conduit situés dans l'emprise du butoir, à ne pas remplir."""
    sb, bb = shroud.bounding_box(), bumper.bounding_box()
    lo = (min(sb[0], bb[0]) - 5, bb[1] - 2, ref.chamfer_foot_z - GUARD_DEPTH)
    hi = (max(sb[3], bb[3]) + 5, bb[4] + 1, bb[5] + 5)
    inside = Manifold()
    for piece in (box(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2]) - shroud).decompose():
        pb = piece.bounding_box()
        # L'air extérieur touche un côté, le dessous ou l'avant de la boîte ; le conduit, non
        if pb[0] > lo[0] + 0.01 and pb[3] < hi[0] - 0.01 and pb[1] > lo[1] + 0.01 and pb[5] < hi[2] - 0.01:
            inside += piece
    return inside


def hole_area(section):
    return sum(-area for area, _ in signed_areas(section) if area < 0)


def duct_sections(solid, ref):
    """Sections d'air du conduit sur quelques plans de coupe, pour comparer avant et après."""
    side = solid.transform([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]])
    across = [hole_area(side.slice(-(ref.fan_x + dx))) for dx in (-20, -10, 0, 10, 20)]
    along = [hole_area(solid.slice(ref.chamfer_foot_z + dz)) for dz in (-6, -3, 1, 4)]
    return np.array(across + along)


def unsupported_area(solid, z0, z1, layer):
    """Surface de chaque couche qui dépasse de la précédente de plus que MAX_OVERHANG_DEG."""
    reach = layer * math.tan(math.radians(MAX_OVERHANG_DEG))
    levels = np.arange(z0, z1, layer)
    below = solid.slice(levels[0] - layer)
    areas = []
    for z in levels:
        current = solid.slice(z)
        areas.append((current - below.offset(reach)).area())
        below = current
    return levels, np.array(areas)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--screw-to-tip", type=float, default=26.0,
                    help="hauteur entre le centre des vis basses du ventilateur et la pointe de buse (mm)")
    ap.add_argument("--fan-to-nozzle", type=float, default=35.0,
                    help="distance horizontale entre les têtes de vis du ventilateur et la buse (mm)")
    ap.add_argument("--front-clearance", type=float, default=10.0,
                    help="espace libre devant le ventilateur, tête à Y=0 (mm)")
    ap.add_argument("--gap", type=float, default=2.0, help="garde entre le bas du butoir et la pointe de buse (mm)")
    ap.add_argument("--bar-height", type=float, default=8.0, help="hauteur de la face de poussée (mm)")
    ap.add_argument("--blade-left", type=float, default=40.0, help="débord de la barre à gauche de la buse (mm)")
    ap.add_argument("--blade-right", type=float, default=40.0, help="débord de la barre à droite de la buse (mm)")
    ap.add_argument("--protrusion", type=float, default=5.0, help="avancée de la barre devant la face avant (mm)")
    ap.add_argument("--tip-depth", type=float, default=3.0, help="épaisseur de la barre à ses extrémités (mm)")
    ap.add_argument("--bottom-depth", type=float, default=10.0, help="profondeur de la face inférieure de la barre (mm)")
    ap.add_argument("--layer", type=float, default=0.16, help="hauteur de couche du contrôle d'imprimabilité (mm)")
    ap.add_argument("--source", type=Path, default=ROOT / "stl" / "REVO_FanShroud_NGR4010A_STL.stl")
    ap.add_argument("-o", "--output", type=Path, default=ROOT / "stl" / "carenage_butoir.stl")
    p = ap.parse_args()

    shroud = load_stl(p.source)
    ref = locate(shroud)
    bumper, d = build_bumper(shroud, ref, p)
    cavities = duct_cavities(shroud, bumper, ref)
    added = (bumper - shroud) - cavities
    result = shroud + added

    # Contrôles
    if result.status().name != "NoError" or len(result.decompose()) != 1:
        raise SystemExit("Solide invalide ou en plusieurs morceaux")
    if (shroud - result).volume() > 0.01 or abs(result.volume() - shroud.volume() - added.volume()) > 0.01:
        raise SystemExit("Le carénage d'origine a été entamé")
    if result.genus() != shroud.genus():
        raise SystemExit(f"Une ouverture a été bouchée ou créée (genre {result.genus()} au lieu de {shroud.genus()})")
    if not contains(cavities, (ref.fan_x, ref.bottom_y + 4.0, ref.chamfer_foot_z - 1.5)):
        raise SystemExit("Conduit d'air non repéré")
    before, after = duct_sections(shroud, ref), duct_sections(result, ref)
    if np.abs(after - before).max() > 0.05:
        raise SystemExit(f"Section du conduit d'air modifiée : {before.round(1)} -> {after.round(1)}")
    ab = added.bounding_box()
    if ab[4] > d["y_max"] + 0.05 or ab[2] < d["z_min"] - 0.05 or ab[1] < d["y0"] - 1e-6 or ab[5] > d["z_front"] + 1e-6:
        raise SystemExit(f"Matière ajoutée hors de la zone prévue : {np.round(ab, 2)}")
    z0 = d["z_min"] - 2 * p.layer
    _, hang_before = unsupported_area(shroud, z0, d["z_front"], p.layer)
    levels, hang_after = unsupported_area(result, z0, d["z_front"], p.layer)
    extra = np.clip(hang_after - hang_before, 0, None)
    if extra.max() > 0.5:
        worst = levels[extra.argmax()]
        raise SystemExit(f"Le butoir ajoute un surplomb de {extra.max():.1f} mm2 à z = {worst:.2f} mm")

    count = write_stl(result, p.output, "carenage_butoir - Micro Swiss NGR4010A + butoir")
    size = np.subtract(result.bounding_box()[3:], result.bounding_box()[:3])
    front = p.fan_to_nozzle + d["z_front"] - ref.fan_face_z
    print(f"STL écrit : {p.output} ({count} triangles)")
    print(f"Encombrement : {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm (hauteur d'impression {size[2]:.1f} mm)")
    print(f"Volume : {result.volume() / 1000:.1f} cm3, dont {added.volume() / 1000:.1f} cm3 ajoutés "
          f"(environ {added.volume() / 1000 * PETG_DENSITY:.0f} g en PETG plein)")
    print(f"Bas du butoir : {p.gap:.1f} mm au-dessus de la pointe de buse, "
          f"{shroud.bounding_box()[1] - d['y0']:.1f} mm sous le point le plus bas du carénage d'origine")
    print(f"Face de poussée : {p.blade_left + p.blade_right:.0f} x {p.bar_height:.0f} mm, "
          f"{d['z_front'] - ref.fan_face_z:.1f} mm devant la face du ventilateur")
    print(f"Contrôles : carénage d'origine intact, sections du conduit d'air inchangées, "
          f"surplomb ajouté {extra.max():.2f} mm2 au plus par couche de {p.layer} mm")
    print(f"ejector.cfg : butoir_gauche {p.blade_left:.1f}, butoir_droite {p.blade_right:.1f}, "
          f"butoir_avant {front:.1f} au plus (moins la hauteur des têtes de vis ; à mesurer)")


if __name__ == "__main__":
    main()
