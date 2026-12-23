#!/usr/bin/env python3
"""Sit a rigged character down and give them a seated interview performance.   2026-12-23

  python3 seat_character_20261223.py RIGGED.glb OUT.glb [--seat 0.43] [--act lean|still] [--seconds 8] [--check sheet.png]

Works on any of our rigs (Meshy, mixamorig bone names, facing +Z). It adds one animation clip to the file: they sit, breathe,
move their head a little, and with --act lean they lean in toward the interviewer. No outside motion library, no cost.
Angles are written in plain body terms (degrees, turned about the room's axes) and converted to each bone's own axes here.
The skeleton has no finger bones, so the hands stay as they were modelled: keep them small in the frame.
--check draws the pose from the front, the side and three quarters (needs the zrender tool from characters/zrender_20261212.c).
"""
import argparse, io, json, math, struct, subprocess, os
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--seat', type=float, default=0.43); ap.add_argument('--act', default='lean')
ap.add_argument('--seconds', type=float, default=8.0); ap.add_argument('--check'); ap.add_argument('--zrender', default='./zrender'); A = ap.parse_args()
b = open(A.src, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); bl = struct.unpack('<I', b[20 + n:24 + n])[0]; blob = bytearray(b[28 + n:28 + n + bl])


def acc(i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; ct = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]
    sz = np.dtype(ct).itemsize * k; st = v.get('byteStride') or sz; o = v.get('byteOffset', 0) + a.get('byteOffset', 0)
    x = np.lib.stride_tricks.as_strided(np.frombuffer(bytes(blob[o:o + st * (a['count'] - 1) + sz]) + b'\0' * (st - sz), 'u1'), (a['count'], sz), (st, 1)).copy().view(ct).reshape(a['count'], k)
    return x / np.iinfo(ct).max if a.get('normalized') and ct != '<f4' else x


def qmul(a, b): x, y, z, w = a; X, Y, Z, W = b; return np.array([w * X + x * W + y * Z - z * Y, w * Y - x * Z + y * W + z * X, w * Z + x * Y - y * X + z * W, w * W - x * X - y * Y - z * Z])
def qax(ax, deg): t = math.radians(deg) / 2; v = np.zeros(4); v['xyz'.index(ax)] = math.sin(t); v[3] = math.cos(t); return v
def qinv(q): return np.array([-q[0], -q[1], -q[2], q[3]])
def qmat(q): x, y, z, w = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def turn(*steps):                                             # ('x', 20), ('y', -10): applied in that order, about the room's axes
    q = np.array([0, 0, 0, 1.0])
    for ax, d in steps: q = qmul(qax(ax, d), q)
    return q


N = j['nodes']; par = {c: i for i, x in enumerate(N) for c in x.get('children', [])}; ID = {x.get('name', '').replace('mixamorig:', ''): i for i, x in enumerate(N)}
rot = lambda i: np.array(N[i].get('rotation', [0, 0, 0, 1]), float); tra = lambda i: np.array(N[i].get('translation', [0, 0, 0]), float)
def wq(i): return qmul(wq(par[i]), rot(i)) if i in par else rot(i)
def local(bone, q): i = ID[bone]; w = wq(i); return qmul(rot(i), qmul(qinv(w), qmul(q, w)))          # a turn in room axes, as this bone's own rotation


def world(pose, hips):
    W = {}
    def go(i):
        if i in W: return W[i]
        nm = N[i].get('name', '').replace('mixamorig:', ''); M = np.eye(4); M[:3, :3] = qmat(pose.get(nm, rot(i))); M[:3, 3] = hips if nm == 'Hips' else tra(i); W[i] = go(par[i]) @ M if i in par else M; return W[i]
    for i in range(len(N)): go(i)
    return W


