#!/usr/bin/env python3
"""A Strange World · LOC-01, Milly's cabin · 2026-12-24 (second version)

A one-room plank cabin in Gaston County, North Carolina, 1892, on a stormy night. Built entirely in code, like the
Crossroads set, but as a real textured model: every board is its own piece, and the wood grain is made here too.
Look: the August picture of the cabin, s1_milly_cabin (rough horizontal boards, sash window, rain, worn floor).

  python3 gen_cabin_20261224.py [OUT_DIR]      (default: scene)          needs numpy, scipy and Pillow

Writes into OUT_DIR
  cabin.glb       the room and its furniture
  onlookers.glb   STAND-IN: the family's hems and boots, seen from the floor
  milly.glb       STAND-IN: a plain figure on the wall, only for judging size and framing. Replace with the real CH-01
  rain.glb, storm.png
  cabin-*.json    one vork scene per camera

Changed after Vic's Mac test of Dec 23: every strike of lightning finds her higher on the wall, there is more light between
strikes, less of the frame is black bed, and the people standing in the room are no longer cut off at the waist.

Units are metres. The back wall is at z = -2.4, the bed is against the front wall, +x is right as the camera sees it.
What the book says: a stormy night, a house, a bed, people in the room, she starts to climb the wall. The rest is [DESIGN].
"""
import io, json, math, os, struct, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

OUT = sys.argv[1] if len(sys.argv) > 1 else 'scene'
os.makedirs(OUT, exist_ok=True)
R = np.random.default_rng(1892)
W, D0, D1, H = 2.3, -2.4, 2.5, 2.55                      # half width, back wall, front wall, wall height
BACK_WIN = dict(x0=0.42, x1=1.28, y0=0.98, y1=2.08)      # the sash window in the back wall
SIDE_WIN = dict(z0=-1.02, z1=-0.12, y0=0.92, y1=2.06)    # out of frame on the right: the lightning rakes in through it
MILLY_X = -0.72                                          # where she climbs, on the back wall
FPS, DUR = 24, 9


# ------------------------------------------------------------------------------------------------ wood grain
def field(n, m, lu, lv, power=1.0, seed=0):
    """Noise that tiles in both directions, stretched: lu, lv are the feature sizes along and across the grain, in pixels."""
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.standard_normal((m, n)))
    fy = np.fft.fftfreq(m)[:, None]; fx = np.fft.rfftfreq(n)[None, :]
    f *= np.exp(-0.5 * ((fx * lu * 2) ** 2 + (fy * lv * 2) ** 2)) ** power
    a = np.fft.irfft2(f, s=(m, n)); return (a - a.mean()) / a.std()


def wood(name, base, dark, seed, rough=(0.62, 0.92), worn=0.0, n=2048, m=1024):
    """Weathered softwood, grain along u. Returns the glTF textures (colour, roughness, normal)."""
    v = np.arange(m)[:, None] / m
    warp = 0.055 * field(n, m, 420, 120, seed=seed) + 0.012 * field(n, m, 120, 50, seed=seed + 1)
    rings = 0.5 + 0.5 * np.sin(2 * np.pi * (9 * v + 2.2 * warp * 9))
    rings = rings ** 2.2
    fine = field(n, m, 260, 1.6, seed=seed + 2); mid = field(n, m, 340, 7, seed=seed + 3)
    blotch = field(n, m, 170, 90, seed=seed + 4); pores = field(n, m, 60, 1.0, seed=seed + 5)
    crack = np.clip((field(n, m, 520, 2.2, seed=seed + 6) - 2.35) * 1.4, 0, 1)
    knots = np.zeros((m, n)); kr = np.random.default_rng(seed + 9); U, V = np.meshgrid(np.arange(n), np.arange(m))
    for _ in range(9):
        cu, cv, r = kr.uniform(0, n), kr.uniform(0, m), kr.uniform(9, 24)
        du = np.abs(U - cu); du = np.minimum(du, n - du); dv = np.abs(V - cv); dv = np.minimum(dv, m - dv)
        knots = np.maximum(knots, np.exp(-((du / (r * 1.7)) ** 2 + (dv / r) ** 2)))
    tone = 0.50 + 0.17 * mid * 0.5 + 0.10 * fine * 0.6 + 0.16 * blotch * 0.6 - 0.22 * (rings - 0.4) - 0.55 * knots - 0.7 * crack
    tone = np.clip(tone, 0, 1)[..., None]
    col = np.array(dark) * (1 - tone) + np.array(base) * tone
    grey = np.clip(0.5 + 0.35 * blotch, 0, 1)[..., None] * 0.35                      # sun-bleached grey in patches
    col = col * (1 - grey) + col.mean(-1, keepdims=True) * np.array([1.0, 0.99, 0.96]) * grey
    h = 0.9 * gaussian_filter(mid, 1) * 0.25 + 0.35 * fine * 0.35 - 0.5 * rings - 0.35 * np.clip(pores - 1, 0, 3) - 5.0 * crack - 1.2 * knots
    gy, gx = np.roll(h, -1, 0) - np.roll(h, 1, 0), np.roll(h, -1, 1) - np.roll(h, 1, 1)
    nx, ny = -gx * 0.55, -gy * 0.55; nz = np.ones_like(nx); l = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    nrm = np.stack([nx / l, -ny / l, nz / l], -1) * 0.5 + 0.5
    ro = np.clip(rough[0] + (rough[1] - rough[0]) * (0.5 + 0.28 * mid - 0.25 * blotch * worn), 0.25, 1)
    mr = np.stack([np.ones_like(ro), ro, np.zeros_like(ro)], -1)                      # glTF: green = roughness, blue = metal (none)
    return name, dict(col=col, mr=mr, nrm=nrm)


def png(a, q=92):
    b = io.BytesIO(); Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(b, 'JPEG', quality=q, subsampling=0); return b.getvalue()


