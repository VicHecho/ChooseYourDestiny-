#!/usr/bin/env python3
"""A Strange World · quick character renderer for storyboards · 2026-12-20

Loads one of the rigged character files (Meshy rig, Mixamo skeleton) with its walk or run clip,
poses it at any moment of the clip (or standing with the arms lowered), and draws it as a full-frame
picture with a see-through background. Flat-shaded, orthographic, lit like a night scene: good enough
to judge framing and timing, not a final render (that is vork's job on the Mac mini).

Needs: numpy, opencv, pygltflib, Pillow, and the tiny rasterizer built from zrender_20261212.c:
    gcc -O3 -o /tmp/zrender strange-world/characters/zrender_20261212.c
"""
import io, math, struct, subprocess
import numpy as np
import cv2
from PIL import Image
from pygltflib import GLTF2

ZRENDER = '/tmp/zrender'


def quat_m(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def axis_rot(axis, deg):
    a = np.array(axis, float); a /= np.linalg.norm(a); t = math.radians(deg)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


class Char:
    def __init__(self, glb):
        g = GLTF2().load(glb); blob = g.binary_blob(); self.g = g

        def acc(i):
            a = g.accessors[i]; bv = g.bufferViews[a.bufferView]
            comp = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[a.componentType]
            n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a.type]
            size = n * np.dtype(comp).itemsize; stride = bv.byteStride or size
            off = (bv.byteOffset or 0) + (a.byteOffset or 0)
            raw = np.frombuffer(blob, dtype=np.uint8, count=stride * (a.count - 1) + size, offset=off)
            if stride == size:
                out = raw.view(comp).reshape(a.count, n)
            else:
                out = np.stack([raw[k * stride:k * stride + size].view(comp) for k in range(a.count)])
            out = out.astype(np.float64 if comp == np.float32 else np.int64)
            if a.normalized and comp != np.float32:
                out = out / np.iinfo(comp).max
            return out

        nn = len(g.nodes)
        self.names = [n.name or '' for n in g.nodes]
        self.parent = [-1] * nn
        for i, n in enumerate(g.nodes):
            for c in (n.children or []):
                self.parent[c] = i
        self.T0 = np.array([n.translation or [0, 0, 0] for n in g.nodes], float)
        self.R0 = np.array([n.rotation or [0, 0, 0, 1] for n in g.nodes], float)
        self.S0 = np.array([n.scale or [1, 1, 1] for n in g.nodes], float)
        order, seen = [], set()

        def visit(i):
            if i in seen:
                return
            if self.parent[i] >= 0:
                visit(self.parent[i])
            seen.add(i); order.append(i)
        for i in range(nn):
            visit(i)
        self.order = order
        skin = g.skins[0]; self.joints = skin.joints
        self.ibm = acc(skin.inverseBindMatrices).reshape(-1, 4, 4).transpose(0, 2, 1)
        prim = g.meshes[0].primitives[0]
        self.P = acc(prim.attributes.POSITION); self.Ph = np.c_[self.P, np.ones(len(self.P))]
        self.J = acc(prim.attributes.JOINTS_0).astype(int); self.W = acc(prim.attributes.WEIGHTS_0)
        self.F = acc(prim.indices).reshape(-1, 3).astype(int)
        uv = acc(prim.attributes.TEXCOORD_0)
        img = g.images[0]; bv = g.bufferViews[img.bufferView]
        tex = np.array(Image.open(io.BytesIO(blob[bv.byteOffset or 0:(bv.byteOffset or 0) + bv.byteLength])).convert('RGB'))
        th, tw = tex.shape[:2]
        col = tex[np.clip((uv[:, 1] * (th - 1)).astype(int), 0, th - 1), np.clip((uv[:, 0] * (tw - 1)).astype(int), 0, tw - 1)].astype(float)
        self.fcol = col[self.F].mean(1)
        # animation clip
        self.chan = []; self.dur = 0.0
        if g.animations:
            a = g.animations[0]
            for ch in a.channels:
                s = a.samplers[ch.sampler]; t = acc(s.input)[:, 0]; v = acc(s.output)
                self.chan.append((ch.target.node, ch.target.path, t, v)); self.dur = max(self.dur, float(t[-1]))
        self.hips = self.names.index('mixamorig:Hips')
        bind = self._skin(self._world(self.T0, self.R0))
        self.ground = float(bind[:, 1].min()); self.height = float(bind[:, 1].max() - self.ground)
        w0 = self._world(self.T0, self.R0)
        self._stand = {}
        for bone, ax, deg in (('mixamorig:LeftArm', [0, 0, 1], -30), ('mixamorig:RightArm', [0, 0, 1], 30)):
            i = self.names.index(bone); rw = w0[i][:3, :3]; rw = rw / np.linalg.norm(rw, axis=0)
            self._stand[i] = axis_rot(rw.T @ np.array(ax, float), deg)

    def _world(self, T, R, extra=None):
        W = [None] * len(self.names)
        for i in self.order:
            M = np.eye(4); Rm = quat_m(R[i])
            if extra and i in extra:
                Rm = Rm @ extra[i]
            M[:3, :3] = Rm * self.S0[i][None, :]; M[:3, 3] = T[i]
            W[i] = M if self.parent[i] < 0 else W[self.parent[i]] @ M
        return W

    def _skin(self, W):
        Jm = np.stack([W[j] @ self.ibm[k] for k, j in enumerate(self.joints)])
        out = np.zeros((len(self.P), 4))
        for k in range(4):
            out += self.W[:, k:k + 1] * np.einsum('nij,nj->ni', Jm[self.J[:, k]], self.Ph)
        return out[:, :3]

    def verts(self, t=None):
        """Vertices in metres. t = seconds into the clip (it loops); None = standing, arms lowered. Always kept on the spot."""
        if t is None or not self.chan:
            return self._skin(self._world(self.T0, self.R0, self._stand))
        t = t % self.dur
        T, R = self.T0.copy(), self.R0.copy()
        for node, path, ts, v in self.chan:
            k = int(np.clip(np.searchsorted(ts, t) - 1, 0, len(ts) - 2)); f = (t - ts[k]) / max(1e-9, ts[k + 1] - ts[k]); f = min(1.0, max(0.0, f))
            if path == 'rotation':
                q0, q1 = v[k], v[k + 1]
                if np.dot(q0, q1) < 0:
                    q1 = -q1
                q = q0 + f * (q1 - q0); R[node] = q / np.linalg.norm(q)
            elif path == 'translation':
                T[node] = v[k] + f * (v[k + 1] - v[k])
        T[self.hips][0] = self.T0[self.hips][0]; T[self.hips][2] = self.T0[self.hips][2]     # walk on the spot
        return self._skin(self._world(T, R))

    def draw(self, V, yaw=0.0, pitch=0.0, px_per_m=500.0, origin=(960, 1000), size=(1920, 1080), ss=2,
             moon=(0.42, 0.50, 0.70), key=0.75, amb=0.30, rim_col=(120, 150, 210), rim=0.9):
        """Full-frame picture (premultiplied RGB float32, alpha float32). origin = where the point on the ground under the hips lands, in pixels."""
        a, b = math.radians(yaw), math.radians(pitch)
        Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
        Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
        Rm = Rx @ Ry
        p = (V - np.array([self.T0[self.hips][0] * 0, self.ground, 0.0])) @ Rm.T
        tri = p[self.F]; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        n[n[:, 2] < 0] *= -1                                         # shade both sides the same way
        L = np.array([-0.45, 0.55, 0.70]); L /= np.linalg.norm(L)
        kd = np.clip(n @ L, 0, 1); edge = np.clip(1.0 - n[:, 2], 0, 1) ** 3
        base = self.fcol * np.array(moon)[None, :] * (amb + key * kd)[:, None]
        colr = np.clip(base + rim * edge[:, None] * np.array(rim_col, float)[None, :], 0, 254)
        colr[(colr[:, 0] > 250) & (colr[:, 1] < 5) & (colr[:, 2] > 250)] = (250, 6, 250)        # never the key colour
        s = px_per_m * ss; w, h = size[0] * ss, size[1] * ss
        sx = p[:, 0] * s + origin[0] * ss; sy = -p[:, 1] * s + origin[1] * ss
        buf = np.hstack([np.stack([sx, sy, p[:, 2]], 1)[self.F].reshape(len(self.F), 9), colr]).astype(np.float32)
        out = subprocess.run([ZRENDER, str(w), str(h)], input=struct.pack('i', len(buf)) + buf.tobytes(), capture_output=True).stdout
        hdr = out.index(b'255\n') + 4
        im = np.frombuffer(out, dtype=np.uint8, offset=hdr).reshape(h, w, 3)
        alpha = ~((im[:, :, 0] == 255) & (im[:, :, 1] == 0) & (im[:, :, 2] == 255))
        rgb = im.astype(np.float32) * alpha[:, :, None]
        if ss > 1:
            rgb = cv2.resize(rgb, size, interpolation=cv2.INTER_AREA); al = cv2.resize(alpha.astype(np.float32), size, interpolation=cv2.INTER_AREA)
        else:
            al = alpha.astype(np.float32)
        return rgb, al


