#!/usr/bin/env python3
"""A Strange World · bake a standing pose into a plain model file · 2026-12-20

The rigged characters rest in an A-pose (arms held out). This writes a copy of a rigged GLB with the arms lowered,
as an ordinary unrigged model (no skeleton needed to show it), for shots where a character just stands.

Usage: python3 bake_stand_20261220.py RIGGED_OR_WALK.glb OUT.glb
"""
import sys, os
import numpy as np
from pygltflib import GLTF2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sw_char_20261220 import Char

src, dst = sys.argv[1], sys.argv[2]
ch = Char(src)
V = ch.verts(None).astype(np.float32)                              # arms lowered, everything else as modelled
g = GLTF2().load(src); blob = bytearray(g.binary_blob())
prim = g.meshes[0].primitives[0]


def write(acc_index, data):
    a = g.accessors[acc_index]; bv = g.bufferViews[a.bufferView]
    off = (bv.byteOffset or 0) + (a.byteOffset or 0); stride = bv.byteStride or 12
    assert a.componentType == 5126 and a.type == 'VEC3' and a.count == len(data)
    if stride == 12:
        blob[off:off + 12 * len(data)] = data.astype('<f4').tobytes()
    else:
        for i, row in enumerate(data.astype('<f4')):
            blob[off + i * stride:off + i * stride + 12] = row.tobytes()
    a.min = [float(x) for x in data.min(0)]; a.max = [float(x) for x in data.max(0)]


write(prim.attributes.POSITION, V)
if prim.attributes.NORMAL is not None:                               # normals follow the new pose
    F = ch.F; fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    vn = np.zeros_like(V)
    for k in range(3):
        np.add.at(vn, F[:, k], fn)
    vn /= np.linalg.norm(vn, axis=1, keepdims=True) + 1e-12
    write(prim.attributes.NORMAL, vn.astype(np.float32))
    g.accessors[prim.attributes.NORMAL].min = None; g.accessors[prim.attributes.NORMAL].max = None
prim.attributes.JOINTS_0 = None; prim.attributes.WEIGHTS_0 = None
mesh_node = [i for i, n in enumerate(g.nodes) if n.mesh is not None][0]
n = g.nodes[mesh_node]; n.skin = None; n.translation = None; n.rotation = None; n.scale = None; n.matrix = None
for other in g.nodes:                                                # lift the mesh out of the skeleton: a scene root may not have a parent
    if other.children and mesh_node in other.children:
        other.children = [c for c in other.children if c != mesh_node]
g.scenes[g.scene or 0].nodes = [mesh_node]                           # the mesh alone; the old bones stay in the file unused
g.animations = []; g.skins = []
g.set_binary_blob(bytes(blob)); g.save(dst)
lo, hi = V.min(0), V.max(0)
print('%s -> %s  height %.2f m  width %.2f m (was %.2f in the A-pose)  feet at y=%.3f' % (os.path.basename(src), os.path.basename(dst), hi[1] - lo[1], hi[0] - lo[0], ch.P[:, 0].max() - ch.P[:, 0].min(), lo[1]))
