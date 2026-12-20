# Earthy Provisions · hashish run: colour cutouts from two real, public-domain botanical plates (no AI). 2026-12-20
# O. W. Thomé, Flora von Deutschland, Österreich und der Schweiz (1885), pl. 182, Cannabis sativa (Wikimedia Commons:
#   "Illustration Cannabis sativa0.jpg", 1280 px thumbnail of the scan)
# F. E. Köhler, Köhler's Medizinal-Pflanzen (1887), pl. 26, Cannabis sativa (Commons: "Cannabis sativa - Köhler–s Medizinal-Pflanzen-026.jpg")
# Same method as the English holly cutout (holly_cutouts_20261214.py, thome()): the plates are already coloured, so only
# the paper is removed (flood from the border with a small tolerance, then enclosed paper gaps).
# Usage: python3 tools/earthy-gen/hashish_art_20261220.py
import cv2, numpy as np, os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'earthy-provisions', 'plants', 'hashish', 'art') + '/'


def keep_big(mask, frac):
    n, lab, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    if n <= 1: return mask
    areas = st[1:, cv2.CC_STAT_AREA]; big = areas.max()
    keep = np.zeros(n, bool); keep[1:] = areas >= frac * big
    return keep[lab]


def cutout(src, box, out, frac=0.5, tol=5, gap=200, erode=0):
    im = cv2.imread(A + src)
    H, W = im.shape[:2]
    x0, y0, x1, y1 = [int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]
    c = im[y0:y1, x0:x1].astype(np.float32)
    sm = cv2.GaussianBlur(im[y0:y1, x0:x1], (5, 5), 0)
    h, w = sm.shape[:2]
    ff = np.zeros((h + 2, w + 2), np.uint8)
    for sx, sy in [(2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2), (w // 2, h - 3), (2, h // 2), (w - 3, h // 2)]:
        if ff[sy + 1, sx + 1] == 0:
            cv2.floodFill(sm, ff, (sx, sy), 0, (tol,) * 3, (tol,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    outside = ff[1:-1, 1:-1] > 0
    mask = ~outside
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
    paper = np.median(lab[outside], 0)
    near = (np.sqrt(((lab - paper) ** 2).sum(-1)) < 9) & mask
    k, lb, st, _ = cv2.connectedComponentsWithStats(near.astype(np.uint8), 4)
    for i in range(1, k):
        if st[i, cv2.CC_STAT_AREA] > gap: mask[lb == i] = False
    mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    mask = keep_big(mask, frac)
    if erode:                                   # the small Köhler scan has a pale JPEG fringe along every edge
        mask = cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=erode) > 0
    alpha = cv2.GaussianBlur(mask.astype(np.float32), (3, 3), 0) * 255
    outimg = np.dstack([c, alpha]).astype(np.uint8)
    ys, xs = np.where(mask)
    outimg = outimg[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(A + out, outimg)
    print(out, outimg.shape, 'fill', round(mask.mean(), 3))


if __name__ == '__main__':
    T, K = 'thome-cannabis-sativa-1885-20261220.jpg', 'kohler-cannabis-sativa-1887-20261220.jpg'
    cutout(T, (0.0, 0.0, 1.0, 0.95), 'hashish-th-cutout-20261220.png', frac=0.5)            # the plant (female and male stems)
    cutout(T, (0.0, 0.0, 1.0, 0.95), 'hashish-tf-cutout-20261220.png', frac=0.012)          # the whole sheet: plant + seed and flower details
    cutout(T, (0.76, 0.62, 0.95, 0.85), 'hashish-sd-cutout-20261220.png', frac=0.5)         # fig. 5: the fruit in its bract
    cutout(K, (0.0, 0.0, 1.0, 0.70), 'hashish-ko-cutout-20261220.png', frac=0.2, gap=40, erode=1)   # Köhler: female and male plants
