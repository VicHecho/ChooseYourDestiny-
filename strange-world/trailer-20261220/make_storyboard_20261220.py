#!/usr/bin/env python3
"""A Strange World · trailer v1 · storyboard video cut to score cue 05 · 2026-12-20

Builds a 2:00 storyboard (previz) of the trailer: every shot of TRAILER-shot-list-20261220.md in its place, cut on the
drum hits of the score, with the real character models walking and running (quick flat renders), drawn stand-in sets,
the three case-file cards, first-design title cards and the draft narration as captions.
It is for judging order, framing and timing. The final shots are rendered with vork on the Mac mini.

Usage:  python3 make_storyboard_20261220.py REPO_DIR SCORE.wav OUT.mp4 [--sheet SHEET.jpg] [--only T0 T1] [--renders DIR] [--final]
        --renders DIR   use DIR/<cut id>.mp4 (vork renders from render_trailer_mac_20261220.sh) wherever one exists, stand-ins elsewhere
        --final         no storyboard labels, captions or timecode
Needs:  numpy, opencv, Pillow, pygltflib, ffmpeg, /tmp/zrender (see sw_char_20261220.py), fonts Cardo, Crimson Text, Anonymous Pro.
"""
import sys, os, math, subprocess
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))    # the character renderer sits next to this file
from sw_char_20261220 import Char, over

REPO, SCORE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS, DUR = 1920, 1080, 24, 120.0
PW, PH = 2304, 1296                                              # plates are drawn 1.2x larger so slow push-ins stay sharp
BAR = 240.0 / 85.0
bar = lambda b, s=0: b * BAR + s * BAR / 16                      # time of sixteenth-note step s in bar b of the score
CH = REPO + '/strange-world/characters'
rng = np.random.default_rng(7)


def font(name, size):
    return ImageFont.truetype(str(list(Path('/usr/share/fonts').rglob(name))[0]), size)


SERIF = lambda s: font('Cardo-Regular.ttf', s)
ITAL = lambda s: font('CrimsonText-Italic.ttf', s)
TYPE = lambda s: font('AnonymousPro-Regular.ttf', s)
TYPEB = lambda s: font('AnonymousPro-Bold.ttf', s)
INK, DIM = (232, 226, 212), (150, 150, 156)


def spaced(d, xy, text, fnt, fill, track=0, anchor='m'):
    """Draw letter-spaced text; xy is the centre (anchor m) or the left end (anchor l) of the baseline box."""
    widths = [d.textlength(c, font=fnt) for c in text]; total = sum(widths) + track * (len(text) - 1)
    x = xy[0] - total / 2 if anchor == 'm' else xy[0]
    for c, wd in zip(text, widths):
        d.text((x, xy[1]), c, font=fnt, fill=fill); x += wd + track
    return total


# ------------------------------------------------------------------ plates (stand-in sets), each PW x PH, uint8 RGB
def finish(img, grain=2.2, vig=0.55):
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    v = 1 - vig * (((xx - PW / 2) / (PW / 2)) ** 2 + ((yy - PH / 2) / (PH / 2)) ** 2) * 0.5
    img = img * v[..., None] + rng.normal(0, grain, img.shape).astype(np.float32)
    return np.clip(img, 0, 255).astype(np.uint8)


