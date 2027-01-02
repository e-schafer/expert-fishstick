# /// script
# requires-python = ">=3.10"
# dependencies = ["manifold3d>=3.0", "numpy", "pillow"]
# ///
"""Rendu 3D du butoir monté sur la tête (plans/butoir_monte.png).

Usage :  uv run cad/vue_montage.py [--screw-to-tip 26] [--fan-to-nozzle 35]

Le butoir est le STL réel (stl/butoir_tete.stl). La tête Micro Swiss NG REVO, le
BLTouch et le portique sont des volumes simplifiés, placés d'après les cotes relevées
et la notice : ils situent le butoir, ils ne sont pas à l'échelle exacte.

Repère : origine à la pointe de buse, X vers la droite, Y vers l'arrière, Z vers le haut.
"""

import argparse
import math
import struct
from pathlib import Path

import numpy as np
from manifold3d import Manifold
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FAN_HALF = 20.0
FAN_HALF_PITCH = 16.0
BUMPER_DEPTH = 6.0
SUPERSAMPLE = 2


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl_y(radius, y0, y1, cx, cz):
    return Manifold.cylinder(y1 - y0, radius).rotate([90, 0, 0]).translate([cx, y1, cz])


def cyl_z(radius, z0, z1, cx=0.0, cy=0.0, radius_top=-1.0):
    return Manifold.cylinder(z1 - z0, radius, radius_top).translate([cx, cy, z0])


def cyl_x(radius, x0, x1, cy, cz):
    return Manifold.cylinder(x1 - x0, radius).rotate([0, 90, 0]).translate([x0, cy, cz])


def triangles(solid):
    mesh = solid.to_mesh()
    verts = np.asarray(mesh.vert_properties, dtype=np.float64)[:, :3]
    return verts[np.asarray(mesh.tri_verts)]


def read_stl(path):
    data = path.read_bytes()
    count = struct.unpack("<I", data[80:84])[0]
    raw = np.frombuffer(data, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), count=count, offset=84)
    return raw["v"].astype(np.float64)


def build_scene(p):
    fan_cz = p.screw_to_tip + FAN_HALF_PITCH
    fan_y = -p.fan_to_nozzle
    glass_z = -p.z_push
    front_y = fan_y - BUMPER_DEPTH

    # STL (u, v, w) -> machine (X, Y, Z) = (u, fan_y - w, v + fan_cz)
    stl = read_stl(p.stl)
    bumper = np.stack([stl[..., 0], fan_y - stl[..., 2], stl[..., 1] + fan_cz], axis=-1)

    fan = box(-FAN_HALF, FAN_HALF, fan_y, fan_y + 10, fan_cz - FAN_HALF, fan_cz + FAN_HALF)
    fan -= cyl_y(18.5, fan_y - 1, fan_y + 8, 0, fan_cz)
    shroud = box(-22, 22, fan_y + 10, 12, fan_cz - 22, fan_cz + 22)
    shroud += (box(-22, 22, fan_y + 10, 12, fan_cz - 23, fan_cz - 22) + box(-9, 9, -9, 9, 7, 8)).hull()
    screws = Manifold()
    for sx in (-1, 1):
        for sz in (-1, 1):
            screws += cyl_y(2.75, fan_y - 3.2, fan_y - 1.2, sx * FAN_HALF_PITCH, fan_cz + sz * FAN_HALF_PITCH)

    solids = [
        ("verre", box(-123.5, 111.5, -117.5, 117.5, glass_z - 4, glass_z), (170, 205, 232)),
        ("plateau", box(-123.5, 111.5, -117.5, 117.5, glass_z - 7, glass_z - 4), (70, 70, 74)),
        ("piece", box(4, 36, front_y - 30, front_y, glass_z, glass_z + 20), (92, 176, 112)),
        ("ventilateur", fan, (54, 54, 60)),
        ("moyeu", cyl_y(9, fan_y + 1, fan_y + 8, 0, fan_cz), (95, 95, 102)),
        ("carenage", shroud, (72, 74, 82)),
        ("vis", screws, (205, 205, 210)),
        ("soufflante", box(22, 33, fan_y + 11, 16, fan_cz - 20, fan_cz + 20), (56, 58, 64)),
        ("turbine", cyl_x(15, 33, 34, -4, fan_cz), (34, 34, 38)),
        ("corps de chauffe", cyl_z(5.5, 4, 15), (150, 150, 156)),
        ("buse", cyl_z(0.6, 0, 4, radius_top=3.2), (205, 165, 60)),
        ("bltouch", box(-50, -38, -20, -8, 9, 45), (228, 228, 222)),
        ("pointe", cyl_z(1.0, 4.5, 9, -44, -14), (245, 245, 245)),
        ("support bltouch", box(-52, -22, -20, 14, 45, 49), (200, 48, 42)),
        ("platine", box(-34, 34, 12, 17, 30, 100), (176, 179, 184)),
        ("profile x", box(-150, 150, 17, 37, 58, 78), (74, 74, 80)),
        ("galets", cyl_y(11.5, 22, 32, -20, 86) + cyl_y(11.5, 22, 32, 20, 86) + cyl_y(11.5, 22, 32, 0, 50), (28, 28, 30)),
        ("extrudeur", box(-18, 18, -12, 12, fan_cz + 22, fan_cz + 50), (186, 189, 194)),
        ("moteur", Manifold.cube([42, 20, 42], True).rotate([-25, 0, 0]).translate([0, -20, fan_cz + 52]), (60, 60, 66)),
    ]
    scene = [("butoir", bumper, (245, 158, 11))] + [(name, triangles(s), color) for name, s, color in solids]
    return scene, {"fan_cz": fan_cz, "fan_y": fan_y, "glass_z": glass_z, "front_y": front_y}


