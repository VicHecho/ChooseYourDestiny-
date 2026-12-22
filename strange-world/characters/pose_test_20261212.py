#!/usr/bin/env python3
"""Pose a rigged Mixamo GLB with linear blend skinning and render it (checks the weights).

python3 pose_test_20261212.py rigged.glb out.png
Pose: arms lowered to the sides, left thigh forward, right thigh back, knees bent a little.
"""
import sys, math, struct, io, subprocess
import numpy as np
from pygltflib import GLTF2
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
g = GLTF2().load(src)
blob = g.binary_blob()

def acc(i):
    a = g.accessors[i]; bv = g.bufferViews[a.bufferView]
    comp = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[a.componentType]
    n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a.type]
    off = (bv.byteOffset or 0) + (a.byteOffset or 0)
    stride = bv.byteStride or n * np.dtype(comp).itemsize
    raw = np.frombuffer(blob, dtype=np.uint8, count=stride * (a.count - 1) + n * np.dtype(comp).itemsize, offset=off)
    out = np.lib.stride_tricks.as_strided(raw.view(comp) if stride == n * np.dtype(comp).itemsize else raw, shape=(a.count, n), strides=(stride, np.dtype(comp).itemsize)) if stride == n * np.dtype(comp).itemsize else np.array([np.frombuffer(blob, comp, n, off + k * stride) for k in range(a.count)])
    out = np.array(out, dtype=np.float64 if comp == np.float32 else np.int64)
    if a.normalized and comp != np.float32:
        out = out / np.iinfo(comp).max
    return out

def quat_m(q):
    x, y, z, w = q
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])

def local(n, extra=None):
    M = np.eye(4)
    if n.matrix: return np.array(n.matrix).reshape(4, 4).T
    R = quat_m(n.rotation or [0, 0, 0, 1])
    if extra is not None: R = R @ extra
    S = np.diag(n.scale or [1, 1, 1])
    M[:3, :3] = R @ S; M[:3, 3] = n.translation or [0, 0, 0]
    return M

def axis_rot(axis, deg):
    a = np.array(axis, float); a /= np.linalg.norm(a); t = math.radians(deg)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K

parent = {}
for i, n in enumerate(g.nodes):
    for c in (n.children or []): parent[c] = i
names = {i: (n.name or "") for i, n in enumerate(g.nodes)}

def world_mats(pose):
    W = {}
    def w(i):
        if i in W: return W[i]
        L = local(g.nodes[i], pose.get(names[i]))
        W[i] = (w(parent[i]) @ L) if i in parent else L
        return W[i]
    for i in range(len(g.nodes)): w(i)
    return W

skin = g.skins[0]; joints = skin.joints
ibm = acc(skin.inverseBindMatrices).reshape(-1, 4, 4).transpose(0, 2, 1)
prim = g.meshes[0].primitives[0]
P = acc(prim.attributes.POSITION); J = acc(prim.attributes.JOINTS_0).astype(int); Wt = acc(prim.attributes.WEIGHTS_0)
F = acc(prim.indices).reshape(-1, 3)
uv = acc(prim.attributes.TEXCOORD_0)
img = g.images[0]; bv = g.bufferViews[img.bufferView]
tex = np.array(Image.open(io.BytesIO(blob[bv.byteOffset or 0:(bv.byteOffset or 0) + bv.byteLength])).convert("RGB"))
TH, TW = tex.shape[:2]
col = tex[np.clip(((uv[:, 1]) * (TH - 1)).astype(int), 0, TH - 1), np.clip((uv[:, 0] * (TW - 1)).astype(int), 0, TW - 1)].astype(float)

def skinned(pose):
    W = world_mats(pose)
    Jm = np.stack([W[j] @ ibm[k] for k, j in enumerate(joints)])
    Ph = np.c_[P, np.ones(len(P))]
    out = np.zeros((len(P), 4))
    for k in range(4):
        out += Wt[:, k:k + 1] * np.einsum("nij,nj->ni", Jm[J[:, k]], Ph)
    return out[:, :3]

def render(V, yaw, size=520):
    lo, hi = V.min(0), V.max(0); H = hi[1] - lo[1]
    a = math.radians(yaw); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    p = (V - (lo + hi) / 2) @ R.T
    tri = p[F]; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    s = size * 0.9 / H; sx = p[:, 0] * s + size / 2; sy = -p[:, 1] * s + size / 2
    fc = col[F].mean(1) * np.clip(0.35 + 0.65 * np.abs(n[:, 2]), 0.2, 1)[:, None]
    buf = np.hstack([np.stack([sx, sy, p[:, 2]], 1)[F].reshape(len(F), 9), np.clip(fc, 0, 255)]).astype(np.float32)
    out = subprocess.run(["/tmp/zrender", str(size), str(size)], input=struct.pack("i", len(buf)) + buf.tobytes(), capture_output=True).stdout
    return Image.open(io.BytesIO(out))

# Bone local axes differ per rig; find each bone's local axis that points sideways (X in world) at bind.
W0 = world_mats({})
def local_axis(bone, world_axis):
    i = [k for k, v in names.items() if v == bone][0]
    Rw = W0[i][:3, :3]; Rw = Rw / np.linalg.norm(Rw, axis=0)
    return Rw.T @ np.array(world_axis, float)

pose = {
    "mixamorig:LeftArm": axis_rot(local_axis("mixamorig:LeftArm", [0, 0, 1]), -22),
    "mixamorig:RightArm": axis_rot(local_axis("mixamorig:RightArm", [0, 0, 1]), 22),
    "mixamorig:LeftUpLeg": axis_rot(local_axis("mixamorig:LeftUpLeg", [1, 0, 0]), -25),
    "mixamorig:RightUpLeg": axis_rot(local_axis("mixamorig:RightUpLeg", [1, 0, 0]), 15),
    "mixamorig:LeftLeg": axis_rot(local_axis("mixamorig:LeftLeg", [1, 0, 0]), 20),
    "mixamorig:RightLeg": axis_rot(local_axis("mixamorig:RightLeg", [1, 0, 0]), 25),
}
bind = skinned({}); posed = skinned(pose)
sheet = Image.new("RGB", (520 * 4, 520))
for k, (V, yaw) in enumerate([(bind, 0), (posed, 0), (posed, 90), (posed, 35)]):
    sheet.paste(render(V, yaw), (k * 520, 0))
sheet.save(dst); print("saved", dst)
