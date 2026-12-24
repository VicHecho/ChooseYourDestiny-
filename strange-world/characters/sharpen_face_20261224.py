#!/usr/bin/env python3
"""Put the detail of the approved front picture back onto a 3D character.   2026-12-24

  python3 sharpen_face_20261224.py RIGGED.glb FRONT.png MARKS.json OUT.glb [--check sheet.png]

Trellis models come back with a soft texture, and it shows in close-ups. This lines the model's head up with the picture it was
made from using matching points (eyes, nose, mouth, chin, head wrap) listed in MARKS.json, paints the picture's pixels onto everything that faces the camera, fades out toward the sides, and smooths the
shading so the head no longer looks cut from flat pieces. The shape and the skeleton are not touched. No cost, no AI model:
it only uses the picture Vic already approved.
"""
import argparse, io, json, math, struct, sys
import numpy as np
from PIL import Image
from scipy.ndimage import binary_closing, binary_fill_holes, gaussian_filter, map_coordinates, spline_filter, distance_transform_edt
from scipy.interpolate import RBFInterpolator

ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('front'); ap.add_argument('marks'); ap.add_argument('dst'); ap.add_argument('--check'); ap.add_argument('--size', type=int, default=4096); A = ap.parse_args()
b = open(A.src, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); bl = struct.unpack('<I', b[20 + n:24 + n])[0]; blob = bytearray(b[28 + n:28 + n + bl])
def acc(i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; ct = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); sz = np.dtype(ct).itemsize * k; st = v.get('byteStride') or sz
    return np.lib.stride_tricks.as_strided(np.frombuffer(bytes(blob[o:o + st * (a['count'] - 1) + sz]) + b'\0' * (st - sz), 'u1'), (a['count'], sz), (st, 1)).copy().view(ct).reshape(a['count'], k), o, st, k
