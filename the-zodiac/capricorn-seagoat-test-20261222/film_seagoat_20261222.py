# Film the sea-goat turntable as a 1080x1920 vertical loop on the Capricorn wallpaper.
# Usage: python3 film_seagoat_20261222.py <repo> <vol.npy> <out.mp4> [--still out.jpg]
import sys, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0] if '/' in sys.argv[0] else '.')
from render_seagoat_20261222 import render
REPO, VOL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
STILL = sys.argv[sys.argv.index('--still') + 1] if '--still' in sys.argv else None
W, H, FPS, N, SC = 1080, 1920, 30, 240, 6          # one turn every 8 s
vol = np.load(VOL)
bg = Image.open(REPO + '/the-zodiac/wallpapers/capricorn-pixel-phone-20261222.png').convert('RGB')
bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H))
bg = np.array(bg).astype(np.float32) * 0.30
yy = np.arange(H, dtype=np.float32)[:, None, None]
bg *= np.clip(np.minimum(np.abs(yy - 260) / 260, np.abs(yy - 1730) / 230), 0.25, 1.0)
glow = np.zeros((H // 4, W // 4), np.float32)
cv2.circle(glow, (W // 8, int(H * 0.53) // 4), 70, 1.0, -1)
glow = cv2.GaussianBlur(glow, (0, 0), 28)
glow = cv2.resize(glow, (W, H))[..., None] * np.array([20, 70, 78], np.float32)
bg = np.clip(bg + glow, 0, 255).astype(np.uint8)
font = REPO + '/tools/sky-gen/PressStart2P-Regular.ttf'
im = Image.fromarray(bg); d = ImageDraw.Draw(im)
def ctext(y, s, size, col):
    f = ImageFont.truetype(font, size); w = d.textlength(s, font=f)
    d.text(((W - w) // 2, y), s, font=f, fill=col)
ctext(150, 'THE ZODIAC', 34, (125, 200, 200))
ctext(220, 'CAPRICORN', 76, (219, 217, 209))
ctext(330, 'THE SEA-GOAT', 34, (138, 150, 170))
ctext(1660, 'RISE FROM THE DEEP.', 30, (125, 200, 200))
ctext(1712, 'STAND ON THE SUMMIT.', 30, (219, 217, 209))
ctext(1800, 'CHOOSEYOURDESTINY.US', 22, (110, 120, 136))
base = np.array(im)
p = None
if not STILL:
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + '.part.mp4'], stdin=subprocess.PIPE)
frames = [int(N * 0.15)] if STILL else range(N)
for i in frames:
    t = render(vol, 2 * math.pi * i / N + math.radians(35))
    big = cv2.resize(t, None, fx=SC, fy=SC, interpolation=cv2.INTER_NEAREST)
    fr = base.copy()
    bh, bw = big.shape[:2]
    x0, y0 = (W - bw) // 2, int(H * 0.53) - bh // 2 - 40
    m = big[..., 3] > 0
    fr[y0:y0 + bh, x0:x0 + bw][m] = big[..., :3][m]
    if STILL:
        Image.fromarray(fr).save(STILL, quality=92); print('still', bw, bh); break
    p.stdin.write(fr.tobytes())
if p:
    p.stdin.close(); p.wait()
    import os; os.replace(OUT + '.part.mp4', OUT); print('ok', OUT)
