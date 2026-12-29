# Earthy Provisions · Sardonyx run: colour cutouts from real museum photos (no AI). 2026-12-29
# All four are The Metropolitan Museum of Art Open Access photos (public domain, CC0), saved in earthy-provisions/stones/sardonyx/art/:
#   au  Sardonyx cameo portrait of the Emperor Augustus, ca. 41–54 CE, The Met 42.11.30
#   ar  Sardonyx cameo of Aurora driving her chariot, 1st c. BCE–1st c. CE, The Met 26.60.59
#   cp  Sardonyx cameo of a double capricorn with a portrait of Augustus, ca. 27 BCE–14 CE, The Met 29.175.4
#   rs  Sardonyx ring stone, ca. 1st c. CE, The Met 48.12.3 (cropped above the scale bar)
# The photos are on plain grey card, so only the card is removed: a plane fitted to the border colour, keep the biggest piece.
# Usage: python3 tools/earthy-gen/sardonyx_art_20261229.py
import cv2, numpy as np, os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'earthy-provisions', 'stones', 'sardonyx', 'art') + '/'
SRC = {'au': ('sardonyx-met-42-11-30-augustus-20261229.jpg', (0, 0, 1, 1)), 'ar': ('sardonyx-met-26-60-59-aurora-20261229.jpg', (0, 0, 1, 1)),
       'cp': ('sardonyx-met-29-175-4-capricorn-20261229.jpg', (0, 0, 1, 1)), 'rs': ('sardonyx-met-48-12-3-ringstone-20261229.jpg', (0, 0, 1, .7))}
def cutout(src, box, out, thr=16):
    """Fit a smooth plane to the grey card along the border, mark pixels far from it, keep the biggest piece, fill holes."""
    im = cv2.imread(A + src); H, W = im.shape[:2]
    x0, y0, x1, y1 = int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H); c = im[y0:y1, x0:x1]
    h, w = c.shape[:2]; sm = cv2.GaussianBlur(c, (5, 5), 0).astype(np.float32)
    bd = np.zeros((h, w), bool); m = max(8, min(h, w) // 25); bd[:m] = bd[-m:] = True; bd[:, :m] = bd[:, -m:] = True
    yy, xx = np.mgrid[0:h, 0:w]; X = np.stack([xx[bd], yy[bd], np.ones(bd.sum())], 1).astype(np.float32)
    plane = np.zeros_like(sm)
    for ch in range(3):
        coef, *_ = np.linalg.lstsq(X, sm[..., ch][bd], rcond=None); plane[..., ch] = coef[0] * xx + coef[1] * yy + coef[2]
    dist = np.abs(sm - plane).max(2)
    fg = (dist > thr).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, 8); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); fg = (lab == k).astype(np.uint8)
    cs, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); fg = np.zeros_like(fg); cv2.drawContours(fg, cs, -1, 1, -1)
    fg = cv2.erode(fg, np.ones((3, 3), np.uint8))
    a = cv2.GaussianBlur((fg * 255).astype(np.uint8), (3, 3), 0)
    x, y, bw, bh = cv2.boundingRect(fg); p = 12
    rgba = np.dstack([c, a])[max(0, y - p):y + bh + p, max(0, x - p):x + bw + p]
    cv2.imwrite(A + out, rgba); return rgba.shape
for k, (src, box) in SRC.items():
    print(k, cutout(src, box, 'sardonyx-%s-cutout-20261229.png' % k))
