"""Draw a labeled log-frequency spectrogram of a WAV file (2026-12-20).
Usage: python3 spectrogram_20261220.py IN.wav OUT.png [mark_seconds ...]
"""
import sys, wave
import numpy as np
from PIL import Image, ImageDraw

w = wave.open(sys.argv[1]); sr = w.getframerate(); ch = w.getnchannels()
x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float).reshape(-1, ch).mean(axis=1) / 32768.0
marks = [float(a) for a in sys.argv[3:]]
NF, HOP, W, H = 8192, 1024, 1400, 520
ML, MB, MT = 70, 34, 10
frames = 1 + (len(x) - NF) // HOP
win = np.hanning(NF)
S = np.empty((NF // 2 + 1, frames), dtype=np.float32)
for i in range(frames):
    S[:, i] = np.abs(np.fft.rfft(x[i * HOP:i * HOP + NF] * win)) / (NF / 4)
f = np.fft.rfftfreq(NF, 1 / sr)
FLO, FHI = 30.0, 12000.0
ys = np.geomspace(FHI, FLO, H)                                   # top row = highest frequency
edges = np.geomspace(FHI * 1.01, FLO * 0.99, H + 1)
img = np.zeros((H, frames), dtype=np.float32)
for r in range(H):
    m = (f <= edges[r]) & (f > edges[r + 1])
    img[r] = S[m].max(axis=0) if m.any() else np.array([np.interp(ys[r], f, S[:, c]) for c in range(frames)])
db = 20 * np.log10(img + 1e-9)
db = np.clip((db + 100) / 80, 0, 1)                              # -100 dB .. -20 dB
cols = np.array([[0, 0, 4], [40, 11, 84], [101, 21, 110], [159, 42, 99], [212, 72, 66], [245, 125, 21], [250, 193, 39], [252, 255, 164]], dtype=float)
pos = np.linspace(0, 1, len(cols))
rgb = np.stack([np.interp(db, pos, cols[:, k]) for k in range(3)], axis=-1).astype(np.uint8)
pic = Image.fromarray(rgb).resize((W, H), Image.BILINEAR)
out = Image.new('RGB', (W + ML + 16, H + MB + MT), (16, 16, 20)); out.paste(pic, (ML, MT))
d = ImageDraw.Draw(out)
dur = len(x) / sr
for hz_ in (40, 55, 110, 220, 440, 880, 1760, 3520, 7040):
    y = MT + int(np.interp(np.log(hz_), np.log(ys[::-1]), np.arange(H)[::-1]))
    d.line([(ML - 5, y), (ML, y)], fill=(200, 200, 200)); d.text((6, y - 6), '%d Hz' % hz_, fill=(220, 220, 220))
for sec in range(0, int(dur) + 1, 5):
    xx = ML + int(sec / dur * W)
    d.line([(xx, MT + H), (xx, MT + H + 5)], fill=(200, 200, 200)); d.text((xx - 8, MT + H + 9), '%ds' % sec, fill=(220, 220, 220))
for m_ in marks:
    xx = ML + int(m_ / dur * W)
    d.line([(xx, MT), (xx, MT + H)], fill=(120, 220, 255))
out.save(sys.argv[2])
print('wrote', sys.argv[2], out.size)
