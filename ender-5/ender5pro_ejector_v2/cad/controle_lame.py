# /// script
# requires-python = ">=3.10"
# dependencies = ["manifold3d>=3.0", "numpy"]
# ///
"""Contrôle les STL de l'éjecteur à lame (stl/lame/*.stl).

Usage :  uv run cad/controle_lame.py [--plateau 200] [stl ...]

Pour chaque pièce : maillage fermé et manifold, un seul solide, pièce posée en z = 0,
encombrement compatible avec le plateau, surface de première couche, surplombs de plus
de 50° par rapport à la verticale (hors première couche), volume et masse en PETG.
Code de sortie 1 si une pièce échoue.
"""

import argparse
import struct
import sys
from pathlib import Path

import numpy as np
from manifold3d import Manifold, Mesh

ROOT = Path(__file__).resolve().parent.parent
PETG_DENSITY = 1.27  # g/cm3
MAX_OVERHANG_DEG = 50.0
OVERHANG_TOLERANCE_MM2 = 1.0  # facettes de cylindres
FIRST_LAYER_Z = 0.2


def load_stl(path: Path) -> tuple[np.ndarray, np.ndarray]:
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 80)[0] if len(data) >= 84 else -1
    if len(data) == 84 + 50 * n:
        rec = np.frombuffer(data, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), offset=84)
        tris = rec["v"].astype(np.float64)
    else:
        coords = [list(map(float, line.split()[1:4])) for line in data.decode().splitlines() if line.strip().startswith("vertex")]
        tris = np.array(coords, dtype=np.float64).reshape(-1, 3, 3)
    keys = np.round(tris.reshape(-1, 3), 5)
    verts, inverse = np.unique(keys, axis=0, return_inverse=True)
    return verts, inverse.reshape(-1, 3)


def check(path: Path, bed: float) -> bool:
    verts, faces = load_stl(path)
    manifold = Manifold(Mesh(vert_properties=verts.astype(np.float32), tri_verts=faces.astype(np.uint32)))
    problems = []
    status = manifold.status().name
    if status != "NoError":
        problems.append(f"maillage invalide ({status})")
    parts = len(manifold.decompose())
    if parts != 1:
        problems.append(f"{parts} solides")

    lo, hi = verts.min(axis=0), verts.max(axis=0)
    size = hi - lo
    if abs(lo[2]) > 1e-3:
        problems.append(f"z min = {lo[2]:.3f} (pièce non posée)")
    if (size > bed).any():
        problems.append(f"encombrement {size.round(1).tolist()} > {bed} mm")

    tri = verts[faces]
    cross = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    area = np.linalg.norm(cross, axis=1) / 2
    nz = cross[:, 2] / np.maximum(np.linalg.norm(cross, axis=1), 1e-12)
    zmin_face = tri[:, :, 2].min(axis=1)
    bottom = (nz < -0.999) & (zmin_face < 1e-3) & (tri[:, :, 2].max(axis=1) < 1e-3)
    first_layer = area[bottom].sum()
    over = (nz < -np.sin(np.radians(MAX_OVERHANG_DEG))) & (zmin_face > FIRST_LAYER_Z)
    overhang = area[over].sum()
    if overhang > OVERHANG_TOLERANCE_MM2:
        problems.append(f"surplomb > {MAX_OVERHANG_DEG:.0f}° : {overhang:.1f} mm²")
    if first_layer < 50:
        problems.append(f"première couche trop petite : {first_layer:.0f} mm²")

    volume = manifold.volume() / 1000.0
    verdict = "OK " if not problems else "ÉCHEC"
    print(f"{verdict} {path.name:<24} {size[0]:6.1f} x {size[1]:6.1f} x {size[2]:5.1f} mm  "
          f"{volume:6.1f} cm3  {volume * PETG_DENSITY:6.1f} g (plein, PETG)  "
          f"1re couche {first_layer:6.0f} mm²  surplomb {overhang:4.1f} mm²  genre {manifold.genus()}")
    for p in problems:
        print(f"      - {p}")
    return not problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("stl", nargs="*", type=Path)
    ap.add_argument("--plateau", type=float, default=200.0, help="côté du volume d'impression du profil (mm)")
    args = ap.parse_args()
    files = args.stl or sorted((ROOT / "stl" / "lame").glob("*.stl"))
    if not files:
        print("aucun STL trouvé")
        return 1
    results = [check(f, args.plateau) for f in files]
    print(f"{sum(results)}/{len(results)} pièces conformes")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