pr = j['meshes'][0]['primitives'][0]; at = pr['attributes']; P = acc(at['POSITION'])[0].astype(float); UV = acc(at['TEXCOORD_0'])[0].astype(float); F = acc(pr['indices'])[0].reshape(-1, 3).astype(int); Nb, no, nst, _ = acc(at['NORMAL'])
iv = j['bufferViews'][j['images'][j['textures'][j['materials'][0]['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]['bufferView']]; tex0 = Image.open(io.BytesIO(bytes(blob[iv.get('byteOffset', 0):iv.get('byteOffset', 0) + iv['byteLength']]))).convert('RGB'); print('texture', tex0.size, 'verts', len(P), 'faces', len(F))
# smooth normals across the seams: vertices in the same place share one normal
key = np.round(P / 2e-4).astype(np.int64); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel(); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); S = np.zeros((inv.max() + 1, 3))
for k in range(3): np.add.at(S, inv[F[:, k]], fn)
S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-12; Ns = S[inv]; flip = np.sum(Ns * Nb, 1) < 0; print('normals disagreeing', flip.mean().round(3)); Ns[flip] = Nb[flip]
img = np.array(Image.open(A.front).convert('RGB')).astype(float); H, W = img.shape[:2]; bg = np.median(img[:40].reshape(-1, 3), 0); mask = np.abs(img - bg).max(2) > 26
full = binary_fill_holes(binary_closing(mask, iterations=7))
top = P[:, 1].max(); hx = P[P[:, 1] > top - 0.12][:, 0].mean(); K = json.load(open(A.marks)); PX, OX, OY, HW, HH = K.get('ruler', [2600.0, 350.0, 10.0, 700, 900]); HW, HH = int(HW), int(HH); LOW = (HH - OY) / PX   # LOW: how far below the top of the head this pass reaches
panel = lambda q: np.stack([(q[:, 0] - hx) * PX + OX, (top - q[:, 1]) * PX + OY], 1)
c0, c1, zm = K['picture_crop']; O = K.get('options', {})
box = np.zeros_like(mask); fb = O.get('face_box', [0, 0, 1e6, 1e6])
for q in (fb if isinstance(fb[0], list) else [fb]): k0, k1, k2, k3 = [int(v) for v in np.array(q) / zm + np.array([c0, c1, c0, c1])]; box[max(k1, 0):k3, max(k0, 0):k2] = True
mask = np.where(box, full, mask)   # inside the face, eyes and lens glare count as face even if they match the backdrop
warp = RBFInterpolator(np.array([a for a, _ in K['pairs']], float), np.array([[c0 + b[0] / zm, c1 + b[1] / zm] for _, b in K['pairs']]), kernel='thin_plate_spline', smoothing=3.0)
# soften the shading on the head: neighbouring normals are averaged a few times, which hides the flat pieces
E = np.unique(np.sort(np.vstack([inv[F[:, [0, 1]]], inv[F[:, [1, 2]]], inv[F[:, [2, 0]]]]), 1), axis=0); Q = np.zeros((inv.max() + 1, 3)); Q[inv] = P; hd = Q[:, 1] > top - O.get('smooth_to', 0.30); Sm = S.copy(); broad = S.copy()
for it in range(14):
    G = broad.copy(); np.add.at(G, E[:, 0], broad[E[:, 1]]); np.add.at(G, E[:, 1], broad[E[:, 0]]); broad = G / (np.linalg.norm(G, axis=1, keepdims=True) + 1e-12)
    if it == 2: Sm[hd] = broad[hd]
wrapz = hd & (Q[:, 1] > top - O.get('smooth_top', 0.12)); Sm[wrapz] = broad[wrapz]; Ns = np.where(flip[:, None], Ns, Sm[inv]); Nw = broad[inv]
zb = np.full((HH, HW), -9.)                                          # depth map of the head from the front
for f in np.where(P[F][:, :, 1].max(1) > top - LOW - 0.02)[0]:
    q = P[F[f]]; x, y = panel(q).T; a, b_, c, d_ = max(int(x.min()), 0), min(int(x.max()) + 1, HW - 1), max(int(y.min()), 0), min(int(y.max()) + 1, HH - 1)
    if a > b_ or c > d_: continue
    X_, Y_ = np.meshgrid(np.arange(a, b_ + 1), np.arange(c, d_ + 1)); d = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
    if abs(d) < 1e-9: continue
    a1 = ((X_ - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (Y_ - y[0])) / d; a2 = ((x[1] - x[0]) * (Y_ - y[0]) - (X_ - x[0]) * (y[1] - y[0])) / d; a0 = 1 - a1 - a2; k = (a0 >= -.01) & (a1 >= -.01) & (a2 >= -.01); zz = a0 * q[0, 2] + a1 * q[1, 2] + a2 * q[2, 2]; k &= zz > zb[Y_, X_]; zb[Y_[k], X_[k]] = zz[k]
gx_, gy_ = np.meshgrid(np.arange(HW), np.arange(HH)); near = warp(np.stack([gx_[::6, ::6].ravel(), gy_[::6, ::6].ravel()], 1).astype(float)).reshape(gx_[::6, ::6].shape + (2,)); look = lambda pt: np.stack([map_coordinates(near[..., k], [pt[:, 1] / 6, pt[:, 0] / 6], order=1, mode='nearest') for k in (0, 1)], 1)
ready = [spline_filter(img[..., k], order=3, mode='mirror') for k in range(3)]        # done once: doing it per triangle was very slow
N = A.size; T = np.array(tex0.resize((N, N), Image.LANCZOS)).astype(float); T0 = np.array(tex0).astype(float); th = T0.shape[0]; inner = distance_transform_edt(mask); cnt = 0
face = (P[:, 1] < top - .085) & (P[:, 1] > top - .258) & (np.abs(P[:, 0] - hx) < .05) & (Nw[:, 2] > .5); w_ = look(panel(P[face])); pic = np.stack([map_coordinates(gaussian_filter(img[..., k], 3), [w_[:, 1], w_[:, 0]], order=1) for k in range(3)], 1); old = T0[np.clip((UV[face][:, 1] * th).astype(int), 0, th - 1), np.clip((UV[face][:, 0] * th).astype(int), 0, th - 1)]; gain = np.median(old, 0) / np.median(pic, 0); gain = 0.5 + 0.5 * gain; gain = gain / gain.max() * O['brightness'] if 'brightness' in O else gain; print('colour gain', gain.round(3))
for f in np.where(P[F][:, :, 1].min(1) > top - LOW + 0.012)[0]:
    t = UV[F[f]] * N; lo = np.maximum(np.floor(t.min(0)).astype(int) - 3, 0); hi = np.minimum(np.ceil(t.max(0)).astype(int) + 3, N - 1); x_, y_ = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1)); d = (t[1, 0] - t[0, 0]) * (t[2, 1] - t[0, 1]) - (t[2, 0] - t[0, 0]) * (t[1, 1] - t[0, 1])
    if abs(d) < 1e-9: continue
    px, py = x_ + .5 - t[0, 0], y_ + .5 - t[0, 1]; w1 = (px * (t[2, 1] - t[0, 1]) - (t[2, 0] - t[0, 0]) * py) / d; w2 = ((t[1, 0] - t[0, 0]) * py - px * (t[1, 1] - t[0, 1])) / d; w0 = 1 - w1 - w2; e = 2.5 / math.sqrt(abs(d)) + 0.02; ok = (w0 > -e) & (w1 > -e) & (w2 > -e)
    if not ok.any(): continue
    B = np.stack([w0[ok], w1[ok], w2[ok]], 1); q = B @ P[F[f]]; pt = panel(q); zf = zb[np.clip(pt[:, 1].round().astype(int), 0, HH - 1), np.clip(pt[:, 0].round().astype(int), 0, HW - 1)]; m = B @ Nw[F[f]]; nz = m[:, 2] / (np.linalg.norm(m, axis=1) + 1e-9); raw = S[inv[F[f]]][:, 2].mean()
    uvp = look(pt); w = np.clip((nz - O.get('edge', .12)) / .38, 0, 1) * np.clip((pt[:, 1] - O.get('start', -99)) / 12, 0, 1) * np.clip((raw + .55) / .3, 0, 1) * np.clip((O.get('depth', 0.030) - (zf - q[:, 2])) / .010, 0, 1) * np.clip((map_coordinates(inner, [uvp[:, 1], uvp[:, 0]], order=1) - 2) / 5, 0, 1) * np.clip((O.get('fade_end', 745) - pt[:, 1]) / 50, 0, 1) * (np.where(pt[:, 1] > 600, np.clip((128 + np.clip((660 - pt[:, 1]) * .8, 0, 60) - np.abs(pt[:, 0] - OX - 8)) / 22, 0, 1), 1) if O.get('neck_only', True) else 1); w = w * w * (3 - 2 * w)
    c = np.stack([map_coordinates(ready[k], [uvp[:, 1], uvp[:, 0]], order=3, mode='mirror', prefilter=False) for k in range(3)], 1) * gain; T[y_[ok], x_[ok]] = T[y_[ok], x_[ok]] * (1 - w[:, None]) + np.clip(c, 0, 255) * w[:, None]; cnt += int((w > .5).sum())
out = Image.fromarray(np.clip(T, 0, 255).astype(np.uint8)); bio = io.BytesIO(); out.save(bio, 'JPEG', quality=93, subsampling=0)
for k in range(len(P)): blob[no + k * nst:no + k * nst + 12] = struct.pack('<3f', *Ns[k])
def put(raw):
    while len(blob) % 4: blob.append(0)
    j['bufferViews'].append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(raw)}); blob.extend(raw); return len(j['bufferViews']) - 1
