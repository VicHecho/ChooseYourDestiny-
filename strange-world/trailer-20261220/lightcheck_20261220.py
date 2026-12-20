#!/usr/bin/env python3
"""A Strange World trailer: measure the faces in the test stills and set the four face lights.   2026-12-20

    python3 lightcheck_20261220.py SCENES_DIR STILLS_DIR GAINS_JSON

For every cut marked with a probe in SCENES_DIR/index.json (one per face light: the Informant's set, the Narrator's set,
the Seeker's close-up light, the Man's close-up light), reads STILLS_DIR/<id>.png, measures the face box and compares it
with the brightness wanted there. Writes the new factors to GAINS_JSON (it starts from what is already in it) and a line per
light to STILLS_DIR/_lightcheck.txt. Exit code 0: every face is within 8 levels of its target. 1: something changed, render
the probes again. 2: nothing to measure. Plain Python 3, nothing to install (the Mac's own python3 has no numpy or PIL).
"""
import json, os, struct, sys, zlib

TOL = 8                                                           # levels of 255


def read_png(path):
    """8-bit RGB or RGBA, non-interlaced: what vork writes. Returns (width, height, channels, bytes)."""
    b = open(path, 'rb').read()
    assert b[:8] == b'\x89PNG\r\n\x1a\n', 'not a PNG'
    i, idat, w = 8, [], None
    while i < len(b):
        n, typ = struct.unpack('>I4s', b[i:i + 8]); data = b[i + 8:i + 8 + n]; i += 12 + n
        if typ == b'IHDR':
            w, h, depth, ctype, _, _, interlace = struct.unpack('>IIBBBBB', data)
            assert depth == 8 and ctype in (2, 6) and interlace == 0, 'unsupported PNG kind'
            ch = 3 if ctype == 2 else 4
        elif typ == b'IDAT':
            idat.append(data)
        elif typ == b'IEND':
            break
    raw = zlib.decompress(b''.join(idat)); stride = w * ch
    out = bytearray(h * stride); prev = bytearray(stride); pos = 0
    for y in range(h):
        f = raw[pos]; line = bytearray(raw[pos + 1:pos + 1 + stride]); pos += 1 + stride
        if f == 1:
            for x in range(ch, stride): line[x] = (line[x] + line[x - ch]) & 255
        elif f == 2:
            for x in range(stride): line[x] = (line[x] + prev[x]) & 255
        elif f == 3:
            for x in range(stride): line[x] = (line[x] + ((line[x - ch] if x >= ch else 0) + prev[x]) // 2) & 255
        elif f == 4:
            for x in range(stride):
                a = line[x - ch] if x >= ch else 0; c = prev[x - ch] if x >= ch else 0; bb = prev[x]
                p = a + bb - c; pa, pb, pc = abs(p - a), abs(p - bb), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else bb if pb <= pc else c)) & 255
        out[y * stride:(y + 1) * stride] = line; prev = line
    return w, h, ch, out


lin = lambda v: (v / 255 / 12.92) if v <= 10.31 else ((v / 255 + 0.055) / 1.055) ** 2.4
srgb = lambda l: 255 * (12.92 * l if l <= 0.0031308 else 1.055 * l ** (1 / 2.4) - 0.055)


def face_level(path, box):
    """Mean brightness in the box (u0, v0, u1, v1 as parts of the frame), averaged in linear light, returned in levels of 255."""
    w, h, ch, px = read_png(path)
    x0, x1 = max(0, int(box[0] * w)), min(w, int(box[2] * w) + 1); y0, y1 = max(0, int(box[1] * h)), min(h, int(box[3] * h) + 1)
    tot = n = 0
    for y in range(y0, y1):
        for x in range(x0, x1):
            k = (y * w + x) * ch; tot += 0.2126 * lin(px[k]) + 0.7152 * lin(px[k + 1]) + 0.0722 * lin(px[k + 2]); n += 1
    return srgb(tot / n) if n else None


def main():
    scenes, stills, gfile = sys.argv[1:4]
    gains = {}
    if os.path.exists(gfile):
        try: gains = json.load(open(gfile))
        except Exception: gains = {}
    rows, changed, measured = [], False, 0
    for i in json.load(open(os.path.join(scenes, 'index.json'))):
        pr = i.get('probe')
        if not pr: continue
        f = os.path.join(stills, i['id'] + '.png'); g = float(gains.get(pr['group'], 1.0))
        if not os.path.exists(f):
            rows.append('%-7s %-3s no still' % (pr['group'], i['id'])); continue
        m = face_level(f, pr['box']); measured += 1
        if abs(m - pr['level']) <= TOL:
            rows.append('%-7s %-3s face %5.1f  target %3d  ok        light x%.2f' % (pr['group'], i['id'], m, pr['level'], g)); continue
        step = min(2.5, max(0.4, lin(pr['level']) / max(lin(m), 1e-5)))   # the face light is most of the light on the face
        ng = min(4.0, max(0.25, g * step))                                  # never more than 4x or less than 1/4 of the planned light
        gains[pr['group']] = round(ng, 3)
        changed = changed or abs(ng - g) > 1e-3
        rows.append('%-7s %-3s face %5.1f  target %3d  changed   light x%.2f -> x%.2f' % (pr['group'], i['id'], m, pr['level'], g, ng))
    json.dump(gains, open(gfile, 'w'), indent=1)
    open(os.path.join(stills, '_lightcheck.txt'), 'a').write('\n'.join(rows) + '\n--\n')
    print('\n'.join(rows))
    sys.exit(2 if not measured else 1 if changed else 0)


if __name__ == '__main__':
    main()