def night_plate(moon=(1700, 300), horizon=0.60, posts=True, cross=True):
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32); hz = horizon * PH
    top, bot = np.array([5, 8, 18], np.float32), np.array([24, 32, 56], np.float32)
    img = top + (bot - top) * (np.clip(yy / hz, 0, 1)[..., None] ** 1.6)
    d = np.hypot(xx - moon[0], yy - moon[1])
    img = img + np.array([70, 80, 105], np.float32) * np.exp(-(d / 300) ** 2)[..., None]
    img = img + np.array([190, 196, 208], np.float32) * np.clip(66 - d, 0, 1)[..., None]
    gt = np.clip((yy - hz) / (PH - hz), 0, 1); g = (yy > hz)[..., None]
    ground = np.array([20, 24, 36], np.float32) * (1 - gt[..., None]) + np.array([7, 8, 13], np.float32) * gt[..., None]
    img = np.where(g, ground, img)
    halfw = 34 + gt * 640
    road = np.clip((halfw - np.abs(xx - PW / 2)) / (6 + 44 * gt), 0, 1) * (yy > hz)
    img = img + np.array([13, 14, 18], np.float32) * (road * (0.45 + 0.55 * (1 - gt)))[..., None]
    if cross:
        img = img + np.array([11, 12, 16], np.float32) * (np.exp(-((gt - 0.06) / 0.022) ** 2) * (yy > hz))[..., None]
    img = img + np.array([62, 72, 98], np.float32) * (np.exp(-((yy - hz - 8) / 40) ** 2) * 0.9)[..., None]
    img = np.clip(img, 0, 255).astype(np.uint8)
    if posts:
        for side in (-1, 1):
            tops = []
            for k in range(7):
                q = 0.10 + 0.15 * k; y = int(hz + q * (PH - hz)); x = int(PW / 2 + side * (34 + q * 640 + 70 + 260 * q))
                hgt = int(34 + 300 * q); wd = max(3, int(5 + 30 * q))
                cv2.rectangle(img, (x - wd // 2, y - hgt), (x + wd // 2, y), (4, 5, 9), -1); tops.append((x, y - hgt, hgt, wd))
            for (x0, y0, h0, w0), (x1, y1, h1, w1) in zip(tops, tops[1:]):
                for f in (0.22, 0.58):
                    cv2.line(img, (x0, int(y0 + f * h0)), (x1, int(y1 + f * h1)), (4, 5, 9), max(2, (w0 + w1) // 5), cv2.LINE_AA)
    return finish(img.astype(np.float32))


def glow_plate(col, centre=(0.5, 0.45), radius=420, level=0.5, base=(4, 4, 6)):
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    d = np.hypot(xx - centre[0] * PW, yy - centre[1] * PH)
    img = np.array(base, np.float32) + np.array(col, np.float32) * (np.exp(-(d / radius) ** 2) * level)[..., None]
    return finish(img, vig=0.7)


def lantern_layers():
    """The lantern close-up in two parts so its light can flare and die: glow (float, per unit of light) and a dark cut-out."""
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32); cx, cy = PW * 0.5, PH * 0.46
    d = np.hypot(xx - cx, yy - cy)
    glow = np.array([255, 150, 60], np.float32) * (np.exp(-(d / 330) ** 2) * 0.42)[..., None] + np.array([255, 215, 150], np.float32) * (np.exp(-(d / 46) ** 2))[..., None]
    sil = np.zeros((PH, PW), np.uint8)
    cv2.rectangle(sil, (int(cx + 150), int(cy - 60)), (int(cx + 215), PH), 255, -1)                 # the fence post it hangs on
    cv2.rectangle(sil, (int(cx - 4), int(cy - 170)), (int(cx + 180), int(cy - 150)), 255, -1)       # the arm
    cv2.fillPoly(sil, [np.array([[cx - 78, cy - 92], [cx + 78, cy - 92], [cx, cy - 150]], np.int32)], 255)   # cap
    cv2.rectangle(sil, (int(cx - 70), int(cy + 96)), (int(cx + 70), int(cy + 118)), 255, -1)        # base
    for dx in (-62, -22, 22, 62):
        cv2.rectangle(sil, (int(cx + dx - 4), int(cy - 92)), (int(cx + dx + 4), int(cy + 96)), 255, -1)   # bars
    sil = cv2.GaussianBlur(sil, (0, 0), 1.2).astype(np.float32)[..., None] / 255
    noise = rng.normal(0, 2.0, (PH, PW, 3)).astype(np.float32)
    return glow, sil, noise


LG, LS, LN = lantern_layers()


def lantern(light=1.0):
    return np.clip((np.array([4, 4, 6], np.float32) + LG * light) * (1 - 0.93 * LS) + LN, 0, 255).astype(np.uint8)


def signpost_plate():
    img = night_plate(moon=(560, 330), posts=False, cross=False).copy()
    post = np.array([[PW * 0.535, PH * 1.0], [PW * 0.565, PH * 1.0], [PW * 0.515, PH * 0.16], [PW * 0.492, PH * 0.16]], np.int32)
    cv2.fillPoly(img, [post], (5, 6, 10), cv2.LINE_AA)
    b1 = np.array([[PW * 0.47, PH * 0.235], [PW * 0.74, PH * 0.205], [PW * 0.765, PH * 0.245], [PW * 0.74, PH * 0.29], [PW * 0.47, PH * 0.315]], np.int32)
    b2 = np.array([[PW * 0.56, PH * 0.385], [PW * 0.31, PH * 0.40], [PW * 0.285, PH * 0.44], [PW * 0.31, PH * 0.475], [PW * 0.56, PH * 0.465]], np.int32)
    for b in (b1, b2):
        cv2.fillPoly(img, [b], (7, 8, 13), cv2.LINE_AA)
    return img


def guitar_plate():
    img = glow_plate((120, 95, 60), centre=(0.5, 0.55), radius=520, level=0.30).copy()
    cx, cy = PW // 2, int(PH * 0.60)
    cv2.rectangle(img, (cx - 26, cy - 560), (cx + 26, cy - 150), (20, 15, 11), -1); cv2.rectangle(img, (cx - 40, cy - 640), (cx + 40, cy - 560), (24, 18, 13), -1)
    cv2.circle(img, (cx, cy - 70), 150, (58, 40, 24), -1, cv2.LINE_AA); cv2.circle(img, (cx, cy + 130), 200, (64, 44, 26), -1, cv2.LINE_AA)
    cv2.circle(img, (cx, cy - 10), 52, (8, 6, 5), -1, cv2.LINE_AA); cv2.rectangle(img, (cx - 60, cy + 150), (cx + 60, cy + 172), (16, 12, 9), -1)
    for dx in (-15, -9, -3, 3, 9, 15):
        cv2.line(img, (cx + dx, cy - 620), (cx + dx, cy + 160), (120, 112, 96), 1, cv2.LINE_AA)
    return img


def crossroads_plates():
    """The real low-res preview of the Crossroads set, enlarged; and a copy with the standing figure painted out."""
    small = np.array(Image.open(REPO + '/strange-world/pilot-crossroads-20261211/previews/crossroads-look-v2-t20-20261211.png').convert('RGB'))
    mask = np.zeros(small.shape[:2], np.uint8)
    cv2.fillPoly(mask, [np.array([[231, 103], [259, 103], [259, 172], [251, 180], [204, 238], [176, 238], [231, 172]], np.int32)], 255)
    empty = cv2.inpaint(small, mask, 6, cv2.INPAINT_TELEA)
    def up(x):
        big = cv2.GaussianBlur(cv2.resize(x, (PW, PH), interpolation=cv2.INTER_CUBIC), (0, 0), 2.0).astype(np.float32)
        return np.clip(big * 1.15 + rng.normal(0, 2.0, big.shape), 0, 255).astype(np.uint8)
    return up(small), up(empty)


def text_plate(draw, base=(3, 3, 5), halo=None):
    img = Image.fromarray(glow_plate(halo[0], centre=halo[1], radius=halo[2], level=halo[3], base=base) if halo else np.full((PH, PW, 3), base, np.uint8))
    draw(ImageDraw.Draw(img))
    return np.array(img)


def presents(d):
    spaced(d, (PW / 2, PH / 2 - 70), 'CHOOSE YOUR DESTINY', TYPEB(84), INK, track=18)
    spaced(d, (PW / 2, PH / 2 + 50), 'PRESENTS', TYPE(44), DIM, track=30)


def title(d):
    size = 236
    while sum(d.textlength(c, font=SERIF(size)) for c in 'A STRANGE WORLD') + 14 * size / 10 > 0.80 * PW:   # fit the width
        size -= 4
    spaced(d, (PW / 2, PH / 2 - size * 0.72), 'A STRANGE WORLD', SERIF(size), INK, track=size / 10)
    d.line([(PW / 2 - 330, PH / 2 + size * 0.62), (PW / 2 + 330, PH / 2 + size * 0.62)], fill=(120, 116, 108), width=2)


def brand(d):
    spaced(d, (PW / 2, PH / 2 - 190), 'CHOOSE YOUR DESTINY', TYPEB(88), INK, track=16)
    w_ = d.textlength('Coming soon', font=ITAL(76)); d.text((PW / 2 - w_ / 2, PH / 2 - 50), 'Coming soon', font=ITAL(76), fill=(214, 204, 180))
    spaced(d, (PW / 2, PH / 2 + 90), 'chooseyourdestiny.us', TYPE(38), DIM, track=6)
    for k, line in enumerate(('Inspired by testimony collected by Harry M. Hyatt,', 'Hoodoo-Conjuration-Witchcraft-Rootwork, Vol. 1. Retold in our own words.')):
        spaced(d, (PW / 2, PH - 190 + 38 * k), line, TYPE(26), (104, 104, 110), track=2)


print('drawing plates ...', flush=True)
N1 = night_plate(moon=(1700, 300)); N2 = night_plate(moon=(1150, 250), posts=False); N3 = night_plate(moon=(1152, 330), posts=True, cross=False)
XR, XR_EMPTY = crossroads_plates(); SIGN = signpost_plate(); GUITAR = guitar_plate()
WARM = glow_plate((150, 96, 44), centre=(0.5, 0.42), radius=560, level=0.42, base=(6, 5, 5))
GREEN = glow_plate((30, 120, 60), centre=(0.5, 0.36), radius=520, level=0.30, base=(2, 4, 3))
DESK = glow_plate((60, 46, 34), centre=(0.5, 0.5), radius=900, level=0.30, base=(8, 7, 7))
BLACK = np.zeros((PH, PW, 3), np.uint8)
P_PRESENTS = text_plate(presents); P_TITLE = text_plate(title, halo=((60, 66, 90), (0.5, 0.42), 620, 0.34)); P_BRAND = text_plate(brand)


def view(plate, zoom=1.0, cx=0.5, cy=0.5):
    """Frame from a plate. zoom 1 shows all of it; larger zooms in toward (cx, cy), given as fractions of the plate."""
    s = (PW / W) / zoom
    x0 = min(max(cx * PW - s * W / 2, 0), PW - s * W); y0 = min(max(cy * PH - s * H / 2, 0), PH - s * H)
    return cv2.warpAffine(plate, np.array([[s, 0, x0], [0, s, y0]], np.float32), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)


lerp = lambda a, b, u: a + (b - a) * u
ease = lambda u: u * u * (3 - 2 * u)


def dim(fr, k):
    return fr if k >= 0.999 else cv2.convertScaleAbs(fr, alpha=max(0.0, k))


def flash(fr, a):
    return fr if a <= 0.004 else cv2.addWeighted(fr, 1 - a, np.full_like(fr, 235), a, 0)


def mist(fr, y, a=0.5, sigma=46):
    y0, y1 = max(0, int(y - 3 * sigma)), min(H, int(y + 3 * sigma))
    prof = (np.exp(-((np.arange(y0, y1) - y) / sigma) ** 2) * a).astype(np.float32)[:, None, None]
    fr[y0:y1] = np.clip(fr[y0:y1] * (1 - prof * 0.6) + np.array([62, 72, 98], np.float32) * prof, 0, 255).astype(np.uint8)
    return fr


# ------------------------------------------------------------------ the cast
print('loading the four characters ...', flush=True)
def load(tag, clip):
    return Char('%s/%s/%s-%s-20261212.glb' % (CH, tag, tag, clip))


SEEK, SEEK_RUN = load('SW-P02', 'walk'), load('SW-P02', 'run')
MAN, ELDER, HOST = load('SW-P01', 'walk'), load('SW-P03', 'walk'), load('SW-H01', 'walk')
RIM = {'seek': (150, 150, 190), 'man': (95, 105, 190), 'elder': (190, 150, 100), 'host': (60, 190, 100)}
_still = {}


def still(key, ch, yaw=0.0, pitch=0.0, ppm=500.0, origin=(960, 1000), rim=(120, 150, 210), moon=(0.42, 0.50, 0.70)):
    """A standing figure, drawn once and kept."""
    k = (key, yaw, pitch, round(ppm, 1), origin)
    if k not in _still:
        _still[k] = ch.draw(ch.verts(None), yaw=yaw, pitch=pitch, px_per_m=ppm, origin=origin, rim_col=rim, moon=moon)
    return _still[k]


def push(layer, k, pivot):
    """Enlarge a drawn figure by k about a pivot point (for slow push-ins on someone standing still)."""
    if abs(k - 1) < 1e-4:
        return layer
    M = np.array([[k, 0, pivot[0] * (1 - k)], [0, k, pivot[1] * (1 - k)]], np.float32)
    return cv2.warpAffine(layer[0], M, (W, H), flags=cv2.INTER_LINEAR), cv2.warpAffine(layer[1], M, (W, H), flags=cv2.INTER_LINEAR)


WARM_MOON = (0.78, 0.62, 0.46)


def head(ch, key, ppm, yaw=0.0, pitch=0.0, top=150, rim=(120, 150, 210), moon=(0.42, 0.50, 0.70), x=960):
    return still(key, ch, yaw=yaw, pitch=pitch, ppm=ppm, origin=(x, int(top + ch.height * ppm * math.cos(math.radians(pitch)))), rim=rim, moon=moon)


# ------------------------------------------------------------------ the three case-file cards
CARDS = {}
for tag in ('SW-P02', 'SW-P03', 'SW-P01'):
    im = np.array(Image.open('%s/cards/%s-card-20261211.png' % (CH, tag)).convert('RGB').resize((552, 690), Image.LANCZOS))
    CARDS[tag] = cv2.copyMakeBorder(im, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(70, 66, 60))


def card(fr, tag, x, angle, k=1.0, opacity=1.0):
    c = CARDS[tag]; ch_, cw = c.shape[:2]
    M = cv2.getRotationMatrix2D((cw / 2, ch_ / 2), angle, k); M[0, 2] += x - cw / 2; M[1, 2] += H / 2 - ch_ / 2
    lay = cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0))
    al = cv2.warpAffine(np.full((ch_, cw), 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255 * opacity
    sh = cv2.GaussianBlur(al, (0, 0), 18)[..., None] * 0.6
    fr[:] = np.clip(fr * (1 - np.roll(sh, 14, axis=0)) * (1 - al) + lay * al, 0, 255).astype(np.uint8)
    return fr


# ------------------------------------------------------------------ the cuts: (start, end, shot number, shot name, note, draw(t, u))
CUTS = []


def cut(t0, t1, shot, name, note, fn):
    CUTS.append((t0, t1, shot, name, note, fn))


STAND_IN = 'stand-in picture'

# 1 · cold open
cut(0.0, bar(0, 8), 1, 'Cold open', 'title card, first design', lambda t, u: flash(view(P_PRESENTS, lerp(1.0, 1.04, u)), max(0, 0.9 - t * 7)))
cut(bar(0, 8), bar(0, 12), 1, 'Cold open', STAND_IN, lambda t, u: view(lantern(1.0), 1.5, 0.5, 0.46))
cut(bar(0, 12), bar(0, 14), 1, 'Cold open', STAND_IN, lambda t, u: view(SIGN, 1.25, 0.5, 0.32))
cut(bar(0, 14), bar(1), 1, 'Cold open', STAND_IN, lambda t, u: over(view(N2, 1.3, 0.5, 0.3), head(MAN, 'man', 2100, pitch=-6, top=230, rim=RIM['man'])))
# 2 · the place
cut(bar(1), bar(3), 2, 'The place', 'low-res preview of the real set', lambda t, u: dim(view(XR, lerp(1.0, 1.12, u), 0.5, 0.5), 0.72 if 0 <= t - bar(2, 4) < 0.13 else 1.0))
# 3 · details
cut(bar(3), bar(4, 4), 3, 'Details', STAND_IN, lambda t, u: view(lantern(1.0 + 0.05 * math.sin(t * 9)), lerp(1.0, 1.14, u), 0.5, 0.46))
cut(bar(4, 4), bar(4, 12), 3, 'Details', STAND_IN, lambda t, u: view(SIGN, lerp(1.04, 1.10, u), 0.5, 0.36))
cut(bar(4, 12), bar(4, 14), 3, 'Details', 'low-res preview of the real set', lambda t, u: view(XR, 3.0, 0.73, 0.32))
cut(bar(4, 14), bar(5), 3, 'Details', 'low-res preview of the real set', lambda t, u: view(XR, 2.6, 0.14, 0.70))
# 4 · the Seeker
def seeker_away(t, u):
    fr = view(N1, lerp(1.0, 1.05, u)); ppm = lerp(330, 245, u)
    return mist(over(fr, SEEK.draw(SEEK.verts(t), yaw=180, px_per_m=ppm, origin=(960, int(lerp(1012, 900, u))), rim_col=RIM['seek'])), 690, 0.35)
cut(bar(5), bar(6, 4), 4, 'The Seeker', STAND_IN, seeker_away)
cut(bar(6, 4), bar(7), 4, 'The Seeker', STAND_IN, lambda t, u: over(view(N1, 1.5, 0.5, 0.5), SEEK.draw(SEEK.verts(t), yaw=14, px_per_m=880, origin=(960, 1860), rim_col=RIM['seek'])))
# 5 · the Informant
E_FULL = lambda: still('elder', ELDER, yaw=-22, ppm=600, origin=(960, 1020), rim=RIM['elder'], moon=WARM_MOON)
cut(bar(7), bar(8, 4), 5, 'The Informant', STAND_IN + ' (her porch is not built)', lambda t, u: over(view(WARM, lerp(1.0, 1.06, u)), push(E_FULL(), lerp(1.0, 1.07, u), (960, 560))))
E_CLOSE = lambda: head(ELDER, 'elder', 1750, yaw=-16, top=130, rim=RIM['elder'], moon=WARM_MOON)
cut(bar(8, 4), bar(9), 5, 'The Informant', STAND_IN + ' (her porch is not built)', lambda t, u: over(view(WARM, 1.3), push(E_CLOSE(), lerp(1.0, 1.08, u), (960, 330))))
# 6 · case files
def cases(t, u):
    fr = view(DESK, 1.0)
    for tag, x, ang, tin, tout in (('SW-P02', 350, -3.0, bar(9), bar(11, 15)), ('SW-P03', 960, 1.2, bar(10), bar(11, 14)), ('SW-P01', 1570, 3.2, bar(11), bar(11, 12))):
        if tin <= t < tout:
            a = min(1.0, (t - tin) * FPS / 5); card(fr, tag, x, ang, k=lerp(1.28, 1.0, ease(a)), opacity=lerp(0.3, 1.0, a))
    return flash(fr, max(0, 0.5 - max(0, t - bar(11, 8)) * 5) if t >= bar(11, 8) else 0)
cut(bar(9), bar(12), 6, 'Case files', 'the real cards', cases)
# 7 · the figure appears
def appears(t, u):
    z = lerp(1.0, 1.38, ease(u)); a = ease(min(1, max(0, (t - 36.7) / 4.3)))
    fr = cv2.addWeighted(view(XR_EMPTY, z, 0.51, 0.50), 1 - a, view(XR, z, 0.51, 0.50), a, 0)
    return dim(fr, 0.74 if (0 <= t - bar(14) < 0.16 or 0 <= t - bar(15) < 0.16) else 1.0)
cut(bar(12), bar(15, 8), 7, 'The figure appears', 'low-res preview of the real set', appears)
# 8 · four toms
cut(bar(15, 8), bar(15, 12), 8, 'Four toms', STAND_IN, lambda t, u: mist(over(view(N2, 1.1), still('man', MAN, ppm=380, origin=(960, 1000), rim=RIM['man'])), 760, 0.4))
cut(bar(15, 12), bar(15, 14), 8, 'Four toms', STAND_IN, lambda t, u: over(view(N2, 1.5, 0.5, 0.35), still('man', MAN, ppm=820, origin=(960, 1790), rim=RIM['man'])))
cut(bar(15, 14), bar(15, 15), 8, 'Four toms', STAND_IN, lambda t, u: over(view(N2, 2.2, 0.5, 0.25), head(MAN, 'man', 2300, pitch=-4, top=210, rim=RIM['man'])))
cut(bar(15, 15), bar(16), 8, 'Four toms', '', lambda t, u: view(BLACK))
# 9 · the Narrator
def host_walks(t, u):
    fr = view(GREEN, lerp(1.0, 1.08, u)); ppm = lerp(300, 620, u)
    lay = HOST.draw(HOST.verts(t), yaw=0, px_per_m=ppm, origin=(960, int(lerp(1000, 1335, u))), rim_col=RIM['host'], moon=(0.40, 0.56, 0.46))
    return over(fr, lay, opacity=min(1.0, (t - bar(16)) / 0.7))
cut(bar(16), bar(18), 9, 'The Narrator', STAND_IN, host_walks)
# 10 · face to face
def two_shot(ppm, xs, y, z0, z1, fog):
    def fn(t, u):
        fr = view(N1, lerp(z0, z1, u), 0.5, 0.62)
        over(fr, still('seek', SEEK, yaw=90, ppm=ppm, origin=(xs[0], y), rim=RIM['seek']))
        over(fr, still('man', MAN, yaw=-90, ppm=ppm, origin=(xs[1], y), rim=RIM['man']))
        return mist(fr, y - 30, fog, 60)
    return fn
cut(bar(18), bar(20), 10, 'Face to face', STAND_IN, two_shot(300, (640, 1280), 965, 1.0, 1.06, 0.55))
# 11 · the Man
def man_walks(t, u):
    fr = view(N3, lerp(1.0, 1.1, u), 0.5, 0.45); ppm = lerp(380, 560, u)
    return over(fr, MAN.draw(MAN.verts((t - bar(20)) * 0.55), yaw=0, pitch=-16, px_per_m=ppm, origin=(960, int(lerp(1040, 1160, u))), rim_col=RIM['man']))
cut(bar(20), bar(22), 11, 'The Man', STAND_IN, man_walks)
# 12 · running
def run_side(t, u):
    fr = view(N1, 1.25, lerp(0.40, 0.60, u), 0.62)
    return over(fr, SEEK_RUN.draw(SEEK_RUN.verts(t), yaw=90, px_per_m=330, origin=(int(lerp(430, 1490, u)), 985), rim_col=RIM['seek']))
cut(bar(22), bar(22, 12), 12, 'Running', STAND_IN, run_side)
cut(bar(22, 12), bar(23), 12, 'Running', STAND_IN + ' (her porch is not built)', lambda t, u: over(view(WARM, 1.3), E_CLOSE()))
cut(bar(23), bar(23, 4), 12, 'Running', STAND_IN, lambda t, u: over(view(N1, 1.4, 0.5, 0.5), SEEK_RUN.draw(SEEK_RUN.verts(t), yaw=0, px_per_m=640, origin=(960, 1330), rim_col=RIM['seek'])))
cut(bar(23, 4), bar(23, 10), 12, 'Running', STAND_IN + ' (her porch is not built)', lambda t, u: over(view(WARM, 1.6), head(ELDER, 'elder', 2300, yaw=-10, top=150, rim=RIM['elder'], moon=WARM_MOON)))
cut(bar(23, 10), bar(23, 12), 12, 'Running', STAND_IN, lambda t, u: over(view(N1, 2.0, 0.5, 0.8), SEEK_RUN.draw(SEEK_RUN.verts(t), yaw=62, px_per_m=1500, origin=(960, 985), rim_col=RIM['seek'])))
cut(bar(23, 12), bar(23, 14), 12, 'Running', STAND_IN, lambda t, u: over(view(N1, 1.05), SEEK_RUN.draw(SEEK_RUN.verts(t), yaw=180, px_per_m=lerp(300, 270, u), origin=(960, int(lerp(965, 935, u))), rim_col=RIM['seek'])))
cut(bar(23, 14), bar(24), 12, 'Running', STAND_IN, lambda t, u: view(N1, 1.35, 0.5, 0.6))
# 13 · montage, one shot per thud
cut(bar(24), bar(25), 13, 'Montage', STAND_IN + ' (the guitar is not modelled)', lambda t, u: view(GUITAR, lerp(1.0, 1.12, u), 0.5, 0.52))
cut(bar(25), bar(26), 13, 'Montage', STAND_IN, lambda t, u: view(lantern(lerp(0.7, 1.7, ease(u)) + 0.06 * math.sin(t * 11)), lerp(1.3, 1.2, u), 0.5, 0.46))
S_FACE = lambda: head(SEEK, 'seek', 2500, yaw=8, top=120, rim=RIM['seek'])
cut(bar(26), bar(27), 13, 'Montage', STAND_IN, lambda t, u: over(view(N1, 2.0, 0.5, 0.3), push(S_FACE(), lerp(1.0, 1.08, u), (960, 340))))
cut(bar(27), bar(28), 13, 'Montage', STAND_IN, lambda t, u: over(view(N2, 2.2, 0.5, 0.25), head(MAN, 'man', 2300, pitch=round(lerp(4, -14, ease(u)) / 2) * 2, top=210, rim=RIM['man'])))
# 14 · the bargain
def bargain(t, u):
    k = lerp(1.0, 1.16, u); fr = view(N1, lerp(1.15, 1.32, u), 0.5, 0.64)
    for lay in (still('seek', SEEK, yaw=90, ppm=430, origin=(585, 1050), rim=RIM['seek']), still('man', MAN, yaw=-90, ppm=430, origin=(1335, 1050), rim=RIM['man'])):
        over(fr, push(lay, k, (960, 700)))
    return mist(fr, 1040, 0.6, 70)
cut(bar(28), bar(31, 8), 14, 'The bargain', STAND_IN, bargain)
# 15 · four faces
cut(bar(31, 8), bar(31, 12), 15, 'Four faces', STAND_IN, lambda t, u: over(view(N1, 2.0, 0.5, 0.3), S_FACE()))
cut(bar(31, 12), bar(31, 14), 15, 'Four faces', STAND_IN, lambda t, u: over(view(WARM, 1.6), head(ELDER, 'elder', 2300, yaw=-10, top=150, rim=RIM['elder'], moon=WARM_MOON)))
cut(bar(31, 14), bar(31, 15), 15, 'Four faces', STAND_IN, lambda t, u: over(view(N2, 2.2, 0.5, 0.25), head(MAN, 'man', 2300, pitch=-4, top=210, rim=RIM['man'])))
cut(bar(31, 15), bar(32), 15, 'Four faces', STAND_IN, lambda t, u: over(view(GREEN, 1.6), head(HOST, 'host', 2300, top=170, rim=RIM['host'], moon=(0.40, 0.56, 0.46))))
# 16 · title, 17 · brand and date, 18 · out
cut(bar(32), bar(36), 16, 'Title', 'title card, first design', lambda t, u: flash(view(P_TITLE, lerp(1.0, 1.06, u)), max(0, 0.95 - (t - bar(32)) * 4)))
cut(bar(36), 112.0, 17, 'Brand and date', 'title card, first design', lambda t, u: dim(view(P_BRAND, lerp(1.0, 1.03, u)), min(1.0, (t - bar(36)) / 0.6) * min(1.0, (112.0 - t) / 0.5)))
cut(112.0, DUR, 18, 'Out', STAND_IN, lambda t, u: dim(view(lantern(max(0.0, 1.0 - (t - 112.6) / 4.4) ** 1.6 if t > 112.6 else 1.0), 1.2, 0.5, 0.46), min(1.0, (t - 112.0) / 0.6) * (1.0 if t < 117.0 else max(0.0, 1 - (t - 117.0) / 1.2))))

CAPTIONS = [(3.6, 9.6, 'There are places where two roads meet,\nand people have always said the same thing about them.'),
            (15.0, 19.4, 'In the 1930s, people across the South told what they had seen there.'), (20.3, 24.0, 'Someone wrote it down.'),
            (35.6, 41.6, 'What would you ask for, if someone was waiting?'), (80.4, 87.2, 'These are the stories they told. Decide for yourself.')]


def overlay_strip(lines_fn, h=220):
    im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); lines_fn(ImageDraw.Draw(im)); a = np.array(im).astype(np.float32)
    return a[..., :3], a[..., 3:] / 255


_lab = {}


def label(fr, shot, name, note):
    key = (shot, name, note)
    if key not in _lab:
        def dr(d):
            d.text((44, 20), 'STORYBOARD v1  ·  SHOT %02d  ·  %s' % (shot, name.upper()), font=TYPEB(24), fill=(210, 210, 214, 215))
            if note:
                wd = d.textlength(note, font=TYPE(22)); d.text((W - 44 - wd, 22), note, font=TYPE(22), fill=(170, 170, 176, 190))
        _lab[key] = overlay_strip(dr, 60)
    rgb, al = _lab[key]
    fr[H - 64:H - 4] = np.clip(fr[H - 64:H - 4] * (1 - al) + rgb * al, 0, 255).astype(np.uint8)
    return fr


_cap = {}


def caption(fr, t):
    for t0, t1, text in CAPTIONS:
        if t0 <= t < t1:
            if text not in _cap:
                def dr(d):
                    d.text((W / 2, 8), 'DRAFT NARRATION', font=TYPE(20), fill=(160, 160, 166, 200), anchor='ma')
                    for k, line in enumerate(text.split('\n')):
                        for off, fill in (((2, 2), (0, 0, 0, 200)), ((0, 0), (238, 232, 216, 255))):
                            d.text((W / 2 + off[0], 40 + 58 * k + off[1]), line, font=ITAL(50), fill=fill, anchor='ma')
                _cap[text] = overlay_strip(dr, 170)
            rgb, al = _cap[text]; a = al * min(1.0, (t - t0) / 0.35, (t1 - t) / 0.35)
            y0 = 70                                              # captions sit at the top so they never cover the figures
            fr[y0:y0 + 170] = np.clip(fr[y0:y0 + 170] * (1 - a) + rgb * a, 0, 255).astype(np.uint8)
    return fr


# ------------------------------------------------------------------ real renders, where they exist
RENDERS = sys.argv[sys.argv.index('--renders') + 1] if '--renders' in sys.argv else None
FINAL = '--final' in sys.argv
#        cut ids in the order of CUTS; None = made here (cards, titles, black, the guitar drawing); a pair = cross-fade of two renders
CIDS = [None, '01b', '01c', '01d', '02', '03a', '03b', '03c', '03d', '04a', '04b', '05a', '05b', None, ('07a', '07b'), '08a', '08b', '08c', None, '09', '10', '11',
        '12a', '12b', '12c', '12d', '12e', '12f', '12g', None, '13b', '13c', '13d', '14', '15a', '15b', '15c', '15d', None, None, '18']
assert len(CIDS) == len(CUTS)


class Clip:
    """A rendered cut, read one frame at a time (frames are asked for in order)."""
    def __init__(self, path):
        self.cap = cv2.VideoCapture(path); self.i = -1; self.fr = None; self.n = max(1, int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT)))

    def get(self, k):
        k = max(0, min(k, self.n - 1))
        if k < self.i:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k); self.i = k - 1
        while self.i < k:
            ok, fr = self.cap.read()
            if not ok:
                break
            self.i += 1; self.fr = fr
        if self.fr is None:
            return None
        out = cv2.cvtColor(self.fr, cv2.COLOR_BGR2RGB)
        return out if out.shape[:2] == (H, W) else cv2.resize(out, (W, H), interpolation=cv2.INTER_LANCZOS4)


