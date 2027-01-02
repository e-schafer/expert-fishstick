# /// script
# requires-python = ">=3.10"
# dependencies = ["manifold3d>=3.0", "numpy"]
# ///
"""Génère le butoir de tête (stl/butoir_tete.stl) pour l'Ender 5 Pro + Micro Swiss NG REVO.

Usage :  uv run cad/butoir_tete.py [--screw-to-tip 26] [--gap 2] ...

Repère de la pièce (aussi celui du STL, prêt à imprimer à plat) :
  u = X machine (droite, vu de face)
  v = Z machine (haut)
  w = vers l'avant de la machine ; w = 0 est la face plaquée sur le ventilateur
Origine : centre du ventilateur 4010 du hotend.
"""

import argparse
import math
import struct
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold

FAN_SIZE = 40.0
FAN_HOLE_PITCH = 32.0
PETG_DENSITY = 1.27  # g/cm3


def rect(u0, v0, u1, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def circle(cu, cv, d, segments=72):
    r = d / 2
    return [
        (cu + r * math.cos(2 * math.pi * i / segments), cv + r * math.sin(2 * math.pi * i / segments))
        for i in range(segments)
    ]


def prism(contour, w0, w1):
    section = CrossSection([np.array(contour, dtype=np.float64)])
    return Manifold.extrude(section, w1 - w0).translate([0, 0, w0])


def build(p):
    half_fan = FAN_SIZE / 2
    half_pitch = FAN_HOLE_PITCH / 2

    tip_v = -half_pitch - p.screw_to_tip
    bar_v0 = tip_v + p.gap
    bar_v1 = bar_v0 + p.bar_height
    bar_u0 = -p.blade_left - p.fan_dx
    bar_u1 = p.blade_right - p.fan_dx

    cbore_bottom_v = -half_pitch - p.cbore_d / 2
    if bar_v1 > cbore_bottom_v - 2:
        raise SystemExit(
            f"Barre trop haute ({bar_v1:.1f}) : elle recouvrirait les vis basses du ventilateur. "
            "Augmenter --screw-to-tip ou réduire --bar-height / --gap."
        )
    if p.protrusion > p.front_clearance - 3:
        raise SystemExit(
            f"Dépassement {p.protrusion} mm trop grand pour {p.front_clearance} mm libres devant le "
            "ventilateur (3 mm de marge exigés)."
        )
    if not p.plate_t < p.apron_t < p.protrusion:
        raise SystemExit("Il faut plate_t < apron_t < protrusion : la barre doit rester la surface la plus avancée.")
    if bar_u0 > -half_fan or bar_u1 < half_fan:
        raise SystemExit("La barre doit être au moins aussi large que le ventilateur.")

    frame = rect(-half_fan, -half_fan, half_fan, half_fan)
    apron = [(bar_u0, bar_v0 + 1), (bar_u1, bar_v0 + 1), (half_fan, -half_fan), (-half_fan, -half_fan)]
    bar = rect(bar_u0, bar_v0, bar_u1, bar_v1)

    body = prism(frame, 0, p.plate_t) + prism(apron, 0, p.apron_t) + prism(bar, 0, p.protrusion)

    cuts = prism(circle(0, 0, p.opening_d), -1, p.protrusion + 1)
    for su in (-1, 1):
        for sv in (-1, 1):
            cu, cv = su * half_pitch, sv * half_pitch
            cuts += prism(circle(cu, cv, p.hole_d, 36), -1, p.protrusion + 1)
            cuts += prism(circle(cu, cv, p.cbore_d, 48), p.cbore_land, p.protrusion + 1)
    part = body - cuts

    expected_min = (min(bar_u0, -half_fan), bar_v0, 0.0)
    expected_max = (max(bar_u1, half_fan), half_fan, p.protrusion)
    check(part, expected_min, expected_max)
    return part, {"tip_v": tip_v, "bar_v0": bar_v0, "bar_v1": bar_v1, "bar_u0": bar_u0, "bar_u1": bar_u1}


def check(part, expected_min, expected_max):
    if part.is_empty() or part.status().name != "NoError":
        raise SystemExit(f"Solide invalide : {part.status()}")
    # 1 ouverture ventilateur + 4 trous de vis
    if part.genus() != 5:
        raise SystemExit(f"Topologie inattendue (genre {part.genus()}, attendu 5)")
    bbox = part.bounding_box()
    for got, want in zip(bbox, (*expected_min, *expected_max)):
        if abs(got - want) > 1e-3:
            raise SystemExit(f"Encombrement inattendu : {bbox} au lieu de {expected_min + expected_max}")


def write_stl(part, path):
    mesh = part.to_mesh()
    verts = np.asarray(mesh.vert_properties, dtype=np.float64)[:, :3]
    tris = np.asarray(mesh.tri_verts)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.write(b"butoir_tete - Ender 5 Pro / Micro Swiss NG REVO".ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        for a, b, c in verts[tris]:
            n = np.cross(b - a, c - a)
            norm = np.linalg.norm(n)
            n = n / norm if norm else n
            f.write(struct.pack("<12fH", *n, *a, *b, *c, 0))
    return len(tris)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--screw-to-tip", type=float, default=26.0,
                    help="hauteur entre le centre des vis basses du ventilateur et la pointe de buse (mm)")
    ap.add_argument("--front-clearance", type=float, default=10.0,
                    help="espace libre devant le ventilateur, tête à Y=0 (mm)")
    ap.add_argument("--gap", type=float, default=2.0, help="garde entre le bas du butoir et la pointe de buse (mm)")
    ap.add_argument("--bar-height", type=float, default=8.0, help="hauteur de la barre de poussée (mm)")
    ap.add_argument("--blade-left", type=float, default=52.0, help="débord de la barre à gauche de la buse (mm)")
    ap.add_argument("--blade-right", type=float, default=40.0, help="débord de la barre à droite de la buse (mm)")
    ap.add_argument("--fan-dx", type=float, default=0.0,
                    help="position X du centre du ventilateur par rapport à la buse (mm, + = droite)")
    ap.add_argument("--protrusion", type=float, default=6.0, help="dépassement total devant le ventilateur (mm)")
    ap.add_argument("--plate-t", type=float, default=3.0, help="épaisseur du cadre sur le ventilateur (mm)")
    ap.add_argument("--apron-t", type=float, default=4.0, help="épaisseur du voile entre cadre et barre (mm)")
    ap.add_argument("--opening-d", type=float, default=37.0, help="diamètre de l'ouverture du ventilateur (mm)")
    ap.add_argument("--hole-d", type=float, default=3.4, help="diamètre de passage des vis (mm)")
    ap.add_argument("--cbore-d", type=float, default=6.5, help="diamètre du lamage des têtes de vis (mm)")
    ap.add_argument("--cbore-land", type=float, default=1.2, help="épaisseur restante sous la tête de vis (mm)")
    ap.add_argument("-o", "--output", type=Path,
                    default=Path(__file__).resolve().parent.parent / "stl" / "butoir_tete.stl")
    p = ap.parse_args()

    part, d = build(p)
    n_tris = write_stl(part, p.output)

    volume_cm3 = part.volume() / 1000
    print(f"STL écrit : {p.output} ({n_tris} triangles)")
    print(f"Encombrement : {d['bar_u1'] - d['bar_u0']:.1f} x {FAN_SIZE / 2 - d['bar_v0']:.1f} x {p.protrusion:.1f} mm")
    print(f"Volume : {volume_cm3:.1f} cm3, environ {volume_cm3 * PETG_DENSITY:.0f} g en PETG plein")
    print(f"Bas du butoir : {p.gap:.1f} mm au-dessus de la pointe de buse")
    print(f"Barre : de {-d['bar_u0'] - p.fan_dx:.1f} mm à gauche à {d['bar_u1'] + p.fan_dx:.1f} mm à droite de la buse")


if __name__ == "__main__":
    main()
