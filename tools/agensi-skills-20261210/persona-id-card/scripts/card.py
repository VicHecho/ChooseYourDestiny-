#!/usr/bin/env python3
"""RPG-style persona ID / character status card.

Usage:
  python3 card.py persona.json out.png [--size 1080x1350]

persona.json:
{"name": "NOVA", "title": "Signal Hacker", "class": "Seer", "level": 33, "alignment": "Chaotic Good",
 "portrait": "portrait.png",            // optional; stylized art, not a real photo unless it's yours
 "stats": {"INT": 82, "WIS": 91, "CHA": 74, "DEX": 55, "STR": 40, "LUCK": 66},   // 0-100
 "skills": ["Pattern reading", "Night owl", "Code weaving"],
 "quote": "Choose your destiny.", "id": "PID-0001", "theme": [10, 7, 28], "accent": [255, 201, 77]}
Needs: pip install pillow. Uses DejaVu fonts if present, else Pillow's default font.
"""
import argparse, glob, json, os
from PIL import Image, ImageDraw, ImageFont


def font(bold, size):
    pats = ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
            '/Library/Fonts/Courier New Bold.ttf' if bold else '/Library/Fonts/Courier New.ttf',
            'C:/Windows/Fonts/courbd.ttf' if bold else 'C:/Windows/Fonts/cour.ttf']
    for p in pats:
        if glob.glob(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('persona'); ap.add_argument('out'); ap.add_argument('--size', default='1080x1350')
    a = ap.parse_args(); p = json.load(open(a.persona, encoding='utf-8'))
    W, H = map(int, a.size.split('x')); base = os.path.dirname(os.path.abspath(a.persona))
    bg = tuple(p.get('theme', [10, 7, 28])); acc = tuple(p.get('accent', [255, 201, 77])); ink = (240, 238, 250); dim = (150, 160, 185)
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im); m = int(W * 0.06)
    d.rectangle([m // 2, m // 2, W - m // 2, H - m // 2], outline=acc, width=6)
    d.rectangle([m // 2 + 12, m // 2 + 12, W - m // 2 - 12, H - m // 2 - 12], outline=dim, width=2)
    d.text((m, m), 'STATUS', font=font(True, 34), fill=acc)
    d.text((W - m, m), p.get('id', ''), font=font(False, 26), fill=dim, anchor='ra')
    ps = int(W * 0.36); py = m + 70
    d.rectangle([m, py, m + ps, py + ps], fill=tuple(min(255, c + 25) for c in bg), outline=acc, width=4)
    if p.get('portrait'):
        por = Image.open(os.path.join(base, p['portrait'])).convert('RGB')
        s = min(por.size); por = por.crop(((por.width - s) // 2, (por.height - s) // 2, (por.width + s) // 2, (por.height + s) // 2))
        im.paste(por.resize((ps - 8, ps - 8)), (m + 4, py + 4))
    x = m + ps + 40; y = py
    d.text((x, y), p.get('name', ''), font=font(True, 64), fill=ink); y += 84
    for k in ('title', 'class', 'alignment'):
        if p.get(k): d.text((x, y), f"{k.upper():<11}{p[k]}", font=font(False, 28), fill=dim); y += 44
    d.text((x, y + 10), f"LV {p.get('level', 1)}", font=font(True, 56), fill=acc)
    y = py + ps + 50; bw = W - 2 * m - 170
    for k, v in p.get('stats', {}).items():
        d.text((m, y), k, font=font(True, 30), fill=ink)
        d.rectangle([m + 110, y + 4, m + 110 + bw, y + 32], outline=dim, width=2)
        n = 20; seg = bw / n
        for i in range(round(n * max(0, min(100, v)) / 100)):
            d.rectangle([m + 113 + i * seg, y + 7, m + 110 + (i + 1) * seg - 3, y + 29], fill=acc)
        d.text((W - m, y), str(v), font=font(False, 28), fill=ink, anchor='ra'); y += 56
    if p.get('skills'):
        y += 16; d.text((m, y), 'SKILLS', font=font(True, 30), fill=acc); y += 48
        for s in p['skills'][:5]: d.text((m + 20, y), '▸ ' + s, font=font(False, 30), fill=ink); y += 44
    if p.get('quote'):
        d.text((W // 2, H - m - 30), '“' + p['quote'] + '”', font=font(False, 30), fill=dim, anchor='mb')
    im.save(a.out); print('wrote', a.out)


if __name__ == '__main__':
    main()
