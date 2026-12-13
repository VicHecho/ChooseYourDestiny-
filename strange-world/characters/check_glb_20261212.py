#!/usr/bin/env python3
"""Check a character GLB against the recipe and render a preview sheet.

python3 check_glb_20261212.py SW-P02/SW-P02-body-20261212.glb [--coat]

Reports: meshes, triangles (target < 20,000), texture size (target 2048), height.
Fused-limb test: horizontal slices through the arms (expect 3 separate shapes: torso + 2 arms)
and through the lower legs (expect 2). Writes <name>-preview.png (front, side, back).
"""
import sys, math
import numpy as np, trimesh
from PIL import Image, ImageDraw

path = sys.argv[1]
scene = trimesh.load(path, force="scene")
meshes = [g for g in scene.dump()] if hasattr(scene, "dump") else [scene]
mesh = trimesh.util.concatenate(meshes)
tex = None
for g in meshes:
    mat = getattr(g.visual, "material", None)
    img = getattr(mat, "baseColorTexture", None) or getattr(mat, "image", None)
    if img is not None:
        tex = img.size
print(f"meshes: {len(meshes)}  triangles: {len(mesh.faces):,}  texture: {tex}")

# Up axis: glTF is Y-up. Normalise so feet are at 0.
v = mesh.vertices.copy()
lo, hi = v.min(0), v.max(0)
H = hi[1] - lo[1]
print(f"height units: {H:.3f}  width: {hi[0]-lo[0]:.3f}  depth: {hi[2]-lo[2]:.3f}")

def pieces(frac):
    y = lo[1] + H * frac
    sec = mesh.section(plane_origin=[0, y, 0], plane_normal=[0, 1, 0])
    if sec is None:
        return 0, []
    planar, _ = sec.to_2D()
    polys = [p for p in planar.polygons_full if p.area > 1e-5 * H * H]
    xs = sorted(round(p.centroid.x, 3) for p in polys)
    return len(polys), xs

for label, frac, want in [("arms (65%)", 0.65, 3), ("arms (58%)", 0.58, 3), ("lower legs (12%)", 0.12, 2), ("shins (20%)", 0.20, 2)]:
    n, xs = pieces(frac)
    flag = "OK" if n >= want else "CHECK"
    print(f"slice {label}: {n} separate shapes (want {want}) {flag}")

# Preview: painter's algorithm with per-face colour from the texture.
try:
    vc = mesh.visual.to_color().vertex_colors[:, :3].astype(float)
except Exception:
    vc = np.full((len(mesh.vertices), 3), 180.0)
fc = vc[mesh.faces].mean(1)
light = np.array([0.3, 0.5, 1.0]); light /= np.linalg.norm(light)

def view(angle_deg, size=600):
    a = math.radians(angle_deg)
    R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    p = (mesh.vertices - (lo + hi) / 2) @ R.T
    n = mesh.face_normals @ R.T
    s = size * 0.9 / H
    xy = np.c_[p[:, 0] * s + size / 2, -p[:, 1] * s + size / 2]
    z = p[mesh.faces][:, :, 2].mean(1)
    shade = np.clip(0.35 + 0.65 * (n @ light), 0.2, 1.0)
    im = Image.new("RGB", (size, size), (128, 128, 128))
    d = ImageDraw.Draw(im)
    for i in np.argsort(z):
        if n[i, 2] <= 0:
            continue
        col = tuple(int(c) for c in np.clip(fc[i] * shade[i], 0, 255))
        d.polygon([tuple(xy[j]) for j in mesh.faces[i]], fill=col)
    return im

out = Image.new("RGB", (1800, 600))
for k, ang in enumerate([0, 90, 180]):
    out.paste(view(ang), (k * 600, 0))
prev = path.rsplit(".", 1)[0] + "-preview.png"
out.save(prev)
print("preview:", prev)