j['images'].append({'bufferView': put(bio.getvalue()), 'mimeType': 'image/jpeg'}); j['textures'].append({'source': len(j['images']) - 1, **({'sampler': 0} if j.get('samplers') else {})}); j['materials'][0]['pbrMetallicRoughness']['baseColorTexture'] = {'index': len(j['textures']) - 1}; j['materials'][0].pop('normalTexture', None)
while len(blob) % 4: blob.append(0)
j['buffers'][0]['byteLength'] = len(blob); js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); open(A.dst, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(blob)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(blob)) + b'BIN\0' + bytes(blob)); print('painted %d texels, wrote %s %d KB' % (cnt, A.dst, len(blob) // 1024))
if A.check:                                                                          # left: before, middle: after, right: the picture
    from PIL import ImageDraw
    o = Image.new('RGB', (HW * 3, HH)); l = np.array([.45, .45, .77]); l /= np.linalg.norm(l)
    for col, Tx in enumerate((T0, T)):
        z = np.full((HH, HW), -9.); m = np.zeros((HH, HW, 3)); L = Tx.shape[0]
        for f in np.where(P[F][:, :, 1].max(1) > top - LOW - 0.02)[0]:
            q = P[F[f]]; x, y = panel(q).T; a, b_, c, d_ = max(int(x.min()), 0), min(int(x.max()) + 1, HW - 1), max(int(y.min()), 0), min(int(y.max()) + 1, HH - 1)
            if a > b_ or c > d_: continue
            X_, Y_ = np.meshgrid(np.arange(a, b_ + 1), np.arange(c, d_ + 1)); d = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
            if abs(d) < 1e-9: continue
            a1 = ((X_ - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (Y_ - y[0])) / d; a2 = ((x[1] - x[0]) * (Y_ - y[0]) - (X_ - x[0]) * (y[1] - y[0])) / d; a0 = 1 - a1 - a2; k = (a0 >= -.01) & (a1 >= -.01) & (a2 >= -.01); zz = a0 * q[0, 2] + a1 * q[1, 2] + a2 * q[2, 2]; k &= zz > z[Y_, X_]
            if not k.any(): continue
            B = np.stack([a0, a1, a2], -1)[k]; uv = B @ UV[F[f]]; nn = B @ (Ns if col else S[inv])[F[f]]; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; z[Y_[k], X_[k]] = zz[k]; m[Y_[k], X_[k]] = Tx[np.clip((uv[:, 1] * L).astype(int), 0, L - 1), np.clip((uv[:, 0] * L).astype(int), 0, L - 1)] * (.45 + .65 * np.clip(nn @ l, 0, 1))[:, None]
        o.paste(Image.fromarray(np.clip(m, 0, 255).astype(np.uint8)), (col * HW, 0))
    o.paste(Image.open(A.front).convert('RGB').crop((c0, c1, c0 + int(HW / zm), c1 + int(HH / zm))).resize((HW, HH), Image.LANCZOS), (HW * 2, 0)); o.save(A.check)
