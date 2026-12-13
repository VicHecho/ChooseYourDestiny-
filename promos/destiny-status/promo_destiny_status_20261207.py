"""Destiny Status (beta) + social features promo. 1080x1920 and 1920x1080, 30 fps.
Usage: python3 promo_destiny_status_20261207.py <cards_dir> <out_dir> [v|h]
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CARDS, OUT = sys.argv[1], sys.argv[2]
MODE = sys.argv[3] if len(sys.argv) > 3 else 'v'
W, H = (1080, 1920) if MODE == 'v' else (1920, 1080)
FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
PIX = '/home/claude/fonts/PressStart2P-Regular.ttf'
BG1, BG2, MINT, ICE, HOT, INK = (3, 8, 28), (11, 26, 60), (125, 255, 196), (159, 212, 255), (255, 92, 122), (232, 243, 255)
F = lambda p, s: ImageFont.truetype(p, s)
ease = lambda t: 1 - (1 - max(0, min(1, t))) ** 3

def card(name, w):
    im = Image.open(os.path.join(CARDS, name + '.png')).convert('RGBA'); return im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)

def base(t):
    im = Image.new('RGB', (W, H), BG1); d = ImageDraw.Draw(im)
    for y in range(0, H, 6):
        k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(BG1[i] + (BG2[i] - BG1[i]) * k) for i in range(3)), width=6)
    off = int(t * 40) % 60
    for x in range(-60 + off, W, 60): d.line([(x, 0), (x, H)], fill=(20, 40, 80), width=1)
    for y in range(-60 + off, H, 60): d.line([(0, y), (W, y)], fill=(20, 40, 80), width=1)
    return im

def ctext(d, y, s, font, fill, a=1.0):
    col = tuple(int(BG1[i] + (fill[i] - BG1[i]) * a) for i in range(3))
    d.text((W / 2, y), s, font=font, fill=col, anchor='ma')

def glow_paste(im, c, x, y, a=1.0, glow=MINT):
    if a < 1: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    g = Image.new('RGBA', (c.width + 80, c.height + 80), (0, 0, 0, 0)); sh = Image.new('RGBA', c.size, glow + (int(140 * a),)); sh.putalpha(c.getchannel('A').point(lambda v: int(v * .55 * a)))
    g.alpha_composite(sh, (40, 40)); g = g.filter(ImageFilter.GaussianBlur(22))
    im.paste(g, (int(x) - 40, int(y) - 40), g); im.paste(c, (int(x), int(y)), c)

V = MODE == 'v'
S_TITLE = F(BOLD, 96 if V else 88); S_MID = F(BOLD, 58 if V else 50); S_SM = F(REG, 40 if V else 34); S_PIX = F(PIX, 30 if V else 26)

def sc_hook(t, dur):
    im = base(t); d = ImageDraw.Draw(im)
    a = ease(t / .5)
    ctext(d, H * .16, 'CHOOSE YOUR DESTINY', S_PIX, ICE, a)
    ctext(d, H * .22, 'BUILD YOUR', S_MID, INK, ease((t - .2) / .4))
    ctext(d, H * .22 + (80 if V else 70), 'DESTINY STATUS', S_TITLE, MINT, ease((t - .4) / .4))
    c = card('cyd-wired', int(W * (.92 if V else .55))); s = .92 + .08 * ease((t - .6) / .8)
    c2 = c.resize((int(c.width * s), int(c.height * s)))
    glow_paste(im, c2, (W - c2.width) / 2, H * (.42 if V else .36) + (1 - ease((t - .6) / .8)) * 80, ease((t - .6) / .6))
    if V: ctext(d, H * .82, 'your avatar · your stats · your arcana', S_SM, ICE, ease((t - 1.4) / .5))
    return im

def sc_styles(t, dur):
    im = base(t); d = ImageDraw.Draw(im)
    ctext(d, H * .08, 'PICK YOUR LOOK', S_MID, INK)
    names = ['cyd-wired', 'cyd-hack', 'friend-zodiac', 'aura-wired']; labels = ['WIRED', 'HACK', 'ZODIAC', 'AURA AVATAR']
    seg = dur / len(names); i = min(len(names) - 1, int(t / seg)); lt = t - i * seg
    c = card(names[i], int(W * (.92 if V else .5))); x = (W - c.width) / 2 + (1 - ease(lt / .35)) * W * .4
    glow_paste(im, c, x, H * (.22 if V else .2), 1, [MINT, (57, 255, 136), (255, 201, 77), ICE][i])
    ctext(d, H * (.22 if V else .2) + c.height + 50, labels[i], S_PIX, HOT)
    ctext(d, H * .86 if V else H * .95, 'upload a photo or pick a character', S_SM, ICE)
    return im

def sc_codes(t, dur):
    im = base(t); d = ImageDraw.Draw(im)
    ctext(d, H * .08, 'YOUR CODES', S_MID, INK)
    chips = [('LIFE PATH 5', 'numerology'), ('ANGEL 555', 'angel numbers'), ('METAL HORSE', 'Chinese astrology'), ('XIV TEMPERANCE', 'tarot arcana'),
             ('DECAN II · MOON', 'decans'), ('♃ JUPITER · TIN', 'ruler & metal'), ('NAME 6 · SOUL 3', 'name numbers')]
    cols = 1 if V else 2; cw = W * (.84 if V else .42); ch = 170 if V else 150
    for k, (big, small) in enumerate(chips):
        a = ease((t - .25 * k) / .4)
        if a <= 0: continue
        cx = (W - cw) / 2 if V else W * .06 + (k % 2) * (W * .46); cy = H * .17 + (k if V else k // 2) * (ch + 22)
        d.rounded_rectangle([cx + (1 - a) * 60, cy, cx + cw + (1 - a) * 60, cy + ch], 24, outline=MINT, width=4, fill=(8, 18, 44))
        d.text((cx + 40 + (1 - a) * 60, cy + 30), big, font=S_MID, fill=MINT); d.text((cx + 42 + (1 - a) * 60, cy + ch - 56), small, font=S_SM, fill=ICE)
    return im

def sc_compat(t, dur):
    im = base(t); d = ImageDraw.Draw(im)
    ctext(d, H * .07, 'CHECK YOUR COMPATIBILITY', S_MID if not V else F(BOLD, 52), INK)
    w = int(W * (.8 if V else .4))
    a = card('cyd-wired', w); b = card('friend-zodiac', w)
    if V:
        glow_paste(im, a, (W - w) / 2 - (1 - ease(t / .5)) * W, H * .13); glow_paste(im, b, (W - w) / 2 + (1 - ease((t - .2) / .5)) * W, H * .13 + a.height + 40, 1, (255, 201, 77))
        my = H * .13 + a.height * 2 + 100
    else:
        glow_paste(im, a, W * .07 - (1 - ease(t / .5)) * W, H * .18); glow_paste(im, b, W * .53 + (1 - ease((t - .2) / .5)) * W, H * .18, 1, (255, 201, 77)); my = H * .18 + a.height + 60
    pct = int(67 * ease((t - 1) / 1.6))
    if t > 1:
        mx, mw = W * .1, W * .8
        d.rounded_rectangle([mx, my, mx + mw, my + 44], 22, fill=(20, 40, 80)); d.rounded_rectangle([mx, my, mx + max(44, mw * pct / 100), my + 44], 22, fill=MINT)
        ctext(d, my + 70, f'{pct}% MATCH', S_TITLE if V else S_MID, MINT)
        ctext(d, my + (190 if V else 140), 'Horse + Dog: natural allies', S_SM, ICE, ease((t - 2.4) / .4))
    return im

def sc_social(t, dur):
    im = base(t); d = ImageDraw.Draw(im)
    ctext(d, H * .07, 'MORE ON THE SITE', S_MID, INK)
    items = [('THE SKY · DAILY', 'astrology carousels every day'), ('MYDESTINYSPACE', 'profiles · The Wall · leaderboards (soon)'),
             ('SHARE YOUR CODE', 'compare with friends'), ('DAILY SHOWS', 'The Zodiac · Earthy Provisions · Hack The Matrix')]
    sky = os.path.join(ROOT, 'the-sky', '2026-12-08', 'the-sky-20261208-01.png')
    if os.path.exists(sky):
        s = Image.open(sky).convert('RGBA'); sw = int(W * (.5 if V else .28)); s = s.resize((sw, int(sw * s.height / s.width)))
        glow_paste(im, s, (W - sw) / 2 if V else W * .66, H * (.13 if V else .2), ease(t / .5), (255, 201, 77))
    y0 = H * (.13 if V else .2) + (int(W * .5 * 1350 / 1080) + 50 if V else 0)
    for k, (big, small) in enumerate(items):
        a = ease((t - .3 - .35 * k) / .4)
        if a <= 0: continue
        x = W * .08 + (1 - a) * 50; y = y0 + k * (130 if V else 150)
        d.text((x, y), big, font=S_MID, fill=MINT if k % 2 == 0 else HOT); d.text((x + 2, y + (66 if V else 60)), small, font=S_SM, fill=ICE)
    return im

def sc_end(t, dur):
    im = base(t); d = ImageDraw.Draw(im)
    ctext(d, H * .3, 'DESTINY STATUS', S_TITLE, MINT, ease(t / .4))
    d2 = ImageDraw.Draw(im)
    bw, bh = (420, 90) if V else (380, 80); bx, by = (W - bw) / 2, H * .3 + (150 if V else 120)
    d2.rounded_rectangle([bx, by, bx + bw, by + bh], 45, fill=HOT); d2.text((W / 2, by + bh / 2), 'OPEN BETA', font=S_MID, fill=(255, 255, 255), anchor='mm')
    ctext(d, by + bh + 70, 'free · make yours now', S_SM, INK, ease((t - .3) / .4))
    ctext(d, by + bh + 150, 'chooseyourdestiny.us', S_MID, ICE, ease((t - .5) / .4))
    ctext(d, H * .9, 'link in bio', S_PIX, HOT, ease((t - .8) / .4))
    return im

SCENES = [(sc_hook, 3.5), (sc_styles, 6.0), (sc_codes, 5.0), (sc_compat, 5.5), (sc_social, 5.0), (sc_end, 4.0)]

def render(fn, dur, path):
    tmp = path + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS; im = fn(t, dur)
        fade = min(1, t / .25, (dur - t) / .25)
        if fade < 1: im = Image.blend(Image.new('RGB', (W, H), BG1), im, max(0, fade))
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, path)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if os.environ.get('STILLS'):
        for k, (fn, dur) in enumerate(SCENES): fn(dur * .8, dur).save(os.path.join(OUT, f'still-{MODE}-{k}.jpg'), quality=85)
        sys.exit()
    parts = []
    for k, (fn, dur) in enumerate(SCENES):
        pth = os.path.join(OUT, f'scene-{MODE}-{k}.mp4'); render(fn, dur, pth); parts.append(pth)
    lst = os.path.join(OUT, f'list-{MODE}.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(OUT, f'silent-{MODE}.mp4')], check=True)
    print('done', sum(d for _, d in SCENES))
