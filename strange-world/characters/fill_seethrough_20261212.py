#!/usr/bin/env python3
"""Hide small see-through gaps in thin cloth layers (Trellis aprons, lapels).

python3 fill_seethrough_20261212.py IN.glb OUT.glb   (cloth zone: 24%-80% of height, near-black faces only)
Renders face-ID views from around the model (z-buffer, /tmp/zrender), finds very dark triangles
that are visible but sit behind the outer cloth surface (seen through a gap), and repaints their
texture with the colour of the nearest visible outer cloth. Geometry is untouched.
"""
import sys, math, struct, subprocess, io
import numpy as np, trimesh, cv2
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
sc = trimesh.load(src, force="scene"); m = list(sc.geometry.values())[0]
tex = np.array(m.visual.material.baseColorTexture.convert("RGB")).copy(); TH, TW = tex.shape[:2]
uv = m.visual.uv
vc = m.visual.to_color().vertex_colors[:, :3].astype(float)
fcol = vc[m.faces].mean(1); lum = fcol @ [0.299, 0.587, 0.114]
lo, hi = m.vertices.min(0), m.vertices.max(0); H = hi[1] - lo[1]
cen = m.triangles_center
size = 900

def visible_faces(yaw, pitch):
    a, b = math.radians(yaw), math.radians(pitch)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    c = (lo + hi) / 2; p = (m.vertices - c) @ (Rx @ Ry).T
    s = size / (1.05 * H); sx = p[:, 0] * s + size / 2; sy = -p[:, 1] * s + size / 2
    ids = np.arange(len(m.faces)) + 1
    col = np.stack([(ids >> 16) & 255, (ids >> 8) & 255, ids & 255], 1).astype(np.float32)
    tri = np.stack([sx, sy, p[:, 2]], 1)[m.faces].reshape(len(m.faces), 9)
    buf = np.hstack([tri, col]).astype(np.float32)
    out = subprocess.run(["/tmp/zrender", str(size), str(size)], input=struct.pack("i", len(buf)) + buf.tobytes(), capture_output=True).stdout
    im = np.array(Image.open(io.BytesIO(out))).astype(np.int64)
    fid = (im[..., 0] << 16) + (im[..., 1] << 8) + im[..., 2] - 1
    fid[(im[..., 0] == 255) & (im[..., 1] == 0) & (im[..., 2] == 255)] = -1
    return fid, p

bad = {}
for yaw in range(0, 360, 30):
    for pitch in (0, -15, 15):
        fid, p = visible_faces(yaw, pitch)
        vis = np.unique(fid[fid >= 0])
        # depth of each visible face vs. the outermost surface along the view (per pixel neighbourhood)
        zf = p[m.faces][:, :, 2].mean(1)
        yrel = (cen[vis, 1] - lo[1]) / H
        dark = vis[(lum[vis] < 22) & (yrel > 0.24) & (yrel < 0.80)]
        for f in dark:
            ys, xs = np.where(fid == f)
            if len(xs) == 0: continue
            y0, y1, x0, x1 = max(ys.min()-6,0), min(ys.max()+7,size), max(xs.min()-6,0), min(xs.max()+7,size)
            ring = fid[y0:y1, x0:x1]; ring = ring[(ring >= 0) & (ring != f)]
            if len(ring) == 0: continue
            nb = np.unique(ring)
            outer = nb[(lum[nb] > 60) & (zf[nb] > zf[f] + 0.04 * H)]  # brighter cloth clearly in front of it
            if len(outer) >= 2:
                bad.setdefault(int(f), []).extend(outer.tolist())
print("see-through dark faces:", len(bad))
good = np.array([i for i in range(len(m.faces)) if lum[i] > 60])
from scipy.spatial import cKDTree
tree = cKDTree(cen[good])
painted = 0
for f, outer in bad.items():
    col = np.median(fcol[np.array(outer)], 0)  # colour of the cloth in front of the gap
    pts = np.array([[uv[v][0] * (TW - 1), (1 - uv[v][1]) * (TH - 1)] for v in m.faces[f]], np.int32)
    cv2.fillConvexPoly(tex, pts, tuple(int(c) for c in col)); cv2.polylines(tex, [pts], True, tuple(int(c) for c in col), 2)
    painted += 1
m.visual.material.baseColorTexture = Image.fromarray(tex)
sc.export(dst)
print("repainted", painted, "->", dst)
