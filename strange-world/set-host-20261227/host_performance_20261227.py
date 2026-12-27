#!/usr/bin/env python3
"""The host walks out of the mist, stops, and talks with his hands.   2026-12-27

  python3 host_performance_20261227.py RIGGED.glb WALK.glb OUT.glb [--check sheet.png --zrender ./zrender]

One 8.47 s clip (three bars of the theme) on the character's own skeleton, no outside motion library, no cost:
  0.0-4.6 s  a slow walk made from his own walk clip. The body moves exactly as fast as the planted foot pushes, so the feet don't slide
  4.6-5.4 s  he stops and his hands come up in front of him
  5.4-8.0 s  two small beats with the hands, then both open toward the viewer, palms up, and settle
The walk is inside the clip (the hips travel), so the scene places the file where he STOPS and he arrives there.
Arms are placed by where the hands should be (two-bone reach), so a gesture is written as hand positions in metres.
"""
import argparse, io, json, math, struct, subprocess
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('rig'); ap.add_argument('walk'); ap.add_argument('dst'); ap.add_argument('--check'); ap.add_argument('--zrender', default='./zrender'); A = ap.parse_args()
DUR = 3 * 240 / 85; STOP = 4.6; RATE = 0.60                       # how slow the walk plays


def load(p):
    b = open(p, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); L = struct.unpack('<I', b[20 + n:24 + n])[0]; return j, bytearray(b[28 + n:28 + n + L])
def acc(j, blob, i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; ct = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]
    sz = np.dtype(ct).itemsize * k; st = v.get('byteStride') or sz; o = v.get('byteOffset', 0) + a.get('byteOffset', 0)
    x = np.lib.stride_tricks.as_strided(np.frombuffer(bytes(blob[o:o + st * (a['count'] - 1) + sz]) + b'\0' * (st - sz), 'u1'), (a['count'], sz), (st, 1)).copy().view(ct).reshape(a['count'], k)
    return x / np.iinfo(ct).max if a.get('normalized') and ct != '<f4' else x
def qmul(a, b): x, y, z, w = a; X, Y, Z, W = b; return np.array([w * X + x * W + y * Z - z * Y, w * Y - x * Z + y * W + z * X, w * Z + x * Y - y * X + z * W, w * W - x * X - y * Y - z * Z])
def qinv(q): return np.array([-q[0], -q[1], -q[2], q[3]])
def qax(v, deg): v = np.asarray(v, float); v = v / np.linalg.norm(v); t = math.radians(deg) / 2; return np.r_[v * math.sin(t), math.cos(t)]
def qmat(q): x, y, z, w = q / np.linalg.norm(q); return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def matq(M):
    w = math.sqrt(max(0, 1 + M[0, 0] + M[1, 1] + M[2, 2])) / 2
    if w > 1e-3: return np.array([(M[2, 1] - M[1, 2]) / (4 * w), (M[0, 2] - M[2, 0]) / (4 * w), (M[1, 0] - M[0, 1]) / (4 * w), w])
    e, V = np.linalg.eigh((M + M.T) / 2); return np.r_[V[:, 2], 0.0]
def slerp(a, b, u):
    d = float(np.dot(a, b)); b = -b if d < 0 else b; d = abs(d)
    if d > 0.9995: q = a + (b - a) * u; return q / np.linalg.norm(q)
    th = math.acos(d); return (math.sin((1 - u) * th) * a + math.sin(u * th) * b) / math.sin(th)
def between(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); c = np.cross(a, b); q = np.r_[c, 1 + np.dot(a, b)]; return q / np.linalg.norm(q)
ease = lambda t, a, b: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(min(1, max(0, (t - a) / (b - a))))
unit = lambda v: np.asarray(v, float) / np.linalg.norm(v)

j, blob = load(A.rig); jw, bw = load(A.walk); N = j['nodes']; nm = lambda x: x.get('name', '').replace('mixamorig:', ''); ID = {nm(x): i for i, x in enumerate(N)}; par = {c: i for i, x in enumerate(N) for c in x.get('children', [])}
REST = {nm(x): np.array(x.get('rotation', [0, 0, 0, 1]), float) for x in N}; TR = {nm(x): np.array(x.get('translation', [0, 0, 0]), float) for x in N}
names = {i: nm(x) for i, x in enumerate(jw['nodes'])}; an = jw['animations'][0]; ROT, HIP = {}, None
for c in an['channels']:
    s = an['samplers'][c['sampler']]; t = acc(jw, bw, s['input'])[:, 0]; v = acc(jw, bw, s['output']).astype(float); b = names[c['target']['node']]
    if c['target']['path'] == 'rotation': ROT[b] = (t, v)
    elif c['target']['path'] == 'translation' and b == 'Hips': HIP = (t, v)