def cloth(name, base, seed, stripe=None):
    n = 512; u, v = np.meshgrid(np.arange(n), np.arange(n)); weave = 0.5 + 0.25 * np.sin(u * np.pi / 2) + 0.25 * np.sin(v * np.pi / 2)
    f = field(n, n, 60, 60, seed=seed); c = np.array(base) * (0.82 + 0.12 * weave[..., None] + 0.09 * f[..., None])
    if stripe is not None:                                                             # a faded patchwork quilt
        k = 128; pr = np.random.default_rng(seed); pal = np.array(stripe)[pr.integers(0, len(stripe), (n // k, n // k))]
        c = c * 0 + np.kron(pal, np.ones((k, k, 1))) * (0.8 + 0.14 * weave[..., None] + 0.12 * f[..., None])
        seam = (np.minimum(u % k, k - u % k) < 2) | (np.minimum(v % k, k - v % k) < 2); c[seam] *= 0.55
    h = weave + 0.6 * f; gy, gx = np.roll(h, -1, 0) - np.roll(h, 1, 0), np.roll(h, -1, 1) - np.roll(h, 1, 1)
    l = np.sqrt((gx * .4) ** 2 + (gy * .4) ** 2 + 1); nrm = np.stack([-gx * .4 / l, gy * .4 / l, 1 / l], -1) * .5 + .5
    return name, dict(col=c, mr=np.dstack([np.ones((n, n)), np.full((n, n), 0.95), np.zeros((n, n))]), nrm=nrm)


# ------------------------------------------------------------------------------------------------ geometry
class Model:
    def __init__(s): s.m = {}
    def add(s, mat, P, N, T, I):
        b = s.m.setdefault(mat, [[], [], [], [], 0]); b[0].append(np.asarray(P, float)); b[1].append(np.asarray(N, float)); b[2].append(np.asarray(T, float))
        b[3].append(np.asarray(I, int) + b[4]); b[4] += len(P)


def frame(axis):
    return {'x': (np.array([1., 0, 0]), np.array([0, 1., 0]), np.array([0, 0, 1.])),
            'z': (np.array([0, 0, 1.]), np.array([0, 1., 0]), np.array([-1., 0, 0])),
            'y': (np.array([0, 1., 0]), np.array([1., 0, 0]), np.array([0, 0, -1.]))}[axis]


def board(M, mat, c, L, w, t, A, B, C, rnd=0.0, bow=0.0, twist=0.0, segs=6, uvscale=(2.2, 1.1)):
    """A plank. c centre, L along A, w along B, t along C (C is the face that is seen). rnd rounds that face, like a split log."""
    A, B, C = [np.asarray(x, float) / np.linalg.norm(x) for x in (A, B, C)]; e = min(0.006, t * 0.25)
    if rnd > 0:
        a = np.linspace(math.pi, 0, 11); front = [(w / 2 * math.cos(x), t / 2 - rnd + rnd * math.sin(x) ** 0.8) for x in a]
        ns = [np.array([math.cos(x) * 0.9, max(math.sin(x), 0.05)]) for x in a]; ns = [n / np.linalg.norm(n) for n in ns]
        prof = [(front[i], front[i + 1], ns[i], ns[i + 1]) for i in range(10)]
        q = [(w / 2, t / 2 - rnd), (w / 2, -t / 2), (-w / 2, -t / 2), (-w / 2, t / 2 - rnd)]
    else:
        q = [(-w / 2, t / 2 - e), (-w / 2 + e, t / 2), (w / 2 - e, t / 2), (w / 2, t / 2 - e), (w / 2, -t / 2), (-w / 2, -t / 2), (-w / 2, t / 2 - e)]; prof = []
    for i in range(len(q) - 1):
        d = np.array(q[i + 1]) - np.array(q[i]); n = np.array([-d[1], d[0]]); n = n / (np.linalg.norm(n) + 1e-9); prof.append((q[i], q[i + 1], n, n))
    s = np.linspace(-0.5, 0.5, segs + 1); u0, v0 = R.uniform(0, 1, 2); ph = R.uniform(0, 6.28)
    off = lambda k: C * (bow * math.cos(math.pi * k) + 0.25 * bow * math.sin(9 * k + ph))
    ang = lambda k: twist * k
    P, N, T, I = [], [], [], []; run = 0.0
    for (p0, p1, n0, n1) in prof:
        dl = math.dist(p0, p1); b = len(P)
        for k in s:
            ca, sa = math.cos(ang(k)), math.sin(ang(k))
            for (p, n, vv) in ((p0, n0, run), (p1, n1, run + dl)):
                pw, pc = p[0] * ca - p[1] * sa, p[0] * sa + p[1] * ca; nw, nc = n[0] * ca - n[1] * sa, n[0] * sa + n[1] * ca
                P.append(np.asarray(c, float) + A * (k * L) + B * pw + C * pc + off(k)); N.append(B * nw + C * nc)
                T.append((u0 + k * L / uvscale[0], v0 + vv / uvscale[1]))
        for j in range(segs):
            a0 = b + 2 * j; I += [a0, a0 + 1, a0 + 2, a0 + 1, a0 + 3, a0 + 2]
        run += dl
    hand = np.dot(np.cross(A, B), C)                                                   # keep the faces pointing outward in either handedness
    if hand > 0: I = np.array(I).reshape(-1, 3)[:, ::-1].ravel().tolist()
    M.add(mat, P, N, T, I)
    for sg in (-1, 1):                                                                 # end caps
        o = np.asarray(c, float) + A * sg * L / 2 + off(sg / 2); x, y = w / 2, t / 2
        Pc = [o - B * x - C * y, o + B * x - C * y, o + B * x + C * y * (1 if rnd == 0 else 0.6), o - B * x + C * y * (1 if rnd == 0 else 0.6)]
        f = [0, 1, 2, 0, 2, 3]; nn = np.cross(Pc[1] - Pc[0], Pc[2] - Pc[0])
        if np.dot(nn, A * sg) < 0: f = [0, 2, 1, 0, 3, 2]
        M.add(mat, Pc, [A * sg] * 4, [(u0, v0), (u0 + 0.02, v0), (u0 + 0.02, v0 + 0.02), (u0, v0 + 0.02)], f)


def box(M, mat, c, size, uv=1.1):
    x, y, z = size; board(M, mat, c, x, y, z, (1, 0, 0), (0, 1, 0), (0, 0, 1), segs=1, uvscale=(uv * 2, uv))


def tube(M, mat, path, radii, sides=14, squash=None, folds=0.0, nfold=9, cap=True, uv=0.6):
    """A round shape swept along points: legs, arms, skirts, lamp parts. squash = (side, depth) scale. folds ripples a skirt."""
    path = np.asarray(path, float); n = len(path); P, N, T, I = [], [], [], []; sq = squash or (1, 1); up = np.array([0, 0, 1.0])
    for i in range(n):
        d = path[min(i + 1, n - 1)] - path[max(i - 1, 0)]; d /= np.linalg.norm(d) + 1e-9
        a = np.cross(d, up); a = a / np.linalg.norm(a) if np.linalg.norm(a) > 1e-3 else np.array([1., 0, 0]); b = np.cross(a, d)
        for k in range(sides + 1):
            t = 2 * math.pi * k / sides; r = radii[i] * (1 + folds * (i / (n - 1)) * math.sin(nfold * t + 1.3 * math.sin(2 * t)))
            v = a * math.cos(t) * sq[0] + b * math.sin(t) * sq[1]; P.append(path[i] + v * r); m = a * math.cos(t) / sq[0] + b * math.sin(t) / sq[1]
            N.append(m / np.linalg.norm(m)); T.append((k / sides * 2, i / (n - 1) * 1.0 / uv))
    s = sides + 1
    for i in range(n - 1):
        for k in range(sides): q = i * s + k; I += [q, q + 1, q + s, q + 1, q + s + 1, q + s]
    P, N = np.array(P), np.array(N)
    if folds: N = smooth(P, np.array(I), s)
    f = np.array(I).reshape(-1, 3); g = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]])
    if np.sum(g * N[f[:, 0]]) < 0: f = f[:, ::-1]
    M.add(mat, P, N, T, f.ravel())
    if cap:
        for e, sg in ((0, -1), (n - 1, 1)):
            ring = P[e * s:e * s + sides]; o = ring.mean(0); d = path[min(e + 1, n - 1)] - path[max(e - 1, 0)]; d = d / np.linalg.norm(d) * sg
            q = np.vstack([[o], ring]); f = []
            for k in range(sides): f += [0, 1 + k, 1 + (k + 1) % sides]
            if np.dot(np.cross(q[1] - q[0], q[2] - q[0]), d) < 0: f = np.array(f).reshape(-1, 3)[:, ::-1].ravel()
            M.add(mat, q, [d] * len(q), [(0.5, 0.5)] * len(q), f)


