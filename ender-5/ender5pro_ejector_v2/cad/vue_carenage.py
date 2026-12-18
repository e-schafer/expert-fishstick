# /// script
# requires-python = ">=3.10"
# dependencies = ["manifold3d>=3.0", "numpy", "pillow"]
# ///
"""Rendu du carénage avec butoir intégré (plans/carenage_butoir.png).

Usage :  uv run cad/vue_carenage.py [--screw-to-tip 26] [--fan-to-nozzle 35]

Le carénage et le butoir sont les maillages réels (stl/). Le ventilateur, la buse, le
verre et la pièce poussée sont des volumes simplifiés, placés d'après les cotes relevées.
"""

import argparse
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True  # pas de __pycache__ dans cad/ pour les deux scripts importés ci-dessous
from manifold3d import Manifold
from PIL import Image, ImageDraw

from carenage_butoir import FAN_THICKNESS, load_stl, locate
from vue_montage import View, box, cyl_y, cyl_z, dimension, extension, font, label, triangles

ROOT = Path(__file__).resolve().parent.parent
GREY, ORANGE, DARK = (128, 136, 150), (245, 158, 11), (20, 20, 20)
ORANGE_TEXT = (176, 96, 0)


def to_machine(tris, ref, tip_y, nozzle_z):
    """Repère du STL -> repère machine : origine à la pointe de buse, Y vers l'arrière, Z vers le haut."""
    return np.stack([tris[..., 0] - ref.fan_x, nozzle_z - tris[..., 2], tris[..., 1] - tip_y], axis=-1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--screw-to-tip", type=float, default=26.0,
                    help="hauteur entre les vis basses du ventilateur et la pointe de buse (mm)")
    ap.add_argument("--fan-to-nozzle", type=float, default=35.0,
                    help="distance horizontale entre les têtes de vis du ventilateur et la buse (mm)")
    ap.add_argument("--screw-head", type=float, default=2.0, help="hauteur supposée des têtes de vis du ventilateur (mm)")
    ap.add_argument("--z-push", type=float, default=1.0, help="hauteur de la buse pendant la poussée (mm)")
    ap.add_argument("--source", type=Path, default=ROOT / "stl" / "REVO_FanShroud_NGR4010A_STL.stl")
    ap.add_argument("--stl", type=Path, default=ROOT / "stl" / "carenage_butoir.stl")
    ap.add_argument("-o", "--output", type=Path, default=ROOT / "plans" / "carenage_butoir.png")
    p = ap.parse_args()

    shroud, result = load_stl(p.source), load_stl(p.stl)
    ref = locate(shroud)
    bumper = Manifold()
    for piece in (result - shroud).decompose():
        if piece.volume() > 1:
            bumper += piece
    shroud_tris, bumper_tris = triangles(shroud), triangles(bumper)

    tip_y = ref.fan_low_y - p.screw_to_tip
    nozzle_z = ref.fan_face_z + p.screw_head - p.fan_to_nozzle
    bb = bumper.bounding_box()
    bar_z, bar_front, half = bb[1] - tip_y, bb[5] - nozzle_z, (bb[3] - bb[0]) / 2
    fan_front, fan_cz = nozzle_z - ref.fan_face_z, ref.fan_low_y + 16.0 - tip_y
    glass = -p.z_push

    fan = box(-20, 20, fan_front, fan_front + FAN_THICKNESS, fan_cz - 20, fan_cz + 20)
    fan -= cyl_y(18.5, fan_front - 1, fan_front + FAN_THICKNESS - 2, 0, fan_cz)
    machine = [
        ("carenage", to_machine(shroud_tris, ref, tip_y, nozzle_z), GREY),
        ("butoir", to_machine(bumper_tris, ref, tip_y, nozzle_z), ORANGE),
        ("ventilateur", triangles(fan), (52, 52, 58)),
        ("moyeu", triangles(cyl_y(9, fan_front + 1, fan_front + 8, 0, fan_cz)), (95, 95, 102)),
        ("buse", triangles(cyl_z(0.6, 0, 4, radius_top=3.2) + cyl_z(5.5, 4, 9)), (205, 165, 60)),
        ("verre", triangles(box(-118, 118, -150, 70, glass - 4, glass)), (170, 205, 232)),
        ("piece", triangles(box(2, 34, -bar_front - 30, -bar_front, glass, glass + 20)), (92, 176, 112)),
    ]
    base = result.bounding_box()[2]
    printing = [
        ("carenage", shroud_tris, GREY),
        ("butoir", bumper_tris, ORANGE),
        ("plateau", triangles(box(-75, 75, -75, 60, base - 3, base)), (200, 205, 212)),
    ]

    main_view = View(-108, 22, (-2, -14, 22), 0.19, (800, 820))
    side_view = View(0, 0, (0, -14, 26), 0.13, (520, 820))
    print_view = View(-58, 26, (0, -6, 20), 0.2, (550, 820))
    canvas = Image.new("RGB", (1900, 980), (255, 255, 255))
    main_at, side_at, print_at = (10, 110), (820, 110), (1345, 110)
    canvas.paste(main_view.render(machine), main_at)
    canvas.paste(side_view.render([item for item in machine if item[0] != "piece"]), side_at)
    canvas.paste(print_view.render(printing), print_at)

    draw = ImageDraw.Draw(canvas)
    grey = (90, 90, 90)
    draw.text((20, 14), "Carénage Micro Swiss NG REVO avec butoir intégré", font=font(30, True), fill=DARK)
    draw.text((20, 68), "Monté, en position de poussée", font=font(22, True), fill=grey)
    draw.text((830, 68), "Vue de côté (avant à gauche)", font=font(22, True), fill=grey)
    draw.text((1355, 68), "Orientation d'impression", font=font(22, True), fill=grey)
    for x in (814, 1340):
        draw.line([(x, 60), (x, 935)], fill=(200, 200, 200), width=2)
    draw.text((20, 945), "Carénage et butoir : maillages réels. Ventilateur, buse, verre et pièce : volumes simplifiés. "
              f"La position de la buse suppose des têtes de vis de {p.screw_head:.0f} mm ; elle est à vérifier sur la machine.",
              font=font(18), fill=grey)

    label(draw, main_view, main_at, "Butoir (matière ajoutée)", (-half + 6, -bar_front, bar_z + 4), (20, 640), ORANGE_TEXT)
    label(draw, main_view, main_at, "Carénage d'origine", (-30, fan_front + 16, fan_cz + 6), (20, 150))
    label(draw, main_view, main_at, "Ventilateur dans sa poche", (0, fan_front + 2, fan_cz), (20, 60))
    label(draw, main_view, main_at, "Pièce poussée vers l'avant", (20, -bar_front - 30, glass + 12), (430, 760))
    label(draw, main_view, main_at, "Plateau en verre", (80, 10, glass), (600, 520))
    label(draw, main_view, main_at, "Logement de la soufflante", (37, fan_front + 28, fan_cz - 5), (540, 110))

    x = bb[3] - ref.fan_x
    top = fan_cz + 20
    label(draw, side_view, side_at, "Butoir", (x, -bar_front + 2, bar_z + 5), (20, 520), ORANGE_TEXT)
    label(draw, side_view, side_at, "Buse", (x, 1.5, 2.5), (440, 540))
    extension(draw, side_view, side_at, (x, -bar_front, bar_z), (x, -bar_front, glass - 14))
    extension(draw, side_view, side_at, (x, 0, 0), (x, 0, glass - 14))
    extension(draw, side_view, side_at, (x, -bar_front, bar_z + 8), (x, -bar_front, top + 9))
    extension(draw, side_view, side_at, (x, fan_front, top), (x, fan_front, top + 9))
    extension(draw, side_view, side_at, (x, 0, 0), (x, -22, 0))
    dimension(draw, side_view, side_at, f"≈ {bar_front:.0f} mm", (x, -bar_front, glass - 11), (x, 0, glass - 11), "above")
    dimension(draw, side_view, side_at, f"{bar_front + fan_front:.1f} mm".replace(".", ","),
              (x, -bar_front, top + 6), (x, fan_front, top + 6), "above")
    dimension(draw, side_view, side_at, f"{bar_z - glass:.0f} mm", (x, -bar_front - 3, glass), (x, -bar_front - 3, bar_z), "left")
    dimension(draw, side_view, side_at, f"{bar_z:.0f} mm", (x, -18, 0), (x, -18, bar_z), "right")
    dimension(draw, side_view, side_at, f"{-glass:.0f} mm", (x, 7, glass), (x, 7, 0), "right")

    label(draw, print_view, print_at, "Butoir en haut, dessous à 45°", (bb[0] + 4, bb[1], bb[5] - 2), (20, 60), ORANGE_TEXT)
    label(draw, print_view, print_at, "Face arrière sur le plateau", (-30, -30, base), (20, 760))
    label(draw, print_view, print_at, "Supports sous ce plancher", (6, 12, 34.4), (290, 150))

    p.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(p.output)
    print(f"Image écrite : {p.output}")


if __name__ == "__main__":
    main()
