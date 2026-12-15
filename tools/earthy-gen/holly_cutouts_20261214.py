# Colour cutouts of the holly plates, made in code from the real plates (no AI). 2026-12-14
# Sargent, Silva of North America I (1891, drawn by C. E. Faxon): Ilex opaca (Tab. XLV), I. cassine (XLVI), I. vomitoria (XLVIII)
# Thomé, Flora von Deutschland (1885), pl. 330: Ilex aquifolium (already coloured; background removed only).
import cv2, numpy as np
A = '/home/claude/chooseyourdestiny-/earthy-provisions/plants/holly/art/'
BERRIES = {'op': [[500, 210, 22], [384, 338, 24], [607, 253, 25], [429, 210, 24], [526, 498, 26], [336, 276, 25], [384, 270, 23], [636, 436, 19]], 'vo': [[537, 682, 17], [586, 389, 20], [682, 365, 15], [495, 674, 18], [720, 475, 16], [672, 455, 16], [568, 608, 20], [610, 461, 19], [706, 518, 16], [664, 556, 19], [716, 426, 18], [475, 499, 19], [509, 530, 19], [339, 326, 19], [713, 380, 18], [431, 296, 22], [355, 418, 19], [430, 332, 15], [240, 314, 18], [289, 332, 22], [581, 529, 21]], 'ca': [[771, 1110, 19], [779, 1023, 19], [855, 987, 17], [773, 1168, 18], [845, 1153, 19], [573, 1012, 20], [654, 1046, 21], [813, 1007, 16], [668, 1013, 21], [612, 913, 19], [610, 1004, 21], [858, 1109, 18]]}

def keep_big(mask, frac):
    n, lab, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    if n <= 1: return mask
    areas = st[1:, cv2.CC_STAT_AREA]; big = areas.max()
    keep = np.zeros(n, bool); keep[1:] = areas >= frac * big
    return keep[lab]

def outside_fill(solid):
    # everything reachable from the border through non-solid pixels is outside
    inv = (~solid).astype(np.uint8)
    h, w = inv.shape
    ff = np.zeros((h + 2, w + 2), np.uint8)
    pad = cv2.copyMakeBorder(inv, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1)
    ff2 = np.zeros((h + 4, w + 4), np.uint8)
    cv2.floodFill(pad, ff2, (0, 0), 2)
    return pad[1:-1, 1:-1] == 2

def silva(src, box, leaf, berry, out, close=9, frac=0.15):
    im = cv2.imread(A + src)
    H, W = im.shape[:2]
    x0, y0, x1, y1 = [int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]
    g = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg = cv2.medianBlur(g.astype(np.uint8), 61).astype(np.float32) + 1
    norm = np.clip(g / bg * 250, 0, 255)
    ink = norm < 205
    solid = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((close, close), np.uint8)) > 0
    mask = ~outside_fill(solid)
    mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    mask = keep_big(mask, frac)
    # berries: circles found with a Hough pass gated on stipple shading, then checked by eye
    # (non-berry hits on flowers and stem nodes dropped, two missed berries added). Crop pixel coords.
    bmask = np.zeros(mask.shape, np.uint8)
    for x, y, r in BERRIES[out[6:8]]:
        cv2.circle(bmask, (x, y), r + 2, 1, -1)
    mask = mask | (bmask > 0)
    nb = len(BERRIES[out[6:8]])
    col = np.zeros(mask.shape + (3,), np.float32); col[:] = leaf
    col[bmask > 0] = berry
    shade = (norm / 255.0)[..., None]
    rgb = np.clip(col * (0.25 + 0.75 * shade), 0, 255)
    alpha = cv2.GaussianBlur(mask.astype(np.float32), (3, 3), 0) * 255
    outimg = np.dstack([rgb[..., ::-1], alpha]).astype(np.uint8)  # BGRA
    ys, xs = np.where(mask)
    outimg = outimg[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(A + out, outimg)
    print(out, outimg.shape, 'berries', nb, 'fill', round(mask.mean(), 3))

def thome(src, box, out, frac=0.5):
    im = cv2.imread(A + src)
    H, W = im.shape[:2]
    x0, y0, x1, y1 = [int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]
    c = im[y0:y1, x0:x1].astype(np.float32)
    lab = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2LAB).astype(np.float32)
    paper = np.median(np.concatenate([lab[:20].reshape(-1, 3), lab[-20:].reshape(-1, 3), lab[:, :20].reshape(-1, 3), lab[:, -20:].reshape(-1, 3)]), 0)
    # the paper is stained and uneven: flood from the border with a floating tolerance
    sm = cv2.GaussianBlur(im[y0:y1, x0:x1], (5, 5), 0)
    h, w = sm.shape[:2]
    ff = np.zeros((h + 2, w + 2), np.uint8)
    for sx, sy in [(2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2), (w // 2, h - 3), (2, h // 2), (w - 3, h // 2)]:
        if ff[sy + 1, sx + 1] == 0:
            cv2.floodFill(sm, ff, (sx, sy), 0, (5, 5, 5), (5, 5, 5), 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    outside = ff[1:-1, 1:-1] > 0
    mask = ~outside
    # paper showing through gaps between leaves: enclosed regions close to the paper colour
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
    paper = np.median(lab[outside], 0)
    near = (np.sqrt(((lab - paper) ** 2).sum(-1)) < 9) & mask
    k, lb, st, _ = cv2.connectedComponentsWithStats(near.astype(np.uint8), 4)
    for i in range(1, k):
        if st[i, cv2.CC_STAT_AREA] > 1500: mask[lb == i] = False
    mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    mask = keep_big(mask, frac)
    alpha = cv2.GaussianBlur(mask.astype(np.float32), (3, 3), 0) * 255
    outimg = np.dstack([c, alpha]).astype(np.uint8)
    ys, xs = np.where(mask)
    outimg = outimg[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(A + out, outimg)
    print(out, outimg.shape, 'fill', round(mask.mean(), 3))

if __name__ == '__main__':
    # leaf / berry colours from botanical descriptions: opaca dull olive-green leaves, scarlet drupes;
    # vomitoria glossy dark green leaves, translucent scarlet drupes; cassine dark green leaves, dull red drupes
    silva('sargent-silva-ilex-opaca-1891-20261214.jpg', (0.19, 0.43, 0.77, 0.72), (96, 128, 74), (214, 38, 30), 'holly-op-cutout-20261214.png')
    silva('sargent-silva-ilex-vomitoria-1891-20261214.jpg', (0.21, 0.355, 0.74, 0.70), (78, 130, 70), (226, 46, 36), 'holly-vo-cutout-20261214.png')
    silva('sargent-silva-ilex-cassine-1891-20261214.jpg', (0.14, 0.12, 0.83, 0.72), (82, 122, 76), (196, 48, 40), 'holly-ca-cutout-20261214.png')
    thome('thome-ilex-aquifolium-1885-20261214.jpg', (0.0, 0.0, 1.0, 0.88), 'holly-aq-cutout-20261214.png')
