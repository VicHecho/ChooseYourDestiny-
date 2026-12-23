"""Set-building tools shared by A Strange World sets.   2026-12-23
Boards, round shapes, cushions, wood grain, cloth, and writing it all out as one textured .glb. First used in Milly's cabin.
Call seed(n) first so a set always builds the same way. Units are metres.
"""
import io, json, math, os, struct
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

R = np.random.default_rng(1)


def seed(n):
    global R
    R = np.random.default_rng(n)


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
    j = {'asset': {'version': '2.0', 'generator': 'setkit_20261223.py'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'name': os.path.basename(path)[:-4]}],
         'meshes': [{'primitives': prims}], 'materials': materials, 'accessors': acc, 'bufferViews': views, 'buffers': [{'byteLength': len(buf)}]}
    if images: j.update(images=images, textures=textures, samplers=[{'wrapS': 10497, 'wrapT': 10497, 'magFilter': 9729, 'minFilter': 9987}])
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4)
    open(path, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(buf)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(buf)) + b'BIN\0' + bytes(buf))
    return sum(len(np.concatenate(v[3])) // 3 for v in M.m.values())


def cushion(M, mat, c, size, r=0.06, puff=0.03, wob=0.006, n=22, uv=0.38, tilt=0.0):
    """An upholstered block: rounded edges, a soft bulge on every face and a little unevenness. tilt leans it back (degrees)."""
    h = np.array(size, float) / 2; ph = R.uniform(0, 6.28, 6); ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    for ax in range(3):
        for sg in (-1, 1):
            u, v = [(1, 2), (2, 0), (0, 1)][ax]; g = np.linspace(-1, 1, n + 1); g = np.sign(g) * (1 - (1 - np.abs(g)) ** 1.35); a, b = np.meshgrid(g, g); p = np.zeros((n + 1, n + 1, 3)); p[..., ax] = sg * h[ax]; p[..., u] = a * h[u]; p[..., v] = b * h[v]
            q = np.clip(p, -(h - r), h - r); d = p - q; l = np.linalg.norm(d, axis=2, keepdims=True); p2 = q + d / np.maximum(l, 1e-9) * r
            f = (1 - a ** 2) * (1 - b ** 2); p2[..., ax] += sg * (puff * f + wob * f ** 0.4 * (np.sin(3.1 * a + ph[ax]) + np.sin(4.3 * b + 2 * a + ph[ax + 3])))
            T = np.stack([p[..., u], p[..., v]], -1) / uv + ph[0]
            if ax == 0: T = np.stack([p[..., 2], p[..., 1]], -1) / uv + ph[0]
            if ax == 1: T = np.stack([p[..., 0], p[..., 2]], -1) / uv + ph[0]
            N = np.cross(np.gradient(p2, axis=1), np.gradient(p2, axis=0)); N *= sg * 1.0; N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9
            if np.sum(N[..., ax]) * sg < 0: N = -N
            I = []
            for y in range(n):
                for x in range(n): k = y * (n + 1) + x; I += [k, k + 1, k + n + 1, k + 1, k + n + 2, k + n + 1]
            P, NN = p2.reshape(-1, 3), N.reshape(-1, 3); F = np.array(I).reshape(-1, 3); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
            if np.sum(fn * NN[F[:, 0]]) < 0: F = F[:, ::-1]
            rot = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]); M.add(mat, P @ rot.T + np.array(c), NN @ rot.T, T.reshape(-1, 2), F.ravel())


def lathe(M, mat, c, prof, sides=48, uv=0.3):
    """Turn a profile [(radius, height), ...] around the vertical: lamp bases, shades, glasses, bowls."""
    prof = np.array(prof, float); P, N, T, I = [], [], [], []; d = np.gradient(prof, axis=0); nn = np.stack([d[:, 1], -d[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9
    for i, (r, y) in enumerate(prof):
        for k in range(sides + 1): t = 2 * math.pi * k / sides; P.append((c[0] + r * math.cos(t), c[1] + y, c[2] + r * math.sin(t))); N.append((nn[i, 0] * math.cos(t), nn[i, 1], nn[i, 0] * math.sin(t))); T.append((k / sides * 3, y / uv))
    s = sides + 1
    for i in range(len(prof) - 1):
        for k in range(sides): q = i * s + k; I += [q, q + 1, q + s, q + 1, q + s + 1, q + s]
    P, N, F = np.array(P), np.array(N), np.array(I).reshape(-1, 3); g = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    if np.sum(g * N[F[:, 0]]) < 0: F = F[:, ::-1]
    M.add(mat, P, N, T, F.ravel())