class View:
    def __init__(self, azim, elev, target, mm_per_px, size):
        az, el = math.radians(azim), math.radians(elev)
        self.cam = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        self.right = np.cross([0, 0, 1], self.cam)
        self.right /= np.linalg.norm(self.right)
        self.up = np.cross(self.cam, self.right)
        self.target = np.array(target, dtype=np.float64)
        self.mm_per_px = mm_per_px
        self.size = size

    def project(self, pts, scale=1):
        rel = np.asarray(pts, dtype=np.float64) - self.target
        w, h = self.size
        x = (rel @ self.right) / self.mm_per_px + w / 2
        y = h / 2 - (rel @ self.up) / self.mm_per_px
        return np.stack([x * scale, y * scale], axis=-1), rel @ self.cam

    def render(self, scene):
        s = SUPERSAMPLE
        w, h = self.size[0] * s, self.size[1] * s
        img = np.full((h, w, 3), 255.0)
        zbuf = np.full((h, w), -np.inf)
        nbuf = np.zeros((h, w, 3))
        ids = np.full((h, w), -1)
        key = self.cam * 0.55 + self.up * 0.6 - self.right * 0.55
        key /= np.linalg.norm(key)

        for obj, (_, tris, color) in enumerate(scene):
            normals = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
            lengths = np.linalg.norm(normals, axis=1)
            keep = (lengths > 1e-12) & ((normals @ self.cam) > 0)
            tris, normals = tris[keep], normals[keep] / lengths[keep, None]
            xy, depth = self.project(tris, s)
            shade = 0.34 + 0.5 * np.clip(normals @ key, 0, 1) + 0.16 * np.clip(normals @ self.cam, 0, 1)
            for t in range(len(tris)):
                (x0, y0), (x1, y1), (x2, y2) = xy[t]
                c0, c1 = max(int(min(x0, x1, x2)), 0), min(int(max(x0, x1, x2)) + 1, w)
                r0, r1 = max(int(min(y0, y1, y2)), 0), min(int(max(y0, y1, y2)) + 1, h)
                den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
                if c0 >= c1 or r0 >= r1 or abs(den) < 1e-9:
                    continue
                px, py = np.meshgrid(np.arange(c0, c1) + 0.5, np.arange(r0, r1) + 0.5)
                b0 = ((y1 - y2) * (px - x2) + (x2 - x1) * (py - y2)) / den
                b1 = ((y2 - y0) * (px - x2) + (x0 - x2) * (py - y2)) / den
                b2 = 1 - b0 - b1
                d = b0 * depth[t, 0] + b1 * depth[t, 1] + b2 * depth[t, 2]
                hit = (b0 >= -1e-6) & (b1 >= -1e-6) & (b2 >= -1e-6) & (d > zbuf[r0:r1, c0:c1])
                zbuf[r0:r1, c0:c1][hit] = d[hit]
                img[r0:r1, c0:c1][hit] = np.array(color) * shade[t]
                nbuf[r0:r1, c0:c1][hit] = normals[t]
                ids[r0:r1, c0:c1][hit] = obj

        # Arêtes : changement d'objet, d'orientation ou saut de profondeur
        edge = np.zeros((h, w), dtype=bool)
        step = max(0.8, 6 * self.mm_per_px / s)
        for axis in (0, 1):
            a = [slice(None), slice(None)]
            b = [slice(None), slice(None)]
            a[axis], b[axis] = slice(0, -1), slice(1, None)
            a, b = tuple(a), tuple(b)
            same_dir = np.einsum("...i,...i", nbuf[a], nbuf[b]) > 0.9
            both = (ids[a] >= 0) & (ids[b] >= 0)
            jump = np.zeros_like(same_dir)
            jump[both] = np.abs(zbuf[a][both] - zbuf[b][both]) > step
            found = (ids[a] != ids[b]) | (both & (~same_dir | jump))
            edge[a] |= found
        img[edge] *= 0.22
        picture = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        return picture.resize(self.size, Image.LANCZOS)


