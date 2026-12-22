#!/usr/bin/env python3
"""Recolour the hidden inside of a skirt/coat so it doesn't show as dark patches when the rig moves.
Edits only the texture inside the GLB (rig, weights and animations are kept).

python3 fix_inner_cloth_20261212.py IN.glb OUT.glb [ymin ymax]   (fractions of height, default 0.15 0.62)

1. Renders face-ID views of the bind pose from all around (z-buffer, /tmp/zrender).
2. Faces never seen from outside, inside the cloth band, and dark = inner cloth.
3. Each gets the median colour of the nearest visible cloth faces, painted into the texture.
"""
import sys, io, math, struct, subprocess
import numpy as np, cv2
from pygltflib import GLTF2
from PIL import Image
from scipy.spatial import cKDTree

src, dst = sys.argv[1], sys.argv[2]
ymin, ymax = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.15, 0.62)
g = GLTF2().load(src); blob = bytearray(g.binary_blob())

def acc(i):
    a = g.accessors[i]; bv = g.bufferViews[a.bufferView]
    comp = {5126: np.float32, 5123: np.uint16, 5125: np.uint32}[a.componentType]
    n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a.type]
    off = (bv.byteOffset or 0) + (a.byteOffset or 0); item = np.dtype(comp).itemsize * n
    stride = bv.byteStride or item
    if stride == item:
        return np.frombuffer(bytes(blob), comp, a.count * n, off).reshape(a.count, n).astype(float)
    return np.array([np.frombuffer(bytes(blob), comp, n, off + k * stride) for k in range(a.count)], float)

prim = g.meshes[0].primitives[0]
V = acc(prim.attributes.POSITION); F = acc(prim.indices).astype(int).reshape(-1, 3); UV = acc(prim.attributes.TEXCOORD_0)
img = g.images[0]; ibv = g.bufferViews[img.bufferView]
o = ibv.byteOffset or 0
tex = np.array(Image.open(io.BytesIO(bytes(blob[o:o + ibv.byteLength]))).convert("RGB"))
TH, TW = tex.shape[:2]
ti = np.clip((UV[:, 1] * (TH - 1)).astype(int), 0, TH - 1); tj = np.clip((UV[:, 0] * (TW - 1)).astype(int), 0, TW - 1)
vcol = tex[ti, tj].astype(float); fcol = vcol[F].mean(1); lum = fcol @ [0.299, 0.587, 0.114]
lo, hi = V.min(0), V.max(0); H = hi[1] - lo[1]; cen = V[F].mean(1); yrel = (cen[:, 1] - lo[1]) / H
size = 1000
seen = np.zeros(len(F), bool)
for yaw in range(0, 360, 20):
    for pitch in (-35, -15, 0, 15):
        a, b = math.radians(yaw), math.radians(pitch)
        Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
        Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
        p = (V - (lo + hi) / 2) @ (Rx @ Ry).T
        s = size / (1.1 * H); sx = p[:, 0] * s + size / 2; sy = -p[:, 1] * s + size / 2
        ids = np.arange(len(F)) + 1
        col = np.stack([(ids >> 16) & 255, (ids >> 8) & 255, ids & 255], 1).astype(np.float32)
        buf = np.hstack([np.stack([sx, sy, p[:, 2]], 1)[F].reshape(len(F), 9), col]).astype(np.float32)
        out = subprocess.run(["/tmp/zrender", str(size), str(size)], input=struct.pack("i", len(buf)) + buf.tobytes(), capture_output=True).stdout
        im = np.array(Image.open(io.BytesIO(out))).astype(np.int64)
        fid = (im[..., 0] << 16) + (im[..., 1] << 8) + im[..., 2] - 1
        fid[(im[..., 0] == 255) & (im[..., 1] == 0) & (im[..., 2] == 255)] = -1
        seen[np.unique(fid[fid >= 0])] = True
inner = np.where(~seen & (yrel > ymin) & (yrel < ymax) & (lum < 55))[0]
src_faces = np.where(seen & (yrel > ymin) & (yrel < ymax) & (lum > 55))[0]
print(f"faces {len(F)}, seen from outside {seen.sum()}, dark inner cloth faces {len(inner)}")
tree = cKDTree(cen[src_faces])
for f in inner:
    _, nn = tree.query(cen[f], k=8)
    c = np.median(fcol[src_faces[nn]], 0) * 0.85  # a touch darker: it's the inside
    pts = np.array([[UV[v][0] * (TW - 1), UV[v][1] * (TH - 1)] for v in F[f]], np.int32)
    cv2.fillConvexPoly(tex, pts, tuple(int(x) for x in c)); cv2.polylines(tex, [pts], True, tuple(int(x) for x in c), 2)

png = io.BytesIO(); Image.fromarray(tex).save(png, "PNG"); new = png.getvalue()
# Replace the image bytes and shift every later bufferView.
delta = len(new) - ibv.byteLength
pad = (-(len(blob) + delta)) % 4
blob[o:o + ibv.byteLength] = new
for bv in g.bufferViews:
    if bv is not ibv and (bv.byteOffset or 0) > o:
        bv.byteOffset += delta
ibv.byteLength = len(new)
blob += b"\x00" * pad
g.buffers[0].byteLength = len(blob)
g.set_binary_blob(bytes(blob))
g.save_binary(dst)
print("saved", dst)