_clips = {}


def rendered(cid, k):
    if cid not in _clips:
        path = os.path.join(RENDERS, cid + '.mp4')
        _clips[cid] = Clip(path) if os.path.exists(path) else None
    return _clips[cid].get(k) if _clips[cid] else None


def frame_at(t):
    for (t0, t1, shot, name, note, fn), cid in zip(CUTS, CIDS):
        if t0 <= t < t1:
            fr = None
            if RENDERS and cid:
                k = int(round((t - t0) * FPS))
                if isinstance(cid, tuple):                          # the figure appears: without him, then with him
                    a, b = rendered(cid[0], k), rendered(cid[1], k)
                    if a is not None and b is not None:
                        w_ = ease(min(1, max(0, (t - 36.7) / 4.3))); fr = cv2.addWeighted(a, 1 - w_, b, w_, 0)
                else:
                    fr = rendered(cid, k)
                if fr is not None:
                    note = 'rendered shot'
            if fr is None:
                fr = fn(t, (t - t0) / (t1 - t0))
            fr = np.ascontiguousarray(fr)
            if not FINAL:
                caption(fr, t); label(fr, shot, name, note)
                cv2.putText(fr, '%d:%04.1f' % (int(t // 60), t % 60), (W - 150, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (170, 170, 176), 1, cv2.LINE_AA)
            return fr
    return np.zeros((H, W, 3), np.uint8)


if '--sheet' in sys.argv:                                        # one frame from the middle of every cut, as a contact sheet
    dst = sys.argv[sys.argv.index('--sheet') + 1]; cols = 6; tw, th = 480, 270
    rows = math.ceil(len(CUTS) / cols); sheet = np.zeros((rows * th, cols * tw, 3), np.uint8)
    for k, c in enumerate(CUTS):
        fr = cv2.resize(frame_at((c[0] + c[1]) / 2), (tw, th), interpolation=cv2.INTER_AREA)
        sheet[(k // cols) * th:(k // cols + 1) * th, (k % cols) * tw:(k % cols + 1) * tw] = fr
    Image.fromarray(sheet).save(dst, quality=88); print('sheet', dst, len(CUTS), 'cuts'); sys.exit(0)

T0, T1 = (float(sys.argv[sys.argv.index('--only') + 1]), float(sys.argv[sys.argv.index('--only') + 2])) if '--only' in sys.argv else (0.0, DUR)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                        '-ss', '%.3f' % T0, '-t', '%.3f' % (T1 - T0), '-i', SCORE, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
n0, n1 = int(round(T0 * FPS)), int(round(T1 * FPS))
for n in range(n0, n1):
    enc.stdin.write(frame_at(n / FPS).tobytes())
    if (n - n0) % 240 == 0:
        print('  %5.1f s' % (n / FPS), flush=True)
enc.stdin.close(); enc.wait()
print('wrote', OUT)
