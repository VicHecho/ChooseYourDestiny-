"""Mall World (Amenti Mallworld) loop builder, 2026-12-20. Locked order after Vic's "that's all" (Dec 20, 1:17 AM).
Strict alternation bump, slide, bump, slide... every segment exactly 5 s (Vic's sleep rule). 42 segments = 210 s.
Look: Wired, dimmed neon. Text in Vic's Shlop cut-out lettering (brand/choose-bumps/glyphs), neon pink with magenta glow.
Usage: python3 mall_world_loop_20261220.py <workdir> <audio.wav|m4a> <out.mp4> [--sheet]
  <workdir> must hold clips/ and stills/ as named in subliminals/mall-world-cancer-fullmoon-20261223/.
  --sheet only renders the 21 bump cards and a contact sheet of bump + slide pairs.
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import choose_bump_20261207 as CB

W, H, FPS, SEG = 1920, 1080, 30, 5.0
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
INK, GLOW, GLOW2 = (255, 214, 244), (255, 47, 185), (63, 244, 255)
DECO_TOP = None      # optional RGBA mark centred at the top of every bump (MALLWORLD v2: the neon angel)
DECO_BOTTOM = None   # optional RGBA mark centred at the bottom of every bump (MALLWORLD v2: the glow logo)
DECO_MARGIN = 34
FLANK = False        # Vic's Choose bump layout: his outline sword left of the words, his lily right of them (neon glow)
_FLANK_CACHE = {}


def _flank_art(name, h):
    key = (name, h)
    if key not in _FLANK_CACHE:
        im = Image.open(os.path.join(HERE, '..', '..', 'brand', 'choose-bumps', 'assets', name)).convert('RGBA')
        im = im.crop(im.getbbox()); im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
        _FLANK_CACHE[key] = im
    return _FLANK_CACHE[key]


def _neon_paste(cv, L, x, y, big=False):
    g2, p2 = glow(L, GLOW2, 0.35, 26 if big else 20); cv.alpha_composite(g2, (x - p2, y - p2))
    g1, p1 = glow(L, GLOW, 0.9, 8); cv.alpha_composite(g1, (x - p1, y - p1)); cv.alpha_composite(g1, (x - p1, y - p1))
    # keep the art's own light and shade, tinted to the neon ink
    a = np.asarray(L).astype(np.float32); lum = a[..., :3].mean(2, keepdims=True) / 255
    a[..., :3] = (0.25 + 0.75 * lum) * np.array(INK, np.float32)
    cv.alpha_composite(Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA'), (x, y))
GRADE = "eq=gamma=0.9:saturation=0.92,lutyuv=y=val*{y}"

# (bump text, slide kind, source, in-point s, luma scale, extra crop)
ORDER = [
 ("MALL WORLD|FULL MOON IN CANCER",          'still', 'mall-world-vic-still94-20261220.png', 0, 0.80, 'crop=1160:652:92:58'),  # the liminal school, rune door
 ("the longest nights|the brightest moon",   'still', 'mall-world-vic-still07-20261220.png', 0, 0.84, ''),   # the guide's hand in the fog
 ("the doors stay open|after hours",         'still', 'mall-world-vic-still27-20261220.png', 0, 0.82, ''),   # AMENTI MALLWORLD gate
 ("I rise out of my body|light and easy",    'clip',  'mall-world-vic-clip18-levitation-telepath-chamber-20261220.mp4', 4.9, 0.70, ''),
 ("YOU ARE HERE",                            'still', 'mall-world-vic-still22-20261220.png', 0, 0.84, ''),   # escalators under the galaxy
 ("my guide is waiting|by the fountain",     'still', 'mall-world-vic-still04-20261220.png', 0, 0.84, ''),   # the mall city and fountain
 ("I follow my guide|I am never lost",       'clip',  'mall-world-vic-clip09-escher-stairs-chase-portrait-20261220.mp4', 2.5, 0.86, 'crop=1396:785:0:349'),
 ("lost & found|everyone I love",            'clip',  'mall-world-vic-clip37-hologram-plaza-portal-reunion-20261220.mp4', 4.9, 0.80, ''),
 ("we meet again|it feels like no time passed", 'still', 'mall-world-vic-still13-20261220.png', 0, 0.86, ''),  # reunion on the cliff
 ("I visit the Source|I come home full",     'still', 'mall-world-vic-still12-20261220.png', 0, 0.84, ''),   # the portal mountain
 ("refill|divine energy|always free",        'still', 'mall-world-vic-still35-20261220.png', 0, 0.80, ''),   # Healing Center
 ("I download what I need|I remember it when I wake", 'clip', 'mall-world-vic-clip40-library-moon-goddess-20261220.mp4', 2.5, 0.84, ''),
 ("the gods shop here too",                  'clip',  'mall-world-vic-clip29-cineplex-popcorn-lion-20261220.mp4', 3.5, 0.84, ''),
 ("Hermes holds the map|Anubis holds the lantern", 'clip', 'mall-world-vic-clip43-hall-of-maat-anubis-20261220.mp4', 2.5, 0.90, ''),
 ("my psychic senses|open wider every night", 'clip', 'mall-world-vic-clip17-orb-room-telepaths-20261220.mp4', 4.5, 0.80, ''),
 ("I see clearly|I hear clearly|I know",     'clip',  'mall-world-vic-clip19-light-whips-telepath-chamber-20261220.mp4', 2.5, 0.70, ''),
 ("player two|has entered the lobby",        'clip',  'mall-world-vic-clip13-spiral-stairs-laser-tag-20261220.mp4', 1.5, 0.86, ''),
 ("I play to win|I play for fun",            'clip',  'mall-world-vic-clip14-temple-stairs-laser-tag-20261220.mp4', 1.5, 0.84, ''),
 ("both gates are open tonight",             'clip',  'mall-world-vic-clip35-festival-dragon-fireworks-20261220.mp4', 0.5, 0.74, ''),
 ("I come back to my body|rested and whole", 'still', 'mall-world-vic-still78-20261220.png', 0, 0.58, ''),   # Safe-Trip Room, jade table
 ("see you at the mall",                     'clip',  'mall-world-vic-clip31-drive-in-obelisk-20261220.mp4', 4.9, 0.82, ''),
]
assert len(ORDER) == 21


def glow(L, rgb, a, r):
    pad = r * 4; P = Image.new('RGBA', (L.width + 2 * pad, L.height + 2 * pad), (0, 0, 0, 0)); P.alpha_composite(L, (pad, pad))
    return CB.tint(P, rgb, a).filter(ImageFilter.GaussianBlur(r)), pad


def card(text, title=False):
    yy, xx = np.mgrid[0:H, 0:W]
    v = np.exp(-(((xx - W / 2) / (W * 0.55)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2))
    bg = np.zeros((H, W, 3)); bg[..., 0] = 6 + 10 * v; bg[..., 1] = 4 + 14 * v; bg[..., 2] = 12 + 22 * v
    cv = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
    lines = [CB.line_img(t.strip()) for t in text.split('|')]
    lines = [L.crop((0, 0, L.width, L.getbbox()[3])) for L in lines]
    cap = CB.META['cap_height']
    target = (([150, 72] if len(lines) == 2 else [150, 112, 64]) if title else [120 if len(lines) == 1 else 96 if len(lines) == 2 else 84] * len(lines))
    sc = [min(t / cap, 1500 / L.width) for t, L in zip(target, lines)]
    if not title: m = min(sc); sc = [m] * len(lines)
    lines = [L.resize((max(1, round(L.width * q)), max(1, round(L.height * q))), Image.LANCZOS) for q, L in zip(sc, lines)]
    gap = 38; hh = sum(L.height for L in lines) + gap * (len(lines) - 1); y = (H - hh) // 2
    if DECO_TOP is not None or DECO_BOTTOM is not None:
        top = DECO_MARGIN + (DECO_TOP.height + 22 if DECO_TOP is not None else 0)
        bot = H - DECO_MARGIN - (DECO_BOTTOM.height + 22 if DECO_BOTTOM is not None else 0)
        if hh > bot - top:   # shrink the words to fit between the marks
            f = (bot - top) / hh
            lines = [L.resize((max(1, round(L.width * f)), max(1, round(L.height * f))), Image.LANCZOS) for L in lines]
            gap = round(gap * f); hh = sum(L.height for L in lines) + gap * (len(lines) - 1)
        y = max(top, min((H - hh) // 2, bot - hh))
    if FLANK:
        # sword left, flower right, as in Vic's centered Choose bumps: a bit taller than the words, centred a little low
        # Vic, 7:30 AM (circled them): his isolated OUTLINE sword and lily, brand/choose-bumps/assets/sword.png and
        # flower.png (about 1070 px tall, so they stay sharp); flower 0.88 of the sword's height, bottoms level
        GAP, EDGE = 120, 70
        sh = int(min(max(hh * 1.15, 320), 440))
        sw, fl = _flank_art('sword.png', sh), _flank_art('flower.png', int(sh * 0.88))
        room = W - 2 * (EDGE + max(sw.width, fl.width) + GAP)
        mw = max(L.width for L in lines)
        if mw > room:
            f = room / mw
            lines = [L.resize((max(1, round(L.width * f)), max(1, round(L.height * f))), Image.LANCZOS) for L in lines]
            gap = round(gap * f); hh = sum(L.height for L in lines) + gap * (len(lines) - 1); mw = max(L.width for L in lines)
            y = (H - hh) // 2 if DECO_TOP is None and DECO_BOTTOM is None else max(top, min((H - hh) // 2, bot - hh))
        x0, x1 = (W - mw) // 2, (W + mw) // 2
        cy = y + hh / 2 + 0.12 * sh
        _neon_paste(cv, sw, x0 - GAP - sw.width, int(cy - sw.height / 2))
        _neon_paste(cv, fl, x1 + GAP, int(cy + sw.height / 2 - fl.height))
        if DECO_TOP is not None: cv.alpha_composite(DECO_TOP, ((W - DECO_TOP.width) // 2, DECO_MARGIN))
        if DECO_BOTTOM is not None: cv.alpha_composite(DECO_BOTTOM, ((W - DECO_BOTTOM.width) // 2, H - DECO_MARGIN - DECO_BOTTOM.height))
    for L in lines:
        x = (W - L.width) // 2
        g2, p2 = glow(L, GLOW2, 0.35, 34); cv.alpha_composite(g2, (x - p2, y - p2))
        g1, p1 = glow(L, GLOW, 0.9, 12); cv.alpha_composite(g1, (x - p1, y - p1)); cv.alpha_composite(g1, (x - p1, y - p1))
        cv.alpha_composite(CB.tint(L, INK), (x, y)); y += L.height + gap
    return cv.convert('RGB')


def seg_bump(img, out, fin, fout):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', img, '-vf',
                    f'format=yuv420p,loop=-1:1,trim=duration={SEG},fade=t=in:d={fin},fade=t=out:st={SEG - fout}:d={fout}']
                   + ENC + [out], check=True)


def seg_still(img, out, y, crop, fin=0.4, fout=0.4):
    n = int(SEG * FPS)
    pre = (crop + ',') if crop else ''
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', img, '-vf',
                    f"{pre}scale=3840:2160,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},"
                    f"{GRADE.format(y=y)},format=yuv420p,fade=t=in:d={fin},fade=t=out:st={SEG - fout}:d={fout}"]
                   + ENC + ['-frames:v', str(n), out], check=True)


def seg_clip(path, ss, out, y, crop, fin=0.4, fout=0.4):
    n = int(SEG * FPS)
    pre = (crop + ',') if crop else ''
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.2f}', '-i', path, '-an', '-vf',
                    f"{pre}scale={W}:{H},fps={FPS},{GRADE.format(y=y)},format=yuv420p,"
                    f"fade=t=in:d={fin},fade=t=out:st={SEG - fout}:d={fout}"] + ENC + ['-frames:v', str(n), out], check=True)


def main():
    work, audio, out = sys.argv[1:4]
    sheet = '--sheet' in sys.argv
    os.makedirs(f'{work}/seg', exist_ok=True)
    for i, (b, *_r) in enumerate(ORDER):
        card(b, title=(i == 0)).save(f'{work}/seg/b{i:02d}.png')
    if sheet:
        th = []
        for i, (b, kind, src, ss, y, crop) in enumerate(ORDER):
            bi = Image.open(f'{work}/seg/b{i:02d}.png').resize((384, 216))
            if kind == 'still':
                si = Image.open(f'{work}/stills/{src}').convert('RGB')
            else:
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss + 2.5:.2f}', '-i', f'{work}/clips/{src}', '-frames:v', '1',
                                '-vf', (crop + ',' if crop else '') + f'scale={W}:{H},{GRADE.format(y=y)}', '/tmp/f.png'], check=True)
                si = Image.open('/tmp/f.png').convert('RGB')
            if kind == 'still':
                if crop:
                    si = si.crop((92, 58, 92 + 1160, 58 + 652))
                a = np.asarray(si.resize((384, 216))).astype(float) * y * 0.95
                si = Image.fromarray(a.clip(0, 255).astype(np.uint8))
            else:
                si = si.resize((384, 216))
            th.append((bi, si))
        cols = 3; rows = (len(th) + cols - 1) // cols
        sh = Image.new('RGB', (cols * (2 * 384 + 16), rows * 226), (20, 20, 24)); d = ImageDraw.Draw(sh)
        for k, (bi, si) in enumerate(th):
            x = (k % cols) * (2 * 384 + 16); yv = (k // cols) * 226
            sh.paste(bi, (x, yv)); sh.paste(si, (x + 386, yv)); d.text((x + 4, yv + 2), str(k + 1), fill=(255, 255, 255))
        sh.save(out); print('sheet', out); return
    parts = []
    last = len(ORDER) - 1
    for i, (b, kind, src, ss, y, crop) in enumerate(ORDER):
        # each piece is written to a .part name and renamed only once ffmpeg finishes,
        # so a stopped run never leaves a short file that a later run would reuse
        p = f'{work}/seg/s{2 * i:03d}.mp4'
        if not os.path.exists(p):
            t = p[:-4] + '.part.mp4'; seg_bump(f'{work}/seg/b{i:02d}.png', t, 1.5 if i == 0 else 0.4, 0.4); os.replace(t, p)
        parts.append(p)
        p = f'{work}/seg/s{2 * i + 1:03d}.mp4'
        if not os.path.exists(p):
            fo = 2.0 if i == last else 0.4; t = p[:-4] + '.part.mp4'
            if kind == 'still': seg_still(f'{work}/stills/{src}', t, y, crop, fout=fo)
            else: seg_clip(f'{work}/clips/{src}', ss, t, y, crop, fout=fo)
            os.replace(t, p)
        parts.append(p); print('seg', i + 1, flush=True)
    open(f'{work}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{work}/list.txt', '-c', 'copy', f'{work}/video.mp4'], check=True)
    tmp = out[:-4] + '.part.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{work}/video.mp4', '-i', audio, '-map', '0:v', '-map', '1:a', '-t', str(SEG * 2 * len(ORDER)),
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out); print('ok', out, len(parts), 'segments')


if __name__ == '__main__':
    main()
