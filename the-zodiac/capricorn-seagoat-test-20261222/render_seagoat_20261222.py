# Render the sprite-stacked sea-goat: rotate each slice about its centre, squash for camera
# pitch, lift 1 art px per slice, outline the finished stack once, scale up nearest.
# Usage: python3 render_seagoat_20261222.py <vol.npy> sheet <out.png>
#        python3 render_seagoat_20261222.py <vol.npy> frames <out_dir> <n_frames> <scale>
import sys, math
import numpy as np, cv2
SQUASH, SPACING = 0.72, 1.0
OUTLINE = (6, 10, 14)

def render(vol, turn):
    H, L, W, _ = vol.shape
    diag = int(math.ceil(math.hypot(W, L))) + 2
    bw, bh0 = diag, int(math.ceil(diag * SQUASH)) + 2
    bh = bh0 + int(math.ceil(H * SPACING)) + 2
    buf = np.zeros((bh, bw, 4), np.uint8)
    cxs, cys = (W - 1) * 0.5, (L - 1) * 0.5
    ox, oy = (bw - 1) * 0.5, (bh0 - 1) * 0.5
    u, w = np.meshgrid(np.arange(bw, dtype=np.float32), np.arange(bh0, dtype=np.float32))
    rx, ry = u - ox, (w - oy) / SQUASH
    c, s = math.cos(turn), math.sin(turn)
    mapx = (c * rx + s * ry + cxs).astype(np.float32)
    mapy = (-s * rx + c * ry + cys).astype(np.float32)
    top = bh - bh0
    for z in range(H):
        sl = vol[z]
        if not sl[..., 3].any():
            continue
        out = cv2.remap(sl, mapx, mapy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        y0 = top - int(round(z * SPACING))
        m = out[..., 3] > 0
        buf[y0:y0 + bh0][m] = out[m]
    a = buf[..., 3] > 0
    grown = cv2.dilate(a.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    edge = grown & ~a
    buf[edge] = (*OUTLINE, 255)
    return buf

if __name__ == '__main__':
    vol = np.load(sys.argv[1]); mode = sys.argv[2]
    if mode == 'sheet':
        tiles = [render(vol, math.radians(a)) for a in range(0, 360, 45)]
        h, w = tiles[0].shape[:2]
        sheet = np.zeros((h * 2, w * 4, 4), np.uint8); sheet[..., :3] = (5, 9, 11); sheet[..., 3] = 255
        for i, t in enumerate(tiles):
            y, x = (i // 4) * h, (i % 4) * w
            m = t[..., 3] > 0
            sheet[y:y + h, x:x + w][m] = t[m]
        big = cv2.resize(sheet, None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
        cv2.imwrite(sys.argv[3], cv2.cvtColor(big, cv2.COLOR_RGBA2BGRA))
        print(sheet.shape)
    else:
        import os
        out, n, sc = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
        os.makedirs(out, exist_ok=True)
        for i in range(n):
            t = render(vol, 2 * math.pi * i / n)
            big = cv2.resize(t, None, fx=sc, fy=sc, interpolation=cv2.INTER_NEAREST)
            cv2.imwrite('%s/f%04d.png' % (out, i), cv2.cvtColor(big, cv2.COLOR_RGBA2BGRA))
        print(big.shape)
