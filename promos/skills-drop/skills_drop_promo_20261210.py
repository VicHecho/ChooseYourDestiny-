"""Agent skills drop promo (2026-12-10): 59 s, 1080x1920, pixel style, music bed.
Usage: python3 skills_drop_promo_20261210.py <workdir> <out.mp4>"""
import os, sys, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/chooseyourdestiny-'
PS = R + '/tools/sky-gen/PressStart2P-Regular.ttf'; PX = R + '/tools/sky-gen/PixelifySans-wght.ttf'
LOGO = R + '/earthy-provisions/pilot-turquoise-20261204/cyd-wordmark-glow-20261201.png'
MUSIC = os.environ.get('PROMO_MUSIC', R + '/sound-library/tera-mangala/tm-206-528hz-rev-strings.mp3')
BG, PANEL, EDGE, GOLD, INK, ORANGE, VIOLET, DIM = '#0A071C', '#2B1F5C', '#3B2F7A', '#FFC94D', '#F4F2FA', '#FF6A3D', '#9D7BFF', '#A9B4C6'
W, H = 1080, 1920
WORK, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); os.makedirs(WORK, exist_ok=True)
F = lambda p, s: ImageFont.truetype(p, s)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30']

def base(seed):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(220):
        x, y, s = r.randrange(W), r.randrange(H), r.choice([2, 3, 3, 4, 6])
        d.rectangle([x, y, x + s, y + s], fill=r.choice([INK, DIM, VIOLET, GOLD]))
    return im, d

def ctext(d, y, t, f, fill, maxw=960):
    size = f.size
    while F(f.path, size).getlength(t) > maxw and size > 16: size -= 2
    ff = F(f.path, size); d.text(((W - ff.getlength(t)) / 2, y), t, font=ff, fill=fill); return size

def wrapc(d, y, text, path, size, fill, maxw=900, lh=1.35):
    f = F(path, size); words = text.split(); line = ''
    for w in words + ['\0']:
        t = (line + ' ' + w).strip() if w != '\0' else None
        if t is not None and f.getlength(t) <= maxw: line = t; continue
        d.text(((W - f.getlength(line)) / 2, y), line, font=f, fill=fill); y += int(size * lh); line = w if w != '\0' else ''
    return y

def panel(d, box): d.rectangle(box, fill=PANEL, outline=EDGE, width=8)

def hook(k):
    im, d = base(1)
    ctext(d, 520, 'NEW DROP', F(PS, 44), ORANGE)
    y = wrapc(d, 640, '25 AGENT SKILLS', PS, 72, GOLD, lh=1.5)
    if k >= 1: y = wrapc(d, y + 60, 'The exact workflows behind our shows, readings, merch & client sites.', PX, 58, INK)
    if k >= 2: wrapc(d, y + 70, 'For Claude & any SKILL.md agent', PX, 46, VIOLET)
    return im

