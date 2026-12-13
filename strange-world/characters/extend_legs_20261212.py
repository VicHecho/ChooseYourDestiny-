#!/usr/bin/env python3
"""Close the gap between separate lower-leg pieces and a coat or dress (Trellis output).

python3 extend_legs_20261212.py IN.glb OUT.glb [--inside 0.07]

Trellis builds long coats and dresses as one shell and the shins as separate pieces that stop
at, or just below, the hem. This finds every piece that reaches the floor (other than the main
body), measures the hem height directly above it, and stretches the top band of the leg upward
so it ends `inside` (fraction of height) above the hem, hidden inside the garment. Texture
coordinates are untouched, so only the hidden band stretches.
"""
import sys
import numpy as np, trimesh
from trimesh.graph import connected_component_labels

src, dst = sys.argv[1], sys.argv[2]
inside = float(sys.argv[sys.argv.index("--inside") + 1]) if "--inside" in sys.argv else 0.07

scene = trimesh.load(src, force="scene")
name, mesh = list(scene.geometry.items())[0]
V, F = mesh.vertices.copy(), mesh.faces

welded = trimesh.Trimesh(V.copy(), F.copy(), process=False)
welded.merge_vertices(merge_tex=True, merge_norm=True, digits_vertex=5)
lab = connected_component_labels(welded.face_adjacency, node_count=len(F))
ids, counts = np.unique(lab, return_counts=True)
main = ids[np.argmax(counts)]
lo, hi = V.min(0), V.max(0)
H = hi[1] - lo[1]
main_v = np.unique(F[lab == main])

for k in ids:
    if k == main:
        continue
    vi = np.unique(F[lab == k])
    pv = V[vi]
    if pv[:, 1].min() - lo[1] > 0.03 * H or len(vi) < 50:
        continue  # not a leg reaching the floor
    x0, x1 = pv[:, 0].min(), pv[:, 0].max()
    z0, z1 = pv[:, 2].min(), pv[:, 2].max()
    pad = 0.02 * H
    mv = V[main_v]
    over = mv[(mv[:, 0] > x0 - pad) & (mv[:, 0] < x1 + pad) & (mv[:, 2] > z0 - pad) & (mv[:, 2] < z1 + pad)]
    if not len(over):
        continue
    hem = over[:, 1].min()
    top = pv[:, 1].max()
    target = hem + inside * H
    if top >= target:
        print(f"piece {k}: already reaches {((top-lo[1])/H):.2f} (hem {((hem-lo[1])/H):.2f}), left as is")
        continue
    band = 0.06 * H
    y0 = top - band
    sel = vi[V[vi, 1] > y0]
    t = (V[sel, 1] - y0) / band
    V[sel, 1] += t * (target - top)
    print(f"piece {k}: leg top {((top-lo[1])/H):.2f} -> {((target-lo[1])/H):.2f} (hem at {((hem-lo[1])/H):.2f})")

mesh.vertices = V
scene.export(dst)
print("saved", dst)