CYC = HIP[0][-1]
def walk(ph):                                                      # pose at phase ph (seconds into the clip, looping)
    ph %= CYC; P = {}
    for b, (t, v) in ROT.items(): k = min(len(t) - 2, int(np.searchsorted(t, ph, 'right') - 1)); P[b] = slerp(v[k], v[k + 1], (ph - t[k]) / (t[k + 1] - t[k]))
    t, v = HIP; return P, np.array([np.interp(ph, t, v[:, c]) for c in range(3)])
def world(P, hips):
    W = {}
    def go(b):
        if b in W: return W[b]
        i = ID[b]; M = np.eye(4); M[:3, :3] = qmat(P.get(b, REST[b])); M[:3, 3] = hips if b == 'Hips' else TR[b]; W[b] = go(nm(N[par[i]])) @ M if i in par else M; return W[b]
    for b in ID: go(b)
    return W
# the ground speed the planted foot asks for, over one cycle
ph = np.linspace(0, CYC, 241); feet = {s: np.array([world(*walk(p))[s + 'ToeBase'][:3, 3] for p in ph]) for s in ('Left', 'Right')}; hz = np.array([walk(p)[1][2] for p in ph])
low = np.where(feet['Left'][:, 1] < feet['Right'][:, 1], 0, 1); vz = {k: -np.gradient(feet[k][:, 2], ph) for k in feet}; sp = np.where(low == 0, vz['Left'], vz['Right']); sp = np.convolve(np.r_[sp[-16:], sp, sp[:16]], np.ones(17) / 17, 'same')[16:-16]
print('walk cycle %.2f s, ground speed %.2f m/s, played at %.2f: %.2f m/s' % (CYC, sp.mean(), RATE, sp.mean() * RATE))
# a standing pose: the legs as modelled, the rest as the average of the walk (so the arms hang the way his do)
S = {b: REST[b] for b in ID}
for b in ROT:
    if not any(k in b for k in ('Leg', 'Foot', 'Toe')): q = sum(v if np.dot(v, ROT[b][1][0]) > 0 else -v for v in ROT[b][1]); S[b] = q / np.linalg.norm(q)
S['Hips'] = REST['Hips']; SH = TR['Hips'].copy()
# timing: the phase runs at RATE, eases to a stop, and stops where the feet are passing each other
fps = 24; T = np.arange(0, DUR + 1e-6, 1 / fps); rate = np.array([RATE * (1 - ease(t, STOP - 1.0, STOP + 0.15)) for t in T]); gap = np.abs(feet['Left'][:, 2] - feet['Right'][:, 2]); total = np.sum(rate) / fps
passing = [ph[i] for i in range(1, 240) if gap[i] < gap[i - 1] and gap[i] <= gap[i + 1]]; PH0 = passing[0] - total; phase = PH0 + np.r_[0, np.cumsum(rate[:-1]) / fps]
speed = np.array([np.interp(p % CYC, ph, sp) for p in phase]) * rate; X = np.r_[0, np.cumsum(speed[:-1]) / fps]; X -= X[-1]; print('he walks %.2f m' % -X[0])

HANDS = {}                                                          # rest hand frame: finger direction is the bone's +Y, the palm faces the body in the modelled pose
W0 = world({}, TR['Hips'])
for s, sg in (('Left', 1), ('Right', -1)):
    H = W0[s + 'Hand'][:3, :3]; y = H[:, 1]; inward = np.array([-sg, -0.25, 0.0]); p = unit(inward - np.dot(inward, y) * y); HANDS[s] = H.T @ p
def reach(P, hips, s, target, pole, finger, palm, k):
    """Put a hand at target (metres, body space), elbow toward pole, fingers and palm facing the given ways; k fades from the current pose."""
    if k <= 0: return
    W = world(P, hips); a, f, h = s + 'Arm', s + 'ForeArm', s + 'Hand'; Sh = W[a][:3, 3]; la, lf = np.linalg.norm(TR[f]), np.linalg.norm(TR[h]); d = target - Sh; D = min(np.linalg.norm(d), (la + lf) * 0.985); d = unit(d); x = (la * la - lf * lf + D * D) / (2 * D); r = math.sqrt(max(0, la * la - x * x))
    pl = unit(pole - np.dot(pole, d) * d); E = Sh + d * x + pl * r; Tg = Sh + d * D; old = {b: P[b].copy() for b in (a, f, h)}
    def setw(b, Mw): P[b] = matq(world(P, hips)[nm(N[par[ID[b]]])][:3, :3].T @ Mw)
    setw(a, qmat(between(W[a][:3, 1], E - Sh)) @ W[a][:3, :3]); W = world(P, hips); F = qmat(between(W[f][:3, 1], Tg - E)) @ W[f][:3, :3]
    y = unit(finger); n = unit(palm - np.dot(palm, y) * y); n0 = HANDS[s]; y0 = np.array([0, 1.0, 0]); n0 = unit(n0 - np.dot(n0, y0) * y0); Hw = np.stack([y, n, np.cross(y, n)], 1) @ np.stack([y0, n0, np.cross(y0, n0)], 1).T
    fy = unit(Tg - E); Hr = F @ qmat(REST[h]); u = qmat(between(Hr[:, 1], y)) @ Hr @ n0; tw = math.degrees(math.atan2(np.dot(np.cross(u, n), y), np.dot(u, n))); setw(f, qmat(qax(fy, tw * 0.55)) @ F); setw(h, Hw)      # the forearm shares the turn of the wrist
    for b in (a, f, h): P[b] = slerp(old[b], P[b], k)


