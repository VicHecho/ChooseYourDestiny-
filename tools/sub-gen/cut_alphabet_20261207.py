"""Cut Vic's Choose-bump lettering (his Shlop renders) into a reusable glyph set.
Usage: python3 cut_alphabet_20261207.py <psd_dir> <out_dir>
Writes out_dir/<char>.png (white RGBA at 200 pt scale), widths.json and sheet.png.
Pass 1 keeps words whose letters are separated by clear gaps; pass 2 splits touching
letters at the thinnest columns, guided by pass-1 letter widths.
"""
import glob, json, os, sys
import numpy as np
from PIL import Image
from psd_tools import PSDImage

NAMES = {'&': 'amp', '+': 'plus', "'": 'apos', '.': 'dot', ',': 'comma', '?': 'q_mark', '!': 'excl', '-': 'dash', ':': 'colon'}

def layers(psd_dir):
    for f in sorted(glob.glob(os.path.join(psd_dir, '*.psd'))):
        for l in PSDImage.open(f).descendants():
            if l.kind == 'type' and l.visible:
                size = l.engine_dict['StyleRun']['RunArray'][0]['StyleSheet']['StyleSheetData']['FontSize']
                im = l.topil()
                if im is None: continue
                if size != 200:
                    im = im.resize((round(im.width * 200 / size), round(im.height * 200 / size)), Image.LANCZOS)
                yield os.path.basename(f), l.text.strip().replace('\r', ' ').replace('\n', ' ').lower(), im

def runs(col):
    out, s = [], None
    for x, v in enumerate(col):
        if v and s is None: s = x
        if not v and s is not None: out.append((s, x)); s = None
    if s is not None: out.append((s, len(col)))
    return out

def words_of(im, text):
    """Split a line into word images using wide gaps; returns [(word, x0, x1)] or None."""
    a = np.array(im)[:, :, 3] > 40
    segs = runs(a.any(0))
    words = text.split()
    if len(segs) < len(words): return None
    # merge segments separated by small gaps until we have len(words) groups: cut at the largest gaps
    gaps = sorted(range(len(segs) - 1), key=lambda i: segs[i + 1][0] - segs[i][1], reverse=True)[:len(words) - 1]
    cuts = sorted(gaps); out, start = [], 0
    for c in cuts + [len(segs) - 1]:
        out.append((segs[start][0], segs[c][1])); start = c + 1
    return list(zip(words, [o[0] for o in out], [o[1] for o in out]))

def split_word(im, x0, x1, word, widths):
    a = (np.array(im)[:, x0:x1, 3] > 40)
    H = a.shape[0]
    body = a[: int(H * 0.62)]  # cap body, above most drips
    prof = body.sum(0).astype(float)
    n = len(word)
    segs = runs(a.any(0))
    if len(segs) == n:
        return [(x0 + s, x0 + e, True) for s, e in segs]
    W = x1 - x0
    exp = np.array([widths.get(c, np.mean(list(widths.values())) if widths else W / n) for c in word], float)
    exp = exp / exp.sum() * W
    bounds = np.concatenate([[0], np.cumsum(exp)])
    cuts = [0]
    for k in range(1, n):
        c = int(bounds[k]); lo, hi = max(cuts[-1] + 8, c - int(exp[k - 1] * 0.3)), min(W - 8, c + int(exp[k] * 0.3))
        if hi <= lo: cuts.append(c); continue
        win = prof[lo:hi]
        cuts.append(lo + int(np.argmin(win + 0.02 * np.abs(np.arange(lo, hi) - c))))
    cuts.append(W)
    return [(x0 + cuts[i], x0 + cuts[i + 1], False) for i in range(n)]

def main(psd_dir, out):
    os.makedirs(out, exist_ok=True)
    lines = list(layers(psd_dir))
    widths, best = {}, {}
    for pass_no in (1, 2):
        for fname, text, im in lines:
            ws = words_of(im, text)
            if not ws: continue
            for word, x0, x1 in ws:
                parts = split_word(im, x0, x1, word, widths)
                for ch, (a0, a1, clean) in zip(word, parts):
                    if pass_no == 1 and not clean: continue
                    g = im.crop((a0, 0, a1, im.height))
                    bb = g.getbbox()
                    if not bb: continue
                    g = g.crop((bb[0], 0, bb[2], im.height))
                    if clean: widths.setdefault(ch, g.width)
                    score = (2 if clean else 1, -abs(g.width - widths.get(ch, g.width)))
                    if ch not in best or score > best[ch][0]:
                        best[ch] = (score, g, fname)
    meta = {}
    for ch, (score, g, fname) in sorted(best.items()):
        name = NAMES.get(ch, ch)
        g.save(os.path.join(out, f'{name}.png'))
        meta[ch] = dict(file=f'{name}.png', width=g.width, clean=score[0] == 2, source=fname)
    json.dump(dict(height=lines[0][2].height, glyphs=meta), open(os.path.join(out, 'glyphs.json'), 'w'), indent=1)
    # contact sheet
    keys = sorted(best); cols = 10; cw, chh = 230, 330
    sheet = Image.new('RGB', (cols * cw, ((len(keys) + cols - 1) // cols) * chh), (25, 20, 40))
    from PIL import ImageDraw
    d = ImageDraw.Draw(sheet)
    for i, k in enumerate(keys):
        g = best[k][1]; x, y = (i % cols) * cw, (i // cols) * chh
        t = g.copy(); t.thumbnail((cw - 20, chh - 40))
        sheet.paste(t, (x + 10, y + 10), t)
        d.text((x + 10, y + chh - 25), f"{k} {'ok' if best[k][0][0] == 2 else 'cut'}", fill=(255, 200, 80))
    sheet.save(os.path.join(out, 'sheet.png'))
    print('glyphs', ''.join(keys), 'clean', ''.join(k for k in keys if best[k][0][0] == 2))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
