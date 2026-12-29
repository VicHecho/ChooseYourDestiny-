# Spinning tumbled-sardonyx turntable for the "Sardonyx for sale" promo card. 2026-12-29
# Pure numpy: sphere-traced pebble (ellipsoid + smooth noise), solid banded-agate texture (sard red-orange,
# brown, white onyx bands, a few "eyes"), polished highlights. Writes N RGBA frames and a WebP sprite sheet.
# Usage: python3 tools/earthy-gen/sardonyx_spin_20261229.py <out_dir> [frames=48] [size=600]
import sys, os, math
import numpy as np
from PIL import Image

OUT = sys.argv[1]; NF = int(sys.argv[2]) if len(sys.argv) > 2 else 48; SZ = int(sys.argv[3]) if len(sys.argv) > 3 else 600
SS = 1.5                                   # supersampling
RES = int(SZ * SS)
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(29)

RAD = np.array([1.0, 0.70, 0.60])          # tumbled oval
def wave_set(n, freq, amp):
    d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True)
    return d * freq * rng.uniform(0.7, 1.3, size=(n, 1)), rng.uniform(0, 6.283, n), amp * rng.uniform(0.6, 1.0, n)
SHAPE = wave_set(7, 2.4, 0.05)             # gentle lumps
WARP = [wave_set(6, 2.1, 0.34) for _ in range(3)]
TONE = wave_set(5, 1.3, 1.0)
EYES = np.array([[0.55, 0.25, 0.42], [-0.2, 0.45, -0.38]])

def waves(p, W):
    D, P, A = W
    return (np.sin(p @ D.T + P) * A).sum(-1)

def sdf(p):
    k0 = np.linalg.norm(p / RAD, axis=-1); k1 = np.linalg.norm(p / (RAD * RAD), axis=-1)
    egg = 1 + 0.10 * np.tanh(2.5 * p[..., 0])                 # one end a little fuller
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6) * egg - waves(p, SHAPE)

def normal(p):
    e = 1e-3; n = np.zeros_like(p)
    for i in range(3):
        d = np.zeros(3); d[i] = e
        n[..., i] = sdf(p + d) - sdf(p - d)
    return n / np.linalg.norm(n, axis=-1, keepdims=True)

def mix(a, b, t):
    return a + (b - a) * t[..., None]

C_SARD = np.array([0.62, 0.20, 0.07]); C_AMBER = np.array([0.90, 0.50, 0.17]); C_BROWN = np.array([0.30, 0.10, 0.04])
C_WHITE = np.array([0.95, 0.90, 0.82]); C_DARK = np.array([0.13, 0.05, 0.02])

def albedo(p):
    q = p + np.stack([waves(p, W) for W in WARP], -1)
    r = np.linalg.norm(q - np.array([0.30, 0.12, -0.18]), axis=-1)
    tone = 0.5 + 0.5 * np.tanh(waves(p, TONE))
    base = mix(mix(C_SARD, C_AMBER, tone * 0.8), C_BROWN, np.clip(0.55 - tone, 0, 1) * 1.2)
    ph = 31 * r + 2.6 * waves(p * 1.3, TONE) + 4 * np.sin(9 * r)          # uneven spacing
    band = 0.5 + 0.5 * np.sin(ph)
    soft = 0.5 + 0.5 * np.sin(ph * 0.5 + 1.3)                           # broad light/dark layers
    base = base * (0.84 + 0.36 * soft)[..., None]
    white = np.clip((band - 0.93) / 0.04, 0, 1) * np.clip((tone - 0.15) * 3, 0, 1)
    cream = np.clip((band - 0.80) / 0.10, 0, 1) * 0.35
    dark = np.clip((0.07 - band) / 0.05, 0, 1)
    col = mix(base, C_WHITE, np.clip(white * 0.95 + cream, 0, 1))
    col = mix(col, C_DARK, dark * 0.6)
    for e in EYES:                                             # small orbicular "eyes"
        de = np.linalg.norm(p - e, axis=-1)
        ring = 0.5 + 0.5 * np.cos(de * 95)
        m = np.clip((0.13 - de) / 0.04, 0, 1)
        col = mix(col, mix(C_WHITE, C_SARD, ring), m * 0.7)
        col = mix(col, C_DARK, np.clip((0.025 - de) / 0.01, 0, 1) * 0.8)
    return col

def rot(theta, tilt):
    cy, sy, cx, sx = math.cos(theta), math.sin(theta), math.cos(tilt), math.sin(tilt)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]); Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    return Rx @ Ry

L = np.array([-0.45, 0.65, 0.62]); L /= np.linalg.norm(L)
V = np.array([0, 0, 1.0]); H = (L + V) / np.linalg.norm(L + V)
L2 = np.array([0.7, -0.2, 0.5]); L2 /= np.linalg.norm(L2)

def frame(i):
    M = rot(2 * math.pi * i / NF, math.radians(18))            # object -> world
    xs = (np.arange(RES) + 0.5) / RES * 2.6 - 1.3
    X, Y = np.meshgrid(xs, -xs)
    inside = X * X + Y * Y < 1.25 ** 2
    px, py = X[inside], Y[inside]
    o = np.stack([px, py, np.full_like(px, 2.0)], -1)          # orthographic rays toward -z
    d = np.array([0, 0, -1.0])
    t = np.full(px.shape, 0.6); hit = np.zeros(px.shape, bool)
    Mi = M.T
    for _ in range(48):
        p = (o + t[:, None] * d) @ Mi.T
        s = sdf(p)
        hit |= s < 2e-3
        t = np.where(hit, t, t + np.maximum(s * 0.8, 2e-3))
    hit &= t < 3.6
    img = np.zeros((RES, RES, 4))
    ph = (o[hit] + t[hit][:, None] * d) @ Mi.T                 # object-space hit points
    n_obj = normal(ph); n = n_obj @ M.T                         # world normal
    a = albedo(ph)
    diff = np.clip(n @ L, 0, 1); diff2 = np.clip(n @ L2, 0, 1)
    spec = np.clip(n @ H, 0, 1) ** 90 * 1.1 + np.clip(n @ H, 0, 1) ** 12 * 0.08
    fres = (1 - np.clip(n @ V, 0, 1)) ** 3
    col = a * (0.32 + 0.78 * diff + 0.22 * diff2)[:, None] + a * (0.18 * (1 - diff))[:, None]   # a little inner glow
    col = col + spec[:, None] + fres[:, None] * np.array([0.30, 0.22, 0.18])
    col = np.clip(col, 0, 1) ** (1 / 1.1)
    out = np.zeros((inside.sum(), 4)); out[hit, :3] = col; out[hit, 3] = 1
    img[inside] = out
    im = Image.fromarray((img * 255).astype(np.uint8), 'RGBA').resize((SZ, SZ), Image.LANCZOS)
    return im

frames = []
for i in range(NF):
    im = frame(i); frames.append(im)
    im.save(os.path.join(OUT, 'sardonyx-spin-%02d-20261229.png' % i))
cols = 8; rows = math.ceil(NF / cols)
sheet = Image.new('RGBA', (cols * SZ, rows * SZ), (0, 0, 0, 0))
for i, im in enumerate(frames):
    sheet.paste(im, ((i % cols) * SZ, (i // cols) * SZ))
sheet.save(os.path.join(OUT, 'sardonyx-spin-sheet-20261229.webp'), quality=88, method=6)
print('spin ok', NF, 'frames', SZ, 'px', 'sheet', sheet.size)