def add(P, b, *turns):                                              # small turns about the room's axes
    W = CUR; w = matq(W[b][:3, :3]); q = np.array([0, 0, 0, 1.0])
    for ax, dg in turns: q = qmul(qax(ax, dg), q)
    P[b] = qmul(P[b], qmul(qinv(w), qmul(q, w)))
Xa, Ya, Za = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def posture(i):
    global CUR
    t = T[i]; k = ease(t, STOP - 0.55, STOP + 0.45); Pw, hw = walk(phase[i]); P = {b: slerp(Pw.get(b, REST[b]), S[b], k) for b in ID}; h = hw * (1 - k) + SH * k; h[2] = (hw[2] - hz.mean()) * (1 - k) + SH[2] * k + X[i]
    CUR = world(P, h); br = math.sin(2 * math.pi * t / 3.9); up = ease(t, STOP + 0.05, STOP + 0.95); b1 = math.exp(-((t - 5.95) / 0.13) ** 2); b2 = math.exp(-((t - 6.35) / 0.13) ** 2); op = ease(t, 6.55, 7.25); dn = 0.35 * ease(t, 7.75, 8.45)
    look = 7 * (1 - ease(t, 2.2, 4.2)); add(P, 'Spine1', (Xa, 0.5 * br + 2.5 * up), (Ya, 3.0 * (up - op))); add(P, 'Spine2', (Xa, 0.6 * br + 1.5 * op), (Ya, 1.5 * op)); add(P, 'Neck', (Xa, 1.5 * op)); add(P, 'Head', (Xa, 2.0 * k - 1.0 * up + 3.2 * (b1 + b2) + 2.5 * op), (Ya, -look - 3.0 * (up - op)), (Za, 2.6 * op))
    hp = np.array([0, h[1] - SH[1], X[i] * 1.0])
    for s, sg, lead in (('Left', 1, 0.10), ('Right', -1, 0.0)):
        o = ease(t, 6.55 + lead, 7.25 + lead); tog = np.array([sg * 0.135, 1.150, 0.36]); opn = np.array([sg * 0.315, 1.115, 0.33]); beat = (b1 + b2) * (1.0 if s == 'Right' else 0.55)
        tg = tog * (1 - o) + opn * o + np.array([0, 0.045 * math.sin(math.pi * o) - 0.055 * beat - 0.045 * dn + 0.004 * br, 0.030 * beat - 0.02 * dn]); pole = np.array([sg * (0.55 + 0.25 * o), -1.0, -0.45])
        fin = np.array([-sg * 0.42, 0.42, 1.0]) * (1 - o) + np.array([sg * 0.50, 0.10, 1.0]) * o; pal = np.array([-sg * 1.0, 0.30, 0.15]) * (1 - o) + np.array([-sg * 0.22, 1.0, 0.18]) * o
        reach(P, h, s, tg + hp + np.array([0, 0, SH[2] - 0.04]), pole, fin, pal, up)
    return P, h


pr = j['meshes'][0]['primitives'][0]; at = pr['attributes']; P0, J0, W1 = acc(j, blob, at['POSITION']).astype(float), acc(j, blob, at['JOINTS_0']).astype(int), acc(j, blob, at['WEIGHTS_0']).astype(float); sk = j['skins'][0]; IB = acc(j, blob, sk['inverseBindMatrices']).astype(float).reshape(-1, 4, 4).transpose(0, 2, 1); JN = [nm(N[k]) for k in sk['joints']]
def skinned(P, h):
    W = world(P, h); M = np.stack([W[b] @ IB[i] for i, b in enumerate(JN)]); H = np.c_[P0, np.ones(len(P0))]; return sum(W1[:, k:k + 1] * np.einsum('nij,nj->ni', M[J0[:, k]], H) for k in range(4))[:, :3], W