def font(size, bold=False):
    for name in (("arialbd.ttf", "DejaVuSans-Bold.ttf") if bold else ("arial.ttf", "DejaVuSans.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def label(draw, view, origin, text, anchor, at, color=(20, 20, 20)):
    (ax, ay), _ = view.project(anchor)
    ax, ay = ax + origin[0], ay + origin[1]
    tx, ty = at[0] + origin[0], at[1] + origin[1]
    f = font(19)
    left, top, right, bottom = draw.textbbox((tx, ty), text, font=f)
    if left <= ax <= right:
        cx, cy = (left + right) / 2, (top - 4 if ay < top else bottom + 4)
    else:
        cx, cy = (left - 5 if ax < left else right + 5), (top + bottom) / 2
    draw.line([(cx, cy), (ax, ay)], fill=color, width=2)
    draw.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=color)
    draw.rectangle([left - 4, top - 3, right + 4, bottom + 3], fill=(255, 255, 255))
    draw.text((tx, ty), text, font=f, fill=color)


def dimension(draw, view, origin, text, a, b, place="right", color=(190, 30, 30)):
    pts, _ = view.project([a, b])
    (x0, y0), (x1, y1) = pts + np.array(origin)
    length = math.hypot(x1 - x0, y1 - y0)
    nx, ny = (y1 - y0) / length * 9, -(x1 - x0) / length * 9
    draw.line([(x0, y0), (x1, y1)], fill=color, width=3)
    for x, y in ((x0, y0), (x1, y1)):
        draw.line([(x - nx, y - ny), (x + nx, y + ny)], fill=color, width=3)
    f = font(20, bold=True)
    left, top, right, bottom = draw.textbbox((0, 0), text, font=f)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    tx, ty = {
        "right": (max(x0, x1) + 14, my - (top + bottom) / 2),
        "left": (min(x0, x1) - 14 - right, my - (top + bottom) / 2),
        "above": (mx - right / 2, min(y0, y1) - 14 - bottom),
        "below": (mx - right / 2, max(y0, y1) + 14 - top),
    }[place]
    draw.rectangle([tx + left - 3, ty + top - 2, tx + right + 3, ty + bottom + 2], fill=(255, 255, 255))
    draw.text((tx, ty), text, font=f, fill=color)


def extension(draw, view, origin, a, b):
    pts, _ = view.project([a, b])
    draw.line([tuple(pts[0] + origin), tuple(pts[1] + origin)], fill=(150, 150, 150), width=1)


def LABELS_MAIN(fan_cz, fan_y, glass_z, front_y, bar_z):
    orange = (176, 96, 0)
    return [
        ("Butoir (pièce imprimée)", (-40, front_y, bar_z + 4), (30, 640), orange),
        ("Cadre vissé sur les 4 vis du ventilateur", (-18.5, fan_y - 3, fan_cz + 8), (20, 330), orange),
        ("Ventilateur avant 4010", (0, fan_y + 2, fan_cz), (40, 250), None),
        ("Moteur d'extrudeur", (0, -28, fan_cz + 62), (120, 40), None),
        ("BLTouch", (-50, -14, 30), (60, 470), None),
        ("Profilé X", (110, 17, 68), (880, 180), None),
        ("Soufflante", (28, fan_y + 11, fan_cz + 10), (880, 330), None),
        ("Pièce poussée vers l'avant", (20, front_y - 30, glass_z + 12), (640, 840), None),
        ("Plateau en verre", (85, 20, glass_z), (900, 580), None),
    ]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--screw-to-tip", type=float, default=26.0,
                    help="hauteur entre les vis basses du ventilateur et la pointe de buse (mm)")
    ap.add_argument("--fan-to-nozzle", type=float, default=35.0,
                    help="distance horizontale entre la face du ventilateur et la buse (mm)")
    ap.add_argument("--z-push", type=float, default=1.0, help="hauteur de la buse pendant la poussée (mm)")
    ap.add_argument("--stl", type=Path, default=ROOT / "stl" / "butoir_tete.stl")
    ap.add_argument("-o", "--output", type=Path, default=ROOT / "plans" / "butoir_monte.png")
    p = ap.parse_args()

    scene, d = build_scene(p)
    fan_cz, fan_y, glass_z, front_y = d["fan_cz"], d["fan_y"], d["glass_z"], d["front_y"]
    bumper = scene[0][1]
    bar_z = float(bumper[..., 2].min())
    x_side = float(bumper[..., 0].max())

    main_view = View(-106, 20, (-4, -22, 40), 0.2, (1100, 900))
    side_view = View(0, 0, (0, -24, 34), 0.11, (760, 900))
    canvas = Image.new("RGB", (1900, 1060), (255, 255, 255))
    main_at, side_at = (10, 110), (1130, 110)
    canvas.paste(main_view.render(scene), main_at)
    canvas.paste(side_view.render([item for item in scene if item[0] != "piece"]), side_at)

    draw = ImageDraw.Draw(canvas)
    dark, grey = (20, 20, 20), (90, 90, 90)
    draw.text((20, 14), "Butoir monté sur la tête Micro Swiss NG REVO, en position de poussée", font=font(30, True), fill=dark)
    draw.text((20, 68), "Vue de l'avant gauche", font=font(22, True), fill=grey)
    draw.text((1140, 68), "Vue de côté, depuis la droite (avant de la machine à gauche)", font=font(22, True), fill=grey)
    draw.line([(1120, 60), (1120, 1010)], fill=(200, 200, 200), width=2)
    draw.text((20, 1022), "Butoir : STL réel. Tête, BLTouch et portique : volumes simplifiés placés d'après les cotes relevées "
              "(26 mm, 35 mm) et la notice ; ils ne sont pas à l'échelle exacte.", font=font(18), fill=grey)

    orange = (176, 96, 0)
    for text, anchor, at, color in LABELS_MAIN(fan_cz, fan_y, glass_z, front_y, bar_z):
        label(draw, main_view, main_at, text, anchor, at, color or dark)

    x = x_side
    label(draw, side_view, side_at, "Barre du butoir", (x, front_y + 2, bar_z + 5), (40, 560), orange)
    label(draw, side_view, side_at, "Cadre sur le ventilateur", (x, fan_y - 1.5, fan_cz + 6), (40, 200), orange)
    label(draw, side_view, side_at, "Buse", (x, 1.5, 2.5), (640, 600))
    label(draw, side_view, side_at, "Verre", (x, -62, glass_z - 2), (60, 760))
    extension(draw, side_view, side_at, (x, front_y, bar_z), (x, front_y, glass_z - 16))
    extension(draw, side_view, side_at, (x, 0, 0), (x, 0, glass_z - 16))
    extension(draw, side_view, side_at, (x, fan_y, fan_cz + FAN_HALF), (x, fan_y, fan_cz + FAN_HALF + 9))
    extension(draw, side_view, side_at, (x, front_y, fan_cz - FAN_HALF), (x, front_y, fan_cz + FAN_HALF + 9))
    extension(draw, side_view, side_at, (x, 0, 0), (x, -24, 0))
    extension(draw, side_view, side_at, (x, fan_y, bar_z), (x, -17, bar_z))
    dimension(draw, side_view, side_at, f"{-front_y:.0f} mm", (x, front_y, glass_z - 13), (x, 0, glass_z - 13), "above")
    dimension(draw, side_view, side_at, f"{fan_y - front_y:.0f} mm", (x, front_y, fan_cz + FAN_HALF + 6), (x, fan_y, fan_cz + FAN_HALF + 6), "above")
    dimension(draw, side_view, side_at, f"{bar_z - glass_z:.0f} mm", (x, front_y - 3, glass_z), (x, front_y - 3, bar_z), "left")
    dimension(draw, side_view, side_at, f"{bar_z:.0f} mm", (x, -20, 0), (x, -20, bar_z), "right")
    dimension(draw, side_view, side_at, f"{-glass_z:.0f} mm", (x, 7, glass_z), (x, 7, 0), "right")

    p.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(p.output)
    print(f"Image écrite : {p.output}")


if __name__ == "__main__":
    main()