ease = lambda t, a, b: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - a) / (b - a))))
W0 = world({}, tra(ID['Hips'])); hipj = W0[ID['LeftUpLeg']][1, 3]; knee = W0[ID['LeftLeg']][1, 3]; ankle = W0[ID['LeftFoot']][1, 3]; thigh, shank = hipj - knee, knee - ankle
tilt = lambda a, b: math.degrees(math.atan2(W0[ID[b]][2, 3] - W0[ID[a]][2, 3], W0[ID[a]][1, 3] - W0[ID[b]][1, 3]))
T_TILT, S_TILT = tilt('LeftUpLeg', 'LeftLeg'), tilt('LeftLeg', 'LeftFoot')   # how far forward the legs already point as modelled
SEAT = A.seat + 0.085                                          # height of the hip joint when seated
drop_for = lambda sole: math.degrees(math.asin(max(-1, min(1, (SEAT - (ankle + shank * 0.985 - sole)) / thigh))))
drop = drop_for(0.0)                                           # how far the thigh tips; corrected below so the soles touch the floor


def posture(t):
    L = ease(t, 1.6, 4.0) if A.act == 'lean' else 0.0; br = math.sin(2 * math.pi * t / 3.7); nod = 1.6 * math.sin(2 * math.pi * t / 2.9 + 1) + 1.1 * math.sin(2 * math.pi * t / 1.7)
    look = 3.0 * math.sin(2 * math.pi * t / 6.1); back = -9 * (1 - L); P = {}
    up = -(90 - drop - T_TILT); dn = -up - S_TILT; P['LeftUpLeg'] = turn(('x', up), ('y', 7)); P['RightUpLeg'] = turn(('x', up), ('y', -7)); P['LeftLeg'] = turn(('x', dn - 4)); P['RightLeg'] = turn(('x', dn + 3)); P['LeftFoot'] = turn(('x', S_TILT + 4)); P['RightFoot'] = turn(('x', S_TILT - 3))
    P['Spine'] = turn(('x', back + 13 * L)); P['Spine1'] = turn(('x', 1 + 12 * L + 0.5 * br)); P['Spine2'] = turn(('x', 3 + 9 * L + 0.7 * br), ('y', 2 * L))
    P['Neck'] = turn(('x', -3 - 10 * L)); P['Head'] = turn(('x', -3 - 14 * L + nod), ('y', look), ('z', 1.5 * math.sin(2 * math.pi * t / 5.3)))
    tot = back + 4 + 34 * L                                    # the arms hang from a leaning back: undo the lean, then place them on the lap
    P['LeftArm'] = turn(('z', -30), ('x', 12 - tot * 0.55 - 26 * L)); P['RightArm'] = turn(('z', 30), ('x', 12 - tot * 0.55 - 22 * L))
    P['LeftForeArm'] = turn(('x', -58 + 2 * L), ('y', -34 - 6 * L)); P['RightForeArm'] = turn(('x', -60 + 6 * L), ('y', 30 + 8 * L)); P['LeftHand'] = turn(('x', 12)); P['RightHand'] = turn(('x', 14 + 3 * math.sin(2 * math.pi * t / 4.1)))
    h = tra(ID['Hips']).copy(); h[1] += SEAT - hipj; h[2] += 0.0
    return {k: local(k, q) for k, q in P.items()}, h