def listscene(seed, title, items, k):
    im, d = base(seed)
    ctext(d, 260, title, F(PS, 50), GOLD)
    panel(d, [70, 380, W - 70, 380 + 150 * len(items) + 70])
    for i, (n, p) in enumerate(items[:k]):
        y = 430 + i * 150
        d.text((115, y + 8), '>', font=F(PS, 40), fill=ORANGE)
        f = F(PX, 52); sz = 52
        while F(PX, sz).getlength(n) > 610: sz -= 2
        d.text((180, y + (52 - sz) // 2), n, font=F(PX, sz), fill=INK)
        pf = F(PS, 34); d.text((W - 120 - pf.getlength(p), y + 10), p, font=pf, fill=GOLD)
    return im

def sting():
    im, d = base(9); lg = Image.open(LOGO).convert('RGBA'); lg.thumbnail((900, 900))
    im.paste(lg, ((W - lg.width) // 2, (H - lg.height) // 2 - 80), lg)
    ctext(d, (H + lg.height) // 2 + 20, 'AGENT SKILLS', F(PS, 48), GOLD); return im

def offer(seed, big, small):
    im, d = base(seed); panel(d, [90, 620, W - 90, 1300])
    y = wrapc(d, 720, big, PS, 64, GOLD, maxw=820, lh=1.6)
    wrapc(d, y + 50, small, PX, 50, INK, maxw=820); return im

def endcard():
    im, d = base(11)
    ctext(d, 520, 'GET THE SKILLS', F(PS, 56), GOLD)
    panel(d, [90, 680, W - 90, 1180])
    wrapc(d, 740, 'chooseyourdestiny.us/pages/skills', PX, 44, INK, maxw=820)
    wrapc(d, 900, 'or search "Choose Your Destiny" on Agensi', PX, 46, VIOLET, maxw=820)
    wrapc(d, 1060, 'Link in bio', PS, 34, ORANGE)
    return im

C = [('Multi-Platform Scheduler', '$12'), ('Shorts to Long-Form', '$19'), ('Book to Daily Videos', '$19'), ('AI Documentary Pipeline', '$19'), ('Sleep Subliminal Producer', '$12'), ('Gameplay Clip Farm', '$12')]
A = [('Daily Astrology Carousel', '$19'), ('Pixel Zodiac Series', '$12'), ('Honest Divination Readings', '$9'), ('Persona ID Card', '$9')]
M = [('Printful Embroidery Separator', 'FREE'), ('Merch Mockup + Listing', '$9'), ('Wallpaper Pack Maker', '$9'), ('Handwriting to Font Kit', '$12'), ('Pinterest Daily Lookbook', '$9')]
K = [('Freelance Client Launch Kit', '$29'), ('Event Flyer to Events Page', '$9'), ('Roblox New Game Launch', '$9'), ('Roblox Update Checklist', '$5'), ('Big File to Phone', '$5')]

def seq(name, frames):  # frames: [(img, seconds)]
    parts = []
    for i, (im, s) in enumerate(frames):
        p = os.path.join(WORK, f'{name}-{i}.jpg'); im.save(p, quality=92); parts.append((p, s))
    tot = sum(s for _, s in parts); lst = os.path.join(WORK, name + '.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\nduration {s}\n" for p, s in parts) + f"file '{parts[-1][0]}'\n")
    tmp = os.path.join(WORK, name + '.part.mp4'); out = os.path.join(WORK, name + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf',
                    f'fps=30,format=yuv420p,trim=duration={tot},fade=t=in:d=0.25,fade=t=out:st={tot-0.25}:d=0.25'] + ENC + [tmp], check=True)
    os.replace(tmp, out); return out, tot

def stepped(name, seed, title, items, total):
    n = len(items); first = 1.0; each = (total - first - 1.5) / n
    fr = [(listscene(seed, title, items, 0), first)] + [(listscene(seed, title, items, k), each) for k in range(1, n)] + [(listscene(seed, title, items, n), each + 1.5)]
    return seq(name, fr)

scenes = [seq('s1', [(hook(0), 1.2), (hook(1), 2.0), (hook(2), 1.8)]),
          stepped('s2', 2, 'CONTENT ENGINES', C, 8), stepped('s3', 3, 'ASTROLOGY & SPIRIT', A, 8),
          stepped('s4', 4, 'MERCH & DESIGN', M, 8), stepped('s5', 5, 'CLIENTS & ROBLOX', K, 9),
          seq('s6', [(sting(), 3)]),
          seq('s7', [(offer(6, 'FROM $5', 'Skills from $5 to $29. Buy once, keep it.'), 3.25),
                     (offer(7, 'ONE IS FREE', 'Try the Printful Embroidery Separator free on Agensi.'), 3.25),
                     (offer(8, 'SCANNED', 'Every skill is security-scanned and reviewed on Agensi.'), 3.25),
                     (offer(12, 'WORKS WITH', 'Claude, Claude Code, Codex, Cursor and more.'), 3.25)]),
          seq('s8', [(endcard(), 5)])]
lst = os.path.join(WORK, 'all.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p, _ in scenes))
tot = sum(t for _, t in scenes); silent = os.path.join(WORK, 'silent.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
tmp = OUT[:-4] + '.part.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', MUSIC, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', f'atrim=0:{tot},afade=t=in:d=1,afade=t=out:st={tot-2.5}:d=2.5,loudnorm=I=-16:TP=-1.5',
                '-c:a', 'aac', '-b:a', '192k', '-t', str(tot), '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, OUT)
endcard().save(OUT[:-4].replace('promo', 'promo-cover') + '.jpg', quality=92) if False else hook(2).save(os.path.join(os.path.dirname(OUT), 'skills-drop-promo-cover-20261210.jpg'), quality=92)
print('done', OUT, tot)
