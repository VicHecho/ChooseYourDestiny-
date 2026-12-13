"""Earthy Provisions episode cover template (1080x1920).
Usage: python3 cover_template_20261206.py <cutout.png> <FILE.HRB> <EP label> <title> <latin> <out.jpg>
Key content (title + specimen) sits inside the centre 1080x1080 square so grid crops still read.
"""
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
F = '/usr/share/fonts/truetype/liberation/'
def font(name, size): return ImageFont.truetype(F + name, size)
BOLD, REG, MONO, MONOB = 'LiberationSans-Bold.ttf', 'LiberationSans-Regular.ttf', 'LiberationMono-Regular.ttf', 'LiberationMono-Bold.ttf'

TEAL = (0, 128, 128); GRAY = (192, 192, 192); DARK = (128, 128, 128)
NAVY1 = (0, 0, 128); NAVY2 = (16, 132, 208); WHITE = (255, 255, 255); BLACK = (0, 0, 0)
SAND = (236, 222, 190); MINT = (64, 208, 192); AMBER = (240, 140, 40)

def bevel(d, x0, y0, x1, y1, inset=False, w=3):
    a, b = (DARK, WHITE) if inset else (WHITE, DARK)
    for i in range(w):
        d.line([(x0+i, y1-i), (x0+i, y0+i), (x1-i, y0+i)], fill=a)
        d.line([(x0+i, y1-i), (x1-i, y1-i), (x1-i, y0+i)], fill=b)

def titlebar(img, d, x0, y0, x1, h, text, size=34, buttons=True):
    bar = Image.new('RGB', (x1-x0, h))
    bd = ImageDraw.Draw(bar)
    for x in range(x1-x0):
        t = x / (x1-x0)
        bd.line([(x, 0), (x, h)], fill=tuple(int(NAVY1[i]+(NAVY2[i]-NAVY1[i])*t) for i in range(3)))
    img.paste(bar, (x0, y0))
    cx, cy = x0+26, y0+h//2
    d.polygon([(cx-13, cy), (cx, cy-13), (cx+13, cy), (cx, cy+13)], fill=MINT, outline=WHITE)
    d.text((x0+52, y0+h//2), text, font=font(BOLD, size), fill=WHITE, anchor='lm')
    if buttons:
        bx = x1-10
        for g in ['×', '□', '_']:
            bx -= 42
            d.rectangle([bx, y0+8, bx+36, y0+h-8], fill=GRAY); bevel(d, bx, y0+8, bx+36, y0+h-8, w=2)
            d.text((bx+18, y0+h//2), g, font=font(BOLD, 26), fill=BLACK, anchor='mm')

def window(img, d, x0, y0, x1, y1, title, size=34, h=56):
    d.rectangle([x0, y0, x1, y1], fill=GRAY); bevel(d, x0, y0, x1, y1)
    titlebar(img, d, x0+5, y0+5, x1-5, h, title, size)
    return y0+5+h

def fit(d, text, fname, maxw, start):
    s = start
    while s > 20 and d.textlength(text, font=font(fname, s)) > maxw: s -= 2
    return font(fname, s)

def build(cut, fname, ep, title, latin, out):
    img = Image.new('RGB', (W, H), TEAL)
    d = ImageDraw.Draw(img)
    # faint desktop grid
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=(0, 118, 118))
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=(0, 118, 118))

    # header window (outside centre square)
    top = window(img, d, 30, 70, W-30, 360, 'EARTHY PROVISIONS', 36)
    d.rectangle([50, top+18, W-50, 340], fill=BLACK); bevel(d, 50, top+18, W-50, 340, inset=True)
    d.text((76, top+56), 'C:\\PROVISIONS\\HERBS>', font=font(MONO, 40), fill=(200, 200, 200), anchor='lm')
    d.text((76, top+118), f'open {fname}_', font=font(MONOB, 40), fill=MINT, anchor='lm')

    # specimen window (centre square: y 420..1500)
    sy0, sy1 = 430, 1200
    top = window(img, d, 30, sy0, W-30, sy1, f'{fname} - Specimen Viewer', 32)
    px0, py0, px1, py1 = 52, top+16, W-52, sy1-22
    d.rectangle([px0, py0, px1, py1], fill=SAND); bevel(d, px0, py0, px1, py1, inset=True)
    c = Image.open(cut).convert('RGBA')
    bb = c.getbbox(); c = c.crop(bb)
    bw, bh = px1-px0-60, py1-py0-60
    sc = min(bw/c.width, bh/c.height); c = c.resize((int(c.width*sc), int(c.height*sc)), Image.LANCZOS)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); sh.putalpha(c.getchannel('A').point(lambda a: int(a*0.35)))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    ox, oy = px0+(px1-px0-c.width)//2, py0+(py1-py0-c.height)//2
    img.paste((60, 40, 20), (ox+14, oy+18), sh)
    img.paste(c, (ox, oy), c)

    # title panel (still inside centre square)
    ty0, ty1 = 1225, 1490
    d.rectangle([22, ty0, W-22, ty1], fill=(120, 60, 30))
    d.rectangle([34, ty0+12, W-34, ty1-12], fill=(4, 6, 28))
    d.text((66, ty0+52), 'EARTHY PROVISIONS', font=font(BOLD, 38), fill=AMBER, anchor='lm')
    d.text((66, ty0+140), ep, font=fit(d, ep, BOLD, W-140, 96), fill=MINT, anchor='lm')
    d.text((66, ty0+218), title, font=fit(d, title, BOLD, W-140, 56), fill=WHITE, anchor='lm')

    # info strip (outside square)
    iy = window(img, d, 30, 1530, W-30, 1790, 'Properties', 30, 50)
    rows = [('Latin', latin), ('Folder', 'Herbs'), ('Series', 'chooseyourdestiny.us')]
    for i, (k, v) in enumerate(rows):
        y = iy+38+i*58
        d.text((70, y), k, font=font(BOLD, 34), fill=BLACK, anchor='lm')
        d.text((320, y), v, font=font(REG, 34), fill=BLACK, anchor='lm')

    # taskbar
    d.rectangle([0, 1830, W, H], fill=GRAY); d.line([(0, 1832), (W, 1832)], fill=WHITE, width=3)
    d.rectangle([12, 1845, 170, 1905], fill=GRAY); bevel(d, 12, 1845, 170, 1905)
    for i, col in enumerate([(230, 40, 40), (40, 180, 60), (30, 90, 230), (250, 210, 30)]):
        d.rectangle([28+(i % 2)*16, 1860+(i//2)*16, 42+(i % 2)*16, 1874+(i//2)*16], fill=col)
    d.text((70, 1875), 'Start', font=font(BOLD, 34), fill=BLACK, anchor='lm')
    d.rectangle([185, 1845, 560, 1905], fill=GRAY); bevel(d, 185, 1845, 560, 1905, inset=True)
    d.text((205, 1875), fname, font=fit(d, fname, BOLD, 340, 32), fill=BLACK, anchor='lm')
    d.rectangle([900, 1845, 1068, 1905], fill=GRAY); bevel(d, 900, 1845, 1068, 1905, inset=True)
    d.text((984, 1875), '12:30 PM', font=font(REG, 30), fill=BLACK, anchor='mm')

    img.save(out, quality=92)

if __name__ == '__main__':
    build(*sys.argv[1:7])