def over(frame, layer, opacity=1.0):
    """Put a draw() result on a frame (uint8 RGB), in place."""
    rgb, al = layer
    ys, xs = np.where(al.max(axis=1) > 0)[0], np.where(al.max(axis=0) > 0)[0]
    if len(ys) == 0:
        return frame
    y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
    a = al[y0:y1, x0:x1, None] * opacity
    frame[y0:y1, x0:x1] = np.clip(frame[y0:y1, x0:x1] * (1 - a) + rgb[y0:y1, x0:x1] * opacity, 0, 255).astype(np.uint8)
    return frame


if __name__ == '__main__':                                           # contact sheet to check the facing and the clips
    import sys
    C = sys.argv[1]
    sheet = np.full((1080 * 2, 1920 * 2, 3), 24, np.uint8)
    O = (960, 1000)
    tests = [('SW-P02', 'walk', 0.0, 0, 0, 480, O), ('SW-P02', 'walk', 0.26, 90, 0, 480, O), ('SW-P02', 'walk', 0.52, 180, 0, 480, O), ('SW-P02', 'run', 0.2, 90, 0, 480, O),
             ('SW-P01', 'walk', None, 0, 0, 440, O), ('SW-P01', 'walk', 0.3, 0, -18, 440, O), ('SW-P03', 'walk', None, -25, 0, 520, O), ('SW-H01', 'walk', 0.4, 0, 0, 480, O)]
    cache = {}
    for k, (tag, clip, t, yaw, pitch, ppm, org) in enumerate(tests):
        key = (tag, clip)
        if key not in cache:
            cache[key] = Char('%s/%s/%s-%s-20261212.glb' % (C, tag, tag, clip))
        ch = cache[key]
        fr = np.full((1080, 1920, 3), (18, 22, 36), np.uint8)
        over(fr, ch.draw(ch.verts(t), yaw=yaw, pitch=pitch, px_per_m=ppm, origin=org))
        x = (k % 4) * 480; y = (k // 4) * 1080
        sheet[y:y + 1080, x:x + 480] = fr[:, org[0] - 240:org[0] + 240]
        print(tag, clip, 't', t, 'height %.2f m' % ch.height, 'ground %.3f' % ch.ground, 'clip %.3f s' % ch.dur)
    Image.fromarray(sheet[:, :1920]).save(sys.argv[2])