FR = [posture(i) for i in range(len(T))]
# keep the lower sole on the ground, smoothly
lift = np.array([skinned(*FR[i])[0][:, 1].min() for i in range(0, len(T), 3)]); lift = np.interp(np.arange(len(T)), np.arange(0, len(T), 3), lift); lift = np.convolve(np.pad(lift, 4, 'edge'), np.ones(9) / 9, 'valid'); FR = [(P, h - np.array([0, lift[i], 0])) for i, (P, h) in enumerate(FR)]
samplers, channels = [], []
def put(arr, ty):
    while len(blob) % 4: blob.append(0)
    a = np.asarray(arr, '<f4'); j['bufferViews'].append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': a.nbytes}); blob.extend(a.tobytes()); d = {'bufferView': len(j['bufferViews']) - 1, 'componentType': 5126, 'count': len(a), 'type': ty}
    if ty == 'SCALAR': d.update(min=[float(a.min())], max=[float(a.max())])
    j['accessors'].append(d); return len(j['accessors']) - 1
ti = put(T, 'SCALAR')
for b in ID:
    if b not in ROT: continue
    q = np.array([f[0][b] for f in FR])
    for i in range(1, len(q)):
        if np.dot(q[i], q[i - 1]) < 0: q[i] = -q[i]
    samplers.append({'input': ti, 'output': put(q, 'VEC4'), 'interpolation': 'LINEAR'}); channels.append({'sampler': len(samplers) - 1, 'target': {'node': ID[b], 'path': 'rotation'}})
samplers.append({'input': ti, 'output': put([f[1] for f in FR], 'VEC3'), 'interpolation': 'LINEAR'}); channels.append({'sampler': len(samplers) - 1, 'target': {'node': ID['Hips'], 'path': 'translation'}})
j['animations'] = [{'name': 'host-arrives', 'samplers': samplers, 'channels': channels}]
for m in j['materials']: m['pbrMetallicRoughness'].update(metallicFactor=0.0, roughnessFactor=0.85); m['pbrMetallicRoughness'].pop('metallicRoughnessTexture', None)
while len(blob) % 4: blob.append(0)
j['buffers'][0]['byteLength'] = len(blob); js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
open(A.dst, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(blob)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(blob)) + b'BIN\0' + bytes(blob))

# checks: how far a planted foot drifts, and the biggest turn of any bone between two frames
fw = {s: np.array([world(*f)[s + 'ToeBase'][:3, 3] for f in FR]) for s in ('Left', 'Right')}; dr = []
for s in fw:
    y = fw[s][:, 1]; pl = y < y.min() + 0.012; i = 0
    while i < len(pl):
        if pl[i]:
            e = i
            while e + 1 < len(pl) and pl[e + 1]: e += 1
            if T[e] < STOP + 0.5: dr.append(float(np.ptp(fw[s][i:e + 1, 2])))
            i = e
        i += 1
jump = max((math.degrees(2 * math.acos(min(1, abs(float(np.dot(FR[i][0][b], FR[i - 1][0][b])))))), b, round(T[i], 2)) for b in ROT for i in range(1, len(T))); print('planted-foot drift (m):', np.round(dr, 3), '| biggest bone turn in one frame: %.1f deg %s at %.2f s' % jump)
if A.check:
    from PIL import Image
    v = j['bufferViews'][j['images'][0]['bufferView']]; tx = np.array(Image.open(io.BytesIO(bytes(blob[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]))).convert('RGB')); uv = acc(j, blob, at['TEXCOORD_0']); F = acc(j, blob, pr['indices']).reshape(-1, 3)
    col = tx[np.clip((uv[:, 1] * (tx.shape[0] - 1)).astype(int), 0, tx.shape[0] - 1), np.clip((uv[:, 0] * (tx.shape[1] - 1)).astype(int), 0, tx.shape[1] - 1)].astype(float); Z = 330; times = (0.5, 1.3, 2.1, 3.6, 4.4, 5.0, 5.6, 5.95, 6.9, 7.5, 8.4); sheet = Image.new('RGB', (Z * len(times), Z * 2))
    for c, t in enumerate(times):
        i = min(len(T) - 1, int(round(t * fps))); V, _ = skinned(*FR[i])
        for r, yaw in enumerate((0, 65)):
            a = math.radians(yaw); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); p = (V - np.array([0, 0.95, X[i]])) @ R.T; tr = p[F]; g = np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
            s = Z * 0.49; buf = np.hstack([np.stack([p[:, 0] * s + Z / 2, -p[:, 1] * s + Z / 2, p[:, 2]], 1)[F].reshape(len(F), 9), np.clip(1.5 * col[F].mean(1) * np.clip(.45 + .7 * np.abs(g[:, 2:]), .2, 1.1), 0, 255)]).astype('<f4')
            out = subprocess.run([A.zrender, str(Z), str(Z)], input=struct.pack('<i', len(buf)) + buf.tobytes(), capture_output=True).stdout; sheet.paste(Image.open(io.BytesIO(out)).convert('RGB'), (c * Z, r * Z))
    sheet.save(A.check)