def smooth(P, I, ring):
    f = I.reshape(-1, 3); g = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]]); N = np.zeros_like(P)
    for k in range(3): np.add.at(N, f[:, k], g)
    for i in range(0, len(P), ring): N[i] = N[i + ring - 1] = N[i] + N[i + ring - 1]
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12; c = P.mean(0); return N if np.sum(N * (P - c)) > 0 else -N


def ball(M, mat, c, r, sq=(1, 1, 1), n=18):
    P, N, T, I = [], [], [], []
    for i in range(n // 2 + 1):
        a = math.pi * i / (n // 2)
        for k in range(n + 1):
            b = 2 * math.pi * k / n; v = np.array([math.sin(a) * math.cos(b), math.cos(a), math.sin(a) * math.sin(b)])
            P.append(np.array(c) + v * r * np.array(sq)); m = v / np.array(sq); N.append(m / np.linalg.norm(m)); T.append((k / n, i / n * 2))
    s = n + 1
    for i in range(n // 2):
        for k in range(n): q = i * s + k; I += [q, q + s, q + 1, q + 1, q + s, q + s + 1]
    f = np.array(I).reshape(-1, 3); P = np.array(P); N = np.array(N); g = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]])
    M.add(mat, P, N, T, (f if np.sum(g * N[f[:, 0]]) > 0 else f[:, ::-1]).ravel())


