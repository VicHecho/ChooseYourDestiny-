"""Measure a rendered cue: length, level over time, tempo and key (2026-12-20).
Usage: python3 check_cue_20261220.py FILE.wav
"""
import sys, wave
import numpy as np

w = wave.open(sys.argv[1]); sr = w.getframerate(); ch = w.getnchannels()
x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float).reshape(-1, ch) / 32768.0
mono = x.mean(axis=1); n = len(mono)
print('length %.3f s | %d Hz | %d ch | peak %.2f dBFS | L/R correlation %.2f' % (
    n / sr, sr, ch, 20 * np.log10(np.abs(x).max()), np.corrcoef(x[:, 0], x[:, 1])[0, 1]))

print('level per 2.5 s window (dB RMS):')
win = int(2.5 * sr); row = []
for i in range(0, n, win):
    seg = mono[i:i + win]; row.append('%5.1f' % (20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)))
print('  ' + ' '.join(row))
print('  ' + ' '.join('%5.1f' % (i / sr) for i in range(0, n, win)) + '  <- window start (s)')

# level per band over time (dB RMS): sub <80, bass 80-250, low-mid 250-800, mid 800-2500, high 2500-6000, air >6000 Hz
from scipy.signal import butter, sosfilt
BANDS = [('sub', None, 80), ('bass', 80, 250), ('lowmid', 250, 800), ('mid', 800, 2500), ('high', 2500, 6000), ('air', 6000, None)]
def band(sig, lo, hi):
    if lo is None: sos = butter(4, hi, fs=sr, output='sos')
    elif hi is None: sos = butter(4, lo, btype='high', fs=sr, output='sos')
    else: sos = butter(4, [lo, hi], btype='band', fs=sr, output='sos')
    return sosfilt(sos, sig)
print('level per band, 2.5 s windows (dB RMS):')
for name, lo, hi in BANDS:
    b = band(mono, lo, hi)
    print('  %-7s' % name + ' '.join('%5.0f' % (20 * np.log10(np.sqrt(np.mean(b[i:i + win] ** 2)) + 1e-9)) for i in range(0, n, win)))
for name, a, b_ in [('opening 0-9.9', 0, 9.88), ('build 9.9-35.3', 9.88, 35.29), ('chord 35.3-50', 35.29, 50)]:
    seg = mono[int(a * sr):int(b_ * sr)]; tot = np.mean(seg ** 2) + 1e-20
    print('  %-16s share of energy: ' % name + ' | '.join('%s %2.0f%%' % (nm, 100 * np.mean(band(seg, lo, hi) ** 2) / tot) for nm, lo, hi in BANDS))

# tempo: autocorrelation of the onset envelope in the build section
seg = mono[int(10 * sr):int(35 * sr)]
hop = 256; frames = len(seg) // hop
env = np.array([np.sqrt(np.mean(seg[i * hop:(i + 1) * hop] ** 2)) for i in range(frames)])
on = np.maximum(0, np.diff(env)); on -= on.mean()
ac = np.correlate(on, on, 'full')[len(on) - 1:]
fr = sr / hop
cands = []
for bpm in np.arange(60, 181, 0.5):
    lag = 60.0 / bpm * fr
    cands.append((np.interp(lag, np.arange(len(ac)), ac) + np.interp(2 * lag, np.arange(len(ac)), ac), bpm))
cands.sort(reverse=True)
print('tempo (build section): strongest pulse at %.1f BPM, next %.1f and %.1f' % (cands[0][1], cands[1][1], cands[2][1]))

# key: which pitch classes carry the energy
def chroma(seg):
    spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / sr)
    m = (f > 60) & (f < 2500); pc = np.zeros(12)
    midi = 69 + 12 * np.log2(f[m] / 440.0)
    np.add.at(pc, np.round(midi).astype(int) % 12, spec[m])
    return pc / pc.sum()
names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
for name, a, b in [('opening', 0.5, 9.8), ('build', 9.9, 35.2), ('chord', 36.0, 44.0)]:
    pc = chroma(mono[int(a * sr):int(b * sr)]); top = np.argsort(pc)[::-1][:5]
    print('  pitch classes, %-8s %s' % (name + ':', '  '.join('%s %.0f%%' % (names[i], 100 * pc[i]) for i in top)))
print('  last 0.25 s level: %.1f dB RMS (should be near silence)' % (20 * np.log10(np.sqrt(np.mean(mono[-int(0.25 * sr):] ** 2)) + 1e-9)))