pr = j['meshes'][0]['primitives'][0]; at = pr['attributes']; P0, J0, W1 = acc(at['POSITION']).astype(float), acc(at['JOINTS_0']).astype(int), acc(at['WEIGHTS_0']).astype(float); sk = j['skins'][0]; IB = acc(sk['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1)
def skinned(t):
    W = world(*posture(t)); M = np.stack([W[k] @ IB[i] for i, k in enumerate(sk['joints'])]); H = np.c_[P0, np.ones(len(P0))]; o = sum(W1[:, k:k + 1] * np.einsum('nij,nj->ni', M[J0[:, k]], H) for k in range(4)); return o[:, :3], W
off = 0.0
for _ in range(4): off += skinned(0)[0][:, 1].min(); drop = drop_for(off)

# the clip: 12 keys a second is plenty, vork blends between them
T = np.arange(0, A.seconds + 1e-6, 1 / 12); frames = [posture(t) for t in T]; bones = sorted(frames[0][0]); samplers, channels = [], []
def put(arr, ty):
    while len(blob) % 4: blob.append(0)
    a = np.asarray(arr, '<f4'); j['bufferViews'].append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': a.nbytes}); blob.extend(a.tobytes()); j['accessors'].append({'bufferView': len(j['bufferViews']) - 1, 'componentType': 5126, 'count': len(a), 'type': ty, **({'min': [float(a.min())], 'max': [float(a.max())]} if ty == 'SCALAR' else {})}); return len(j['accessors']) - 1
ti = put(T, 'SCALAR')
for bn in bones:
    q = [f[0][bn] for f in frames]
    for k in range(1, len(q)):
        if np.dot(q[k], q[k - 1]) < 0: q[k] = -q[k]
    samplers.append({'input': ti, 'output': put(q, 'VEC4'), 'interpolation': 'LINEAR'}); channels.append({'sampler': len(samplers) - 1, 'target': {'node': ID[bn], 'path': 'rotation'}})
samplers.append({'input': ti, 'output': put([f[1] for f in frames], 'VEC3'), 'interpolation': 'LINEAR'}); channels.append({'sampler': len(samplers) - 1, 'target': {'node': ID['Hips'], 'path': 'translation'}})
j['animations'] = [{'name': 'interview-' + A.act, 'samplers': samplers, 'channels': channels}]
for m in j['materials']: m['pbrMetallicRoughness'].update(metallicFactor=0.0, roughnessFactor=0.85); m['pbrMetallicRoughness'].pop('metallicRoughnessTexture', None)
while len(blob) % 4: blob.append(0)
j['buffers'][0]['byteLength'] = len(blob); js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
open(A.dst, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(blob)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(blob)) + b'BIN\0' + bytes(blob))

for t in (0.5, A.seconds - 0.5):
    V, W = skinned(t); hd = W[ID['Head']][:3, 3]; lh, rh = W[ID['LeftHand']][:3, 3], W[ID['RightHand']][:3, 3]; kn = W[ID['LeftLeg']][:3, 3]
    print('t=%.1f  lowest point %.3f  head %s  knee %s  hands %s %s  top %.2f' % (t, V[:, 1].min(), hd.round(2), kn.round(2), lh.round(2), rh.round(2), V[:, 1].max()))
if A.check:
    from PIL import Image
    im = Image.open(io.BytesIO(bytes(blob[j['bufferViews'][j['images'][0]['bufferView']].get('byteOffset', 0):][:j['bufferViews'][j['images'][0]['bufferView']]['byteLength']]))).convert('RGB'); tx = np.array(im); uv = acc(at['TEXCOORD_0']); F = acc(pr['indices']).reshape(-1, 3)
    col = tx[np.clip((uv[:, 1] * (tx.shape[0] - 1)).astype(int), 0, tx.shape[0] - 1), np.clip((uv[:, 0] * (tx.shape[1] - 1)).astype(int), 0, tx.shape[1] - 1)].astype(float); S = 460; sheet = Image.new('RGB', (S * 6, S))
    for r, t in enumerate((0.5, A.seconds - 0.5)):
        V, _ = skinned(t)
        for c, yaw in enumerate((0, 90, 35)):
            a = math.radians(yaw); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); p = (V - np.array([0, 0.68, 0.2])) @ R.T; tr = p[F]; g = np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
            s = S * 0.62; buf = np.hstack([np.stack([p[:, 0] * s + S / 2, -p[:, 1] * s + S / 2, p[:, 2]], 1)[F].reshape(len(F), 9), np.clip(col[F].mean(1) * np.clip(.35 + .65 * np.abs(g[:, 2:]), .2, 1), 0, 255)]).astype('<f4')
            out = subprocess.run([A.zrender, str(S), str(S)], input=struct.pack('<i', len(buf)) + buf.tobytes(), capture_output=True).stdout; sheet.paste(Image.open(io.BytesIO(out)).convert('RGB'), ((r * 3 + c) * S, 0))
    sheet.save(A.check)