def write_glb(path, M, mats):
    buf = bytearray(); views, acc, prims, images, textures, materials, idx = [], [], [], [], [], [], {}
    def view(b, target=None):
        while len(buf) % 4: buf.append(0)
        views.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': len(b), **({'target': target} if target else {})}); buf.extend(b); return len(views) - 1
    def tex(a, q=92):
        images.append({'bufferView': view(png(a, q)), 'mimeType': 'image/jpeg'}); textures.append({'source': len(images) - 1, 'sampler': 0}); return {'index': len(textures) - 1}
    for name in M.m:
        d = mats[name]; pbr = {'metallicFactor': d.get('metal', 0.0), 'roughnessFactor': d.get('rough', 1.0)}; g = {'name': name, 'pbrMetallicRoughness': pbr}
        if 'col' in d:
            pbr['baseColorTexture'] = tex(d['col']); pbr['metallicRoughnessTexture'] = tex(d['mr'], 88); g['normalTexture'] = dict(tex(d['nrm'], 95), scale=d.get('bump', 1.0)); pbr['metallicFactor'] = 0.0
        if 'tint' in d: pbr['baseColorFactor'] = list(d['tint']) + [1.0]
        if d.get('double'): g['doubleSided'] = True
        idx[name] = len(materials); materials.append(g)
    for name, (P, N, T, I, _) in M.m.items():
        P, N, T, I = np.concatenate(P).astype('<f4'), np.concatenate(N).astype('<f4'), np.concatenate(T).astype('<f4'), np.concatenate(I).astype('<u4')
        N /= np.linalg.norm(N, axis=1, keepdims=True); a = []
        for arr, ty in ((P, 'VEC3'), (N, 'VEC3'), (T, 'VEC2')):
            acc.append({'bufferView': view(arr.tobytes(), 34962), 'componentType': 5126, 'count': len(arr), 'type': ty, **({'min': P.min(0).tolist(), 'max': P.max(0).tolist()} if arr is P else {})}); a.append(len(acc) - 1)
        acc.append({'bufferView': view(I.tobytes(), 34963), 'componentType': 5125, 'count': len(I), 'type': 'SCALAR'})
        prims.append({'attributes': {'POSITION': a[0], 'NORMAL': a[1], 'TEXCOORD_0': a[2]}, 'indices': len(acc) - 1, 'material': idx[name]})
    while len(buf) % 4: buf.append(0)
    j = {'asset': {'version': '2.0', 'generator': 'gen_cabin_20261224.py'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'name': os.path.basename(path)[:-4]}],
         'meshes': [{'primitives': prims}], 'materials': materials, 'accessors': acc, 'bufferViews': views, 'buffers': [{'byteLength': len(buf)}]}
    if images: j.update(images=images, textures=textures, samplers=[{'wrapS': 10497, 'wrapT': 10497, 'magFilter': 9729, 'minFilter': 9987}])
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
    open(path, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(buf)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(buf)) + b'BIN\0' + bytes(buf))
    return sum(len(np.concatenate(v[3])) // 3 for v in M.m.values())


# ------------------------------------------------------------------------------------------------ the room
C = Model(); X, Y, Z = np.eye(3)


def wall(a0, a1, place, A, B, face, opening=None, mat='wall'):
    """Horizontal boards from floor to roof. place(a, y) gives the wall point; an opening (a0, a1, y0, y1) is cut out board by board."""
    y = 0.0
    while y < H + 0.2:
        w = R.uniform(0.17, 0.25); yc = y + w / 2; spans = [(a0, a1)]
        if opening and y + w > opening[2] + 0.02 and y < opening[3] - 0.02: spans = [(a0, opening[0]), (opening[1], a1)]
        for s0, s1 in spans:
            cut = R.uniform(0.3, 0.7) if s1 - s0 > 3 and R.random() < 0.45 else None; parts = [(s0, s1)] if cut is None else [(s0, s0 + (s1 - s0) * cut - 0.004), (s0 + (s1 - s0) * cut + 0.004, s1)]
            for p0, p1 in parts:
                board(C, mat, place((p0 + p1) / 2, yc) + face * R.uniform(-0.012, 0.010), p1 - p0, w - R.uniform(0.004, 0.012), 0.07, A, B, face, rnd=0.032, bow=R.uniform(-0.008, 0.008), twist=R.uniform(-0.05, 0.05), segs=8)
        y += w


wall(-W, W, lambda a, y: np.array([a, y, D0 - 0.03]), X, Y, Z, (BACK_WIN['x0'] - 0.02, BACK_WIN['x1'] + 0.02, BACK_WIN['y0'], BACK_WIN['y1']))
wall(-W, W, lambda a, y: np.array([a, y, D1 + 0.03]), X, Y, -Z)
wall(D0, D1, lambda a, y: np.array([-W - 0.03, y, a]), Z, Y, X)
wall(D0, D1, lambda a, y: np.array([W + 0.03, y, a]), Z, Y, -X, (SIDE_WIN['z0'] - 0.02, SIDE_WIN['z1'] + 0.02, SIDE_WIN['y0'], SIDE_WIN['y1']))
x = -W                                                                                 # floorboards run toward the back wall
while x < W:
    w = R.uniform(0.13, 0.21); cuts = [D0] + sorted(R.uniform(D0 + 0.6, D1 - 0.6, R.integers(0, 3)).tolist()) + [D1]
    for z0, z1 in zip(cuts, cuts[1:]):
        if z1 - z0 > 0.1: board(C, 'floor', (x + w / 2, -0.02 + R.uniform(-0.004, 0.004), (z0 + z1) / 2), z1 - z0 - 0.006, w - R.uniform(0.003, 0.010), 0.04, Z, X, Y, bow=R.uniform(-0.003, 0.003), twist=R.uniform(-0.02, 0.02), segs=5)
    x += w
z = D0
while z < D1:                                                                          # ceiling boards on rafters
    w = R.uniform(0.18, 0.26); board(C, 'beam', (0, H + 0.12, z + w / 2), 2 * W + 0.1, w - 0.006, 0.03, X, Z, -Y, bow=R.uniform(-0.004, 0.004)); z += w
for z in np.arange(D0 + 0.35, D1, 0.92): board(C, 'beam', (0, H + 0.02, z), 2 * W + 0.1, 0.11, 0.17, X, Z, -Y, bow=0.006)
for sx in (-1, 1):
    for z in (D0 + 0.05, D1 - 0.05): board(C, 'beam', (sx * (W - 0.03), H / 2, z), H, 0.13, 0.13, Y, X, Z)
box(C, 'shell', (0, H / 2, D0 - 0.16), (0.001, 0.001, 0.001))                            # (keeps the material used)
SH = 0.12                                                                              # an outer skin so no light leaks between boards; same openings
for (a0, a1, y0, y1) in ((-W - .3, BACK_WIN['x0'], -.2, H + .4), (BACK_WIN['x1'], W + .3, -.2, H + .4), (BACK_WIN['x0'], BACK_WIN['x1'], -.2, BACK_WIN['y0']), (BACK_WIN['x0'], BACK_WIN['x1'], BACK_WIN['y1'], H + .4)):
    box(C, 'shell', ((a0 + a1) / 2, (y0 + y1) / 2, D0 - SH), (a1 - a0, y1 - y0, 0.03))
for (a0, a1, y0, y1) in ((D0 - .3, SIDE_WIN['z0'], -.2, H + .4), (SIDE_WIN['z1'], D1 + .3, -.2, H + .4), (SIDE_WIN['z0'], SIDE_WIN['z1'], -.2, SIDE_WIN['y0']), (SIDE_WIN['z0'], SIDE_WIN['z1'], SIDE_WIN['y1'], H + .4)):
    box(C, 'shell', (W + SH, (y0 + y1) / 2, (a0 + a1) / 2), (0.03, y1 - y0, a1 - a0))
box(C, 'shell', (-W - SH, H / 2, 0), (0.03, H + .8, D1 - D0 + .6)); box(C, 'shell', (0, H / 2, D1 + SH), (2 * W + .6, H + .8, 0.03))
box(C, 'shell', (0, H + 0.2, 0), (2 * W + .6, 0.03, D1 - D0 + .6)); box(C, 'shell', (0, -0.09, 0), (2 * W + .6, 0.03, D1 - D0 + .6))


def window(o, r, face, x0, x1, y0, y1):
    """A two-sash window with a frame and a sill. o origin, r right along the wall, face into the room."""
    at = lambda a, y, f=0.0: o + r * a + Y * y + face * f; cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    for a in (x0 - 0.05, x1 + 0.05): board(C, 'beam', at(a, cy, 0.035), h + 0.2, 0.11, 0.035, Y, r, face)
    board(C, 'beam', at(cx, y1 + 0.06, 0.04), w + 0.26, 0.12, 0.04, r, Y, face); board(C, 'beam', at(cx, y0 - 0.02, 0.075), w + 0.28, 0.13, 0.035, r, face, Y); board(C, 'beam', at(cx, y0 - 0.10, 0.035), w + 0.18, 0.10, 0.03, r, Y, face)
    for k, (s0, s1, f) in enumerate(((y0, cy + 0.02, -0.03), (cy - 0.02, y1, -0.07))):
        for a in (x0 + 0.02, x1 - 0.02): board(C, 'beam', at(a, (s0 + s1) / 2, f), s1 - s0, 0.045, 0.035, Y, r, face, segs=1)
        for y in (s0 + 0.022, s1 - 0.022): board(C, 'beam', at(cx, y, f), w, 0.045, 0.035, r, Y, face, segs=1)
        board(C, 'beam', at(cx, (s0 + s1) / 2, f), s1 - s0, 0.018, 0.02, Y, r, face, segs=1)


window(np.array([0, 0, D0]), X, Z, **BACK_WIN)
window(np.array([W, 0, 0]), Z, -X, SIDE_WIN['z0'], SIDE_WIN['z1'], SIDE_WIN['y0'], SIDE_WIN['y1'])

# the bed: rope-strung, against the front wall, foot toward the room. The camera lies on the floor beneath it
BX0, BX1, BZ0, BZ1 = -0.98, 0.42, 0.62, 2.42
for bx in (BX0, BX1):
    for bz in (BZ0, BZ1): board(C, 'beam', (bx, 0.42 if bz == BZ0 else 0.60, bz), 0.84 if bz == BZ0 else 1.2, 0.075, 0.075, Y, X, Z, segs=3)
    board(C, 'beam', (bx, 0.43, (BZ0 + BZ1) / 2), BZ1 - BZ0, 0.12, 0.04, Z, Y, X, segs=4)
for bz, y, w in ((BZ0, 0.43, 0.12), (BZ1, 0.43, 0.12), (BZ1, 0.95, 0.3), (BZ0, 0.74, 0.08)): board(C, 'beam', ((BX0 + BX1) / 2, y, bz), BX1 - BX0, w, 0.04, X, Y, Z, segs=4)
for k in range(9):
    a = BX0 + (k + 0.5) * (BX1 - BX0) / 9; tube(C, 'rope', [(a, 0.43 - 0.045 * math.sin(math.pi * t), BZ0 + t * (BZ1 - BZ0)) for t in np.linspace(0, 1, 9)], [0.006] * 9, 6, cap=False)
for k in range(11):
    b = BZ0 + (k + 0.5) * (BZ1 - BZ0) / 11; tube(C, 'rope', [(BX0 + t * (BX1 - BX0), 0.438 - 0.05 * math.sin(math.pi * t) * math.sin(math.pi * (k + .5) / 11), b) for t in np.linspace(0, 1, 9)], [0.006] * 9, 6, cap=False)


def sheet(mat, fn, nu, nv, uv):
    P = np.array([[fn(i / nu, j / nv) for i in range(nu + 1)] for j in range(nv + 1)]); T = np.array([[(i / nu * uv[0], j / nv * uv[1]) for i in range(nu + 1)] for j in range(nv + 1)])
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; I = []
    for j in range(nv):
        for i in range(nu): q = j * (nu + 1) + i; I += [q, q + nu + 1, q + 1, q + 1, q + nu + 1, q + nu + 2]
    C.add(mat, P.reshape(-1, 3), N.reshape(-1, 3), T.reshape(-1, 2), I)


sag = lambda u, v: 0.05 * math.sin(math.pi * u) * math.sin(math.pi * v)
sheet('tick', lambda u, v: (BX0 + 0.03 + u * (BX1 - BX0 - 0.06), 0.455 - sag(u, v) + 0.006 * math.sin(23 * u + 5 * v), BZ0 + 0.03 + v * (BZ1 - BZ0 - 0.06)), 24, 28, (3, 4))      # the mattress seen from below
sheet('quilt', lambda u, v: (BX0 - 0.02 + u * (BX1 - BX0 + 0.04), 0.66 - 0.6 * sag(u, v) + 0.02 * math.sin(9 * u + 3 * v) * math.sin(7 * v), BZ0 + v * (BZ1 - BZ0)), 24, 30, (1.5, 2))
# the quilt hangs over the foot of the bed, dragged down on one side: a ragged edge across the top of the under-bed view
hang = lambda u: 0.195 + 0.04 * math.sin(3.1 * u + 0.4) + 0.12 * u ** 3
sheet('quilt', lambda u, v: (BX0 - 0.03 + u * (BX1 - BX0 + 0.06), 0.665 - v * (0.665 - 0.665 + hang(u) + 0.06), BZ0 - 0.045 - 0.022 * math.sin(26 * u + 1.5 * math.sin(9 * u)) * (0.2 + v) - 0.012 * v), 90, 14, (1.6, 0.4))
for sx, xx in ((-1, BX0 - 0.05), (1, BX1 + 0.05)):
    sheet('quilt', lambda u, v: (xx + sx * 0.02 * math.sin(31 * u) * (0.2 + v), 0.665 - v * (0.17 + 0.05 * math.sin(5 * u + sx)), BZ0 + u * (BZ1 - BZ0)), 80, 10, (2, 0.35))

# table with an oil lamp, left of the bed; a ladder-back chair knocked over; a trunk; a peg rail
TX, TZ = -1.72, 0.15
for k in range(4): board(C, 'beam', (TX - 0.27 + 0.18 * k, 0.73, TZ), 0.86, 0.176, 0.028, Z, X, Y, segs=2)
for dx in (-0.27, 0.27):
    for dz in (-0.36, 0.36): board(C, 'beam', (TX + dx, 0.36, TZ + dz), 0.72, 0.055, 0.055, Y, X, Z, segs=1)
    board(C, 'beam', (TX + dx, 0.66, TZ), 0.72, 0.09, 0.022, Z, Y, X, segs=1)
LX, LZ = TX + 0.05, TZ - 0.08
tube(C, 'brass', [(LX, y, LZ) for y in (0.745, 0.755, 0.77, 0.80, 0.84, 0.88, 0.90, 0.92, 0.935)], [0.075, 0.075, 0.03, 0.022, 0.06, 0.075, 0.06, 0.03, 0.034], 20)
cx, cz = 1.35, 0.35                                                                    # the chair, on its side
for dy in (0.03, 0.44): board(C, 'beam', (cx, dy, cz - 0.18), 1.0, 0.035, 0.035, (1, 0, 0.15), Y, Z, segs=2); board(C, 'beam', (cx - 0.28, dy, cz + 0.2), 0.45, 0.035, 0.035, (1, 0, 0.15), Y, Z, segs=1)
for k in range(3): board(C, 'beam', (cx + 0.14 + 0.13 * k, 0.235, cz - 0.17 + 0.02 * k), 0.40, 0.06, 0.014, Y, X, Z, segs=1)
board(C, 'beam', (cx - 0.09, 0.235, cz + 0.02), 0.42, 0.38, 0.025, Y, (0.15, 0, 1), (1, 0, -0.15), segs=1)
box(C, 'beam', (1.86, 0.21, -1.75), (0.72, 0.42, 0.42)); box(C, 'beam', (1.86, 0.44, -1.75), (0.76, 0.05, 0.46))
for dx in (-0.22, 0.22): box(C, 'iron', (1.86 + dx, 0.235, -1.535), (0.035, 0.47, 0.008))
board(C, 'beam', (-W + 0.02, 1.62, -0.9), 1.1, 0.09, 0.025, Z, Y, X, segs=1)
for k in range(4): tube(C, 'beam', [(-W + 0.03, 1.62, -1.3 + 0.27 * k), (-W + 0.13, 1.65, -1.3 + 0.27 * k)], [0.012, 0.014], 8)
tube(C, 'quilt', [(-W + 0.11, y, -1.03 + 0.01 * math.sin(6 * y)) for y in np.linspace(1.64, 0.75, 9)], [0.03, 0.07, 0.09, 0.10, 0.11, 0.115, 0.12, 0.13, 0.13], 24, squash=(1.5, 0.45), folds=0.2)   # a shawl on a peg

MATS = dict([wood('wall', (0.47, 0.36, 0.26), (0.13, 0.09, 0.065), 11), wood('floor', (0.40, 0.31, 0.23), (0.10, 0.075, 0.055), 23, rough=(0.30, 0.62), worn=1.0), wood('beam', (0.36, 0.26, 0.18), (0.09, 0.06, 0.045), 37),
             cloth('quilt', (0.4, 0.4, 0.4), 5, [(0.42, 0.33, 0.27), (0.30, 0.34, 0.40), (0.50, 0.46, 0.38), (0.36, 0.20, 0.18), (0.27, 0.25, 0.24)]), cloth('tick', (0.52, 0.49, 0.42), 6)])
MATS['quilt']['double'] = MATS['tick']['double'] = True; MATS['wall']['bump'] = 1.2
MATS.update(shell=dict(tint=(0.012, 0.010, 0.009), rough=1.0), rope=dict(tint=(0.30, 0.23, 0.14), rough=0.95), brass=dict(tint=(0.42, 0.28, 0.12), rough=0.38, metal=1.0), iron=dict(tint=(0.05, 0.05, 0.05), rough=0.5, metal=1.0))
tri = {'cabin': write_glb(os.path.join(OUT, 'cabin.glb'), C, MATS)}

# ------------------------------------------------------------------------------------------------ stand-ins
S = Model()
def skirt(x, z, r, mat, turn=0.0):
    tube(S, mat, [(x + 0.05 * t, 1.02 - 0.93 * t, z) for t in np.linspace(0, 1, 10)], [0.15 + (r - 0.15) * t ** 0.8 for t in np.linspace(0, 1, 10)], 72, folds=0.10, nfold=11)
    for s in (-1, 1): boot(x + 0.05 + s * 0.09, z - 0.10, turn + s * 0.15)
def torso(x, z, mat):                                                                    # waist to shoulders, arms at the sides; heads are never in frame
    tube(S, mat, [(x, 0.96, z), (x, 1.10, z), (x, 1.32, z), (x, 1.46, z)], [0.165, 0.155, 0.19, 0.13], 28, squash=(1.05, 0.68))
    for s in (-1, 1): tube(S, mat, [(x + s * 0.18, 1.42, z), (x + s * 0.23, 1.15, z + 0.02), (x + s * 0.21, 0.90, z - 0.05)], [0.055, 0.045, 0.036], 14); ball(S, 'hand', (x + s * 0.21, 0.85, z - 0.06), 0.04, (0.7, 1.4, 0.9))
def boot(x, z, a):
    d = np.array([math.sin(a), 0, -math.cos(a)]); p = np.array([x, 0, z]); tube(S, 'boot', [p + Y * 0.30, p + Y * 0.12, p + Y * 0.06], [0.05, 0.048, 0.052], 14)
    ball(S, 'boot', p + d * 0.07 + Y * 0.038, 0.05, (1.0, 0.75, 1.0)); ball(S, 'boot', p + d * 0.13 + Y * 0.032, 0.045, (1.0, 0.7, 1.1)); ball(S, 'boot', p + Y * 0.035, 0.05, (1, 0.7, 1))
def trousers(x, z, a):
    for s in (-1, 1): tube(S, 'cloth_b', [(x + s * 0.11, 1.0, z), (x + s * 0.12, 0.5, z + 0.01), (x + s * 0.12, 0.10, z)], [0.10, 0.075, 0.075], 20); boot(x + s * 0.12, z - 0.02, a + s * 0.2)
skirt(-1.42, -0.62, 0.36, 'cloth_a', 0.3); trousers(0.62, -0.95, -0.5); skirt(1.16, -0.30, 0.33, 'cloth_c', -0.6)
torso(-1.42, -0.62, 'cloth_a'); torso(0.62, -0.95, 'cloth_b'); torso(1.16, -0.30, 'cloth_c')
tri['onlookers'] = write_glb(os.path.join(OUT, 'onlookers.glb'), S, {'cloth_a': dict(tint=(0.05, 0.045, 0.05), rough=0.95), 'cloth_b': dict(tint=(0.045, 0.04, 0.035), rough=0.95), 'cloth_c': dict(tint=(0.07, 0.05, 0.045), rough=0.95), 'boot': dict(tint=(0.02, 0.016, 0.013), rough=0.55), 'hand': dict(tint=(0.10, 0.06, 0.042), rough=0.6)})

G = Model(); mx, mz = MILLY_X, D0 + 0.02                                                # she faces the wall, climbing; the head has turned back over her left shoulder
hip, chest = np.array([mx, 0.98, mz + 0.27]), np.array([mx + 0.02, 1.40, mz + 0.20])
tube(G, 'dress', [hip - Y * 0.02, hip * 0.6 + chest * 0.4, chest, chest + Y * 0.10, chest + Y * 0.15], [0.165, 0.14, 0.17, 0.12, 0.055], 28, squash=(1.0, 0.72))
tube(G, 'dress', [hip + Y * 0.02, hip - Y * 0.12, (mx - 0.01, 0.72, mz + 0.30), (mx - 0.02, 0.56, mz + 0.31), (mx - 0.02, 0.42, mz + 0.30)], [0.16, 0.20, 0.235, 0.26, 0.275], 72, squash=(1.0, 0.74), folds=0.12, nfold=10)
def limb(pts, r, mat): tube(G, mat, pts, r, 14); [ball(G, mat, p, q) for p, q in zip(pts[1:-1], r[1:-1])]
sh = chest + Y * 0.07
limb([sh - X * 0.15, (mx - 0.36, 1.66, mz + 0.20), (mx - 0.30, 1.92, mz + 0.055)], [0.058, 0.046, 0.036], 'dress'); limb([sh + X * 0.15, (mx + 0.40, 1.50, mz + 0.22), (mx + 0.44, 1.74, mz + 0.055)], [0.058, 0.046, 0.036], 'dress')
for hx, hy, s in ((mx - 0.295, 1.945, -1), (mx + 0.445, 1.765, 1)):                      # hands flat on the boards, long fingers spread
    ball(G, 'skin', (hx, hy, mz + 0.03), 0.042, (0.95, 1.1, 0.42))
    for a in (-0.75, -0.3, 0.05, 0.4): limb([(hx + 0.03 * math.sin(a), hy + 0.03, mz + 0.03), (hx + 0.075 * math.sin(a), hy + 0.085 * math.cos(a), mz + 0.045), (hx + 0.115 * math.sin(a), hy + 0.13 * math.cos(a), mz + 0.018)], [0.010, 0.009, 0.006], 'skin')
limb([(mx - 0.09, 0.60, mz + 0.27), (mx - 0.12, 0.30, mz + 0.20), (mx - 0.11, 0.17, mz + 0.10)], [0.055, 0.045, 0.030], 'skin'); limb([(mx + 0.10, 0.70, mz + 0.27), (mx + 0.24, 0.62, mz + 0.24), (mx + 0.23, 0.40, mz + 0.10)], [0.055, 0.048, 0.030], 'skin')
for fx, fy in ((mx - 0.11, 0.135), (mx + 0.23, 0.365)): ball(G, 'skin', (fx, fy + 0.02, mz + 0.06), 0.045, (0.8, 1.7, 0.75))
hd = chest + np.array([-0.02, 0.30, 0.03]); tube(G, 'skin', [chest + Y * 0.12, hd - Y * 0.05], [0.045, 0.042], 14); ball(G, 'skin', hd, 0.098, (0.86, 1.12, 0.98)); ball(G, 'hair', hd + np.array([0.022, 0.022, -0.012]), 0.103, (0.90, 1.06, 0.98)); ball(G, 'hair', hd + np.array([0.105, -0.015, 0.0]), 0.045)
tri['milly'] = write_glb(os.path.join(OUT, 'milly.glb'), G, {'dress': dict(tint=(0.20, 0.185, 0.16), rough=0.95), 'skin': dict(tint=(0.13, 0.075, 0.05), rough=0.6), 'hair': dict(tint=(0.32, 0.32, 0.32), rough=0.85)})

Q = Model(); rr = np.random.default_rng(7)
for _ in range(260): px, py, pz, ln = rr.uniform(-0.2, 2.0), rr.uniform(0.4, 3.4), rr.uniform(-3.5, -2.62), rr.uniform(0.05, 0.13); tube(Q, 'rain', [(px, py, pz), (px - 0.10 * ln, py - ln, pz)], [0.0011, 0.0011], 4, cap=False)
tri['rain'] = write_glb(os.path.join(OUT, 'rain.glb'), Q, {'rain': dict(tint=(0.8, 0.85, 0.9), rough=0.2)})

n, m = 1024, 768                                                                       # what is outside the window: a storm sky over pines
yy, xx = np.mgrid[0:m, 0:n]; cl = field(n, m, 150, 70, seed=3) * 0.5 + field(n, m, 50, 26, seed=4) * 0.25; sky = np.clip(0.62 + 0.16 * cl - 0.18 * (yy / m), 0, 1)
tree = np.zeros((m, n)); tr = np.random.default_rng(21)
for _ in range(90):                                                                     # a ragged far tree line, small and soft
    tx, top, wd = tr.uniform(0, n), tr.uniform(0.50, 0.70) * m, tr.uniform(12, 34); k = np.clip((yy - top) / (m - top), 0, 1); tree = np.maximum(tree, ((np.abs(xx - tx) < wd * k * (0.62 + 0.38 * np.abs(((yy - top) / 9.0) % 1.0)) + 2) & (yy > top)) * tr.uniform(0.55, 0.85))
lum = gaussian_filter(sky * (1 - tree) + 0.16 * tree, 2.4); lum = np.clip(lum + 0.05 * np.clip(field(n, m, 1.2, 26, seed=8), 0, 3), 0, 1)
Image.fromarray((np.clip(np.stack([lum * 0.80, lum * 0.93, lum], -1), 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, 'storm.png'))

# ------------------------------------------------------------------------------------------------ vork scenes
aim = lambda o, d: [round(o[i] + d[i], 4) for i in range(3)]
wc = np.array([W, (SIDE_WIN['y0'] + SIDE_WIN['y1']) / 2, (SIDE_WIN['z0'] + SIDE_WIN['z1']) / 2]); hit = np.array([MILLY_X + 0.05, 1.12, D0]); ld = (hit - wc) / np.linalg.norm(hit - wc)
FLASH = [(0.0, .0), (1.30, .0), (1.34, 1.0), (1.42, .25), (1.50, .9), (1.66, .12), (2.05, .0), (3.20, .0), (3.24, .35), (3.40, .0), (4.55, .0), (4.58, .6), (4.66, .1), (4.72, 1.0), (4.95, .3), (5.35, .0), (6.10, .0), (6.14, .3), (6.30, .0), (7.40, .0), (7.44, .8), (7.55, .15), (7.62, 1.0), (7.90, .35), (8.3, .0), (9.0, .0)]
# how far up the wall she has climbed (metres): she waits through each strike and moves in the dark after it
CLIMB = [(0.0, -0.11), (1.9, -0.11), (2.5, -0.02), (2.9, 0.00), (3.6, 0.16), (4.2, 0.26), (5.2, 0.27), (5.8, 0.42), (6.6, 0.60), (7.2, 0.74), (8.1, 0.75), (9.0, 0.98)]
LIGHTNING, STORM_LOW, STORM_HIGH, LAMP, BOUNCE = 26.0, 0.22, 3.4, 26.0, (6.0, 26.0)
EXPOSURE = 0.7


def nodes(cast, aura=False):
    N = [{'type': 'asset', 'name': 'cabin', 'file': 'cabin.glb'}, {'type': 'asset', 'name': 'rain', 'file': 'rain.glb'},
         {'type': 'mesh', 'name': 'storm', 'geometry': {'std': 'grid', 'size': [9, 6.75], 'segments': [1, 1]}, 'materials': ['storm'], 'translation': [0.8, 2.0, -6.2], 'rotation': {'euler': [math.pi / 2, 0, 0]}},
         {'type': 'light', 'name': 'lightning', 'shape': 'sun', 'translation': aim(wc, -ld * 6), 'target': aim(wc, ld), 'energy': 0.0, 'angle': 0.03, 'color': [0.72, 0.84, 1.0]},
         {'type': 'light', 'name': 'nightwash', 'shape': 'sun', 'translation': aim(wc, -ld * 6), 'target': aim(wc, ld), 'energy': 1.1, 'angle': 0.25, 'color': [0.45, 0.62, 1.0]},
         {'type': 'light', 'name': 'bounce', 'shape': 'point', 'translation': [0.7, 1.95, -0.2], 'energy': BOUNCE[0], 'radius': 0.7, 'color': [0.55, 0.72, 1.0]},     # helps the flash fill the room
         {'type': 'light', 'name': 'sky', 'shape': 'environment', 'energy': 0.02, 'color': [0.35, 0.5, 0.8]},
         {'type': 'mesh', 'name': 'flame', 'geometry': {'std': 'sphere', 'radius': 0.011, 'segments': 16, 'rings': 10}, 'materials': ['flame'], 'translation': [LX, 0.985, LZ], 'scale': [1, 2.4, 1]},
         {'type': 'mesh', 'name': 'chimney', 'geometry': {'std': 'revolve', 'profile': [[0.030, 0.935], [0.042, 0.98], [0.040, 1.02], [0.026, 1.08], [0.024, 1.18]], 'segments': 32}, 'materials': ['glass'], 'translation': [LX, 0, LZ], 'visible_shadow': False},
         {'type': 'light', 'name': 'lamp', 'shape': 'point', 'translation': [LX, 1.0, LZ], 'energy': LAMP, 'radius': 0.025, 'color': [1.0, 0.56, 0.22]}]
    for c in cast: N.append({'type': 'asset', 'name': c, 'file': c + '.glb'})
    if aura:                                                                            # her red, #e2533b, as a light between her and the wall: it rims her outline
        for k, (dx, y) in enumerate(((0.0, 1.35), (0.0, 0.75))): N.append({'type': 'light', 'name': 'aura%d' % k, 'shape': 'point', 'translation': [MILLY_X + dx, y, D0 + 0.10], 'energy': 3.0, 'radius': 0.05, 'color': [0.76, 0.087, 0.044]})
    return N


MATERIALS = {'storm': {'inputs': {'base_color': [0, 0, 0], 'specular_weight': 0.0, 'emission_color': {'image': 'storm'}, 'emission_luminance': STORM_LOW}},
             'flame': {'inputs': {'base_color': [0, 0, 0], 'emission_color': [1.0, 0.55, 0.18], 'emission_luminance': 60}},
             'glass': {'inputs': {'base_color': [1, 1, 1], 'transmission_weight': 1.0, 'geometry_thin_walled': True, 'specular_roughness': 0.05}}}
fl = np.random.default_rng(3)
CAMS = {  # name: position, look-at, lens, end position, size
    'underbed': ((-0.36, 0.15, 1.10), (-0.46, 0.66, D0), 23, (-0.35, 0.145, 1.00), (1920, 1080)),
    'wide': ((1.75, 1.45, 2.15), (-0.55, 1.05, D0), 24, (1.62, 1.42, 1.95), (1920, 1080)),
    'wall': ((0.55, 0.85, 0.05), (MILLY_X, 1.18, D0), 32, (0.42, 0.80, -0.15), (1920, 1080)),
    'tall': ((-0.46, 0.16, 0.98), (-0.62, 0.86, D0), 20, (-0.46, 0.155, 0.92), (1080, 1920))}
for cam, (p, t, lens, q, size) in CAMS.items():
    for tag, cast, aura in (('empty', [], False), ('standins', ['onlookers', 'milly'] if cam in ('underbed', 'tall') else ['milly'], True)):
        N = nodes(cast, aura); inp = {'lens': lens, 'use_dof': False}
        N.append({'type': 'camera', 'name': 'cam', 'translation': list(p), 'target': list(t), 'material': {'program': 'std/camera', 'inputs': inp}})
        up = [] if 'milly' not in cast else [{'path': ['nodes', 'milly', 'translation'], 'interpolation': 'CUBICSPLINE', 'keys': [[a, [0, round(b, 3), 0]] for a, b in CLIMB]}] + \
             [{'path': ['nodes', 'aura%d' % k, 'translation'], 'interpolation': 'CUBICSPLINE', 'keys': [[a, [MILLY_X, round(y + b, 3), D0 + 0.10]] for a, b in CLIMB]} for k, y in enumerate((1.35, 0.75))]
        tracks = up + [{'path': ['nodes', 'lightning', 'energy'], 'keys': [[a, round(LIGHTNING * b, 3)] for a, b in FLASH]},
                  {'path': ['nodes', 'bounce', 'energy'], 'keys': [[a, round(BOUNCE[0] + (BOUNCE[1] - BOUNCE[0]) * b, 3)] for a, b in FLASH]},
                  {'path': ['materials', 'storm', 'inputs', 'emission_luminance'], 'keys': [[a, round(STORM_LOW + (STORM_HIGH - STORM_LOW) * b, 3)] for a, b in FLASH]},
                  {'path': ['nodes', 'lamp', 'energy'], 'keys': [[k / 6, round(LAMP * (0.86 + 0.26 * fl.random()), 3)] for k in range(DUR * 6 + 1)]},
                  {'path': ['nodes', 'rain', 'translation'], 'keys': [k for i in range(int(DUR / 0.25)) for k in ([round(i * 0.25, 4), [0, 0.9, 0]], [round(i * 0.25 + 0.2499, 4), [-0.09, -0.9, 0]])]},
                  {'path': ['nodes', 'cam', 'translation'], 'interpolation': 'CUBICSPLINE', 'keys': [[0, list(p)], [DUR, list(q)]]}]
        json.dump({'version': 2, 'render': {'resolution': list(size), 'fps': FPS, 'duration': DUR, 'camera': 'cam'}, 'composition': {'view': {'program': 'std/agx', 'inputs': {'exposure': EXPOSURE}}}, 'images': {'storm': {'file': 'storm.png'}}, 'materials': MATERIALS, 'nodes': N, 'animation': [{'tracks': tracks}]},
                  open(os.path.join(OUT, 'cabin-%s-%s.json' % (cam, tag)), 'w'), indent=1)
print('wrote', OUT, 'triangles:', tri, 'files:', {f: os.path.getsize(os.path.join(OUT, f)) // 1024 for f in sorted(os.listdir(OUT)) if f.endswith(('.glb', '.png'))}, 'KB')
