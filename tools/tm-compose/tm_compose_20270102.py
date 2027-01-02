# Composes new background tunes from Vic's two Tera Mangala packs (Vic, Jan 2, 2027: "We have two Tera mandala
# folders and their purpose is to compose new tunes for bgm and other files").
# Packs (licensed royalty-free, commercial use; kept on the Mac mini in Downloads, never in this repo):
#   "($22) Solfeggio Frequencies Vol. 4 - 10 Hours of music" and "($11) 365 Solfeggio Frequencies Samples".
# Each tune stays in one solfeggio frequency: pads and drones from the pack, a melody built from single mallet or
# bell hits tuned to a major-pentatonic scale on that frequency, an optional counter-line, a soft heartbeat pulse,
# an optional choir or Om texture, reverb and a dotted-eighth echo.
# Usage: python3 tm_compose_20270102.py <samples dir> <out dir> [piece id ...] [--bars N]
import sys, os, json, subprocess
import numpy as np
from scipy.signal import fftconvolve

SR = 48000
PENTA = [1, 9/8, 5/4, 3/2, 5/3]            # major pentatonic on the tonic

def ratio(deg):
    o, d = divmod(deg, 5)
    return PENTA[d] * (2.0 ** o)

def load(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, '<f4').reshape(-1, 2).astype(np.float64)

def rms(x):
    return float(np.sqrt(np.mean(x ** 2)) + 1e-12)

def fade(x, fin=0.0, fout=0.0):
    x = x.copy(); n = len(x)
    a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None] ** 2
    if b: x[n - b:] *= np.linspace(1, 0, b)[:, None] ** 2
    return x

def excerpt(x, start, dur, xf=3.0):
    """dur seconds of x from start; loops with an xf-second crossfade if x is too short."""
    need = int(dur * SR); s = int(start * SR) % max(1, len(x) - SR)
    out = x[s:s + need]
    while len(out) < need:
        k = int(xf * SR); seg = x[int(5 * SR):]
        head, tail = out[:-k], out[-k:]
        w = np.linspace(0, 1, k)[:, None]
        out = np.concatenate([head, tail * (1 - w) + seg[:k] * w, seg[k:]])
    return out[:need]

def strikes(x, tonic):
    """Single hits from a mallet/bell phrase: the onsets with the longest clear tail, at the tonic's pitch class."""
    m = x.mean(1); hop = 240
    e = np.sqrt(np.convolve(m ** 2, np.ones(hop) / hop, 'same'))[::hop]
    d = np.diff(e, prepend=e[0]); th = np.percentile(d, 99.3)
    on, last = [], -10 ** 9
    for i, v in enumerate(d):
        if v > th and (i - last) * hop / SR > 0.18:
            on.append(i * hop); last = i
    on.append(len(m))
    cands = []
    for a, b in zip(on[:-1], on[1:]):
        seg = m[a:a + int(0.3 * SR)]
        if len(seg) < 4096: continue
        S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))); fr = np.fft.rfftfreq(len(seg), 1 / SR)
        k = (fr > 100) & (fr < 6000); p = fr[k][np.argmax(S[k])]
        cents = 1200 * np.log2(p / tonic); off = abs(((cents + 600) % 1200) - 600)
        if off < 40: cands.append((b - a, a, b, float(np.abs(seg).max())))
    cands.sort(reverse=True)
    out = []
    for gap, a, b, pk in cands[:3]:
        a0 = max(0, a - int(0.004 * SR)); b0 = min(b - int(0.01 * SR), a0 + int(3.0 * SR))
        s = fade(x[a0:b0], 0.003, min(0.4, (b0 - a0) / SR * 0.5))
        out.append(s / (np.abs(s).max() + 1e-9))
    return out

def shift(x, r):
    """Pitch by resampling (ratio r > 1 is higher and shorter)."""
    n = int(len(x) / r); t = np.arange(n) * r
    return np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)

def pan(x, p):
    l, r = np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)
    return x * np.array([l, r]) * np.sqrt(2)

def place(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    x = x[:len(buf) - i]; buf[i:i + len(x)] += x * g

def reverb_ir(rt=2.8, seed=7):
    rng = np.random.default_rng(seed); n = int(rt * SR); t = np.arange(n) / SR
    env = np.exp(-6.91 * t / rt)
    ir = rng.standard_normal((n, 2)) * env[:, None]
    for c in (0, 1):                       # one-pole lowpass for a warmer tail
        y = np.zeros(n); a = 0.55; prev = 0.0
        for i in range(0, n):
            prev = a * prev + (1 - a) * ir[i, c]; y[i] = prev
        ir[:, c] = y
    ir[:int(0.012 * SR)] = 0               # pre-delay
    return ir / np.sqrt(np.sum(ir ** 2))

IR = None
def reverb(x, wet=0.3):
    global IR
    if IR is None: IR = reverb_ir()
    w = np.stack([fftconvolve(x[:, c], IR[:, c])[:len(x)] for c in (0, 1)], 1)
    return x * (1 - wet) + w * wet * 1.4

def echo(x, beat, fb=0.33, n=4):
    out = x.copy(); dt = int(0.75 * beat * SR)
    for k in range(1, n + 1):
        sh = np.zeros_like(x); sh[dt * k:] = x[:len(x) - dt * k] if dt * k < len(x) else 0
        sh = sh[:, ::-1] if k % 2 else sh       # ping-pong
        out += sh * (fb ** k)
    return out

def heartbeat(freq, beat_times, dur):
    buf = np.zeros((int(dur * SR), 2))
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = freq * (1 + 0.25 * np.exp(-t / 0.03))                 # small pitch drop on the attack
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = (np.sin(ph) + 0.25 * np.sin(2 * ph)) * np.exp(-t / 0.22) * (1 - np.exp(-t / 0.004))
    hit = np.stack([body, body], 1)
    for bt in beat_times:
        place(buf, hit, bt, 1.0); place(buf, hit, bt + 0.24, 0.55)   # lub-dub
    return buf

# ---- the four demo pieces --------------------------------------------------------------------------------
MOTIF_A  = [(0, 0, 1.0), (1, 2, .8), (1.5, 3, .7), (2, 4, .9), (3, 3, .7), (4, 2, .8), (5, 1, .7), (5.5, 2, .6), (6, 0, .9)]
MOTIF_A2 = [(0, 0, 1.0), (1, 2, .8), (1.5, 3, .7), (2, 5, .9), (3, 4, .7), (4, 3, .8), (5, 2, .7), (6, 3, .9)]
MOTIF_A3 = [(0, 2, .9), (1, 1, .7), (1.5, 0, .7), (2, -2, .9), (3, -1, .7), (4, 0, 1.0)]
MOTIF_B  = [(0, 5, .8), (1.5, 7, .7), (2, 6, .7), (3, 5, .8), (4, 4, .7), (5.5, 5, .6), (6, 3, .8)]
COUNTER  = [(0, 0, .9), (2, -2, .8), (4, -1, .8), (6, 0, .9)]

PIECES = {
    'dn-852-inner-knowing': dict(title='Inner Knowing (852 Hz)', tonic=852, bpm=72,
        pad='301_852Hz_Choir_Pad', pad_start=40, pad2='292_852Hz_Ambient_Piano_Drone', pad2_start=20,
        mel='306_852Hz_Glass1_Bell', mel_oct=-1, ctr='308_852Hz_Glass3_Bell', ctr_oct=-2,
        tex='312_852Hz_Humming_Om_Mantra', tex_start=300, pulse=852 / 8),
    'dn-528-prism': dict(title='Prism (528 Hz)', tonic=528, bpm=76,
        pad='188_528Hz_Endless_Pad', pad_start=60, pad2='206_528Hz_Rev_Strings', pad2_start=5,
        mel='186_528Hz_Celesta_Bell', mel_oct=0, mel_gain=1.7, ctr='203_528Hz_Pluck_Bell', ctr_oct=-1,
        tex=None, pulse=528 / 4),
    'dn-639-signal': dict(title='Signal (639 Hz)', tonic=639, bpm=84,
        pad='226_639Hz_Ethereal_Pad', pad_start=30, pad2=None,
        mel='231_639Hz_Kalimba', mel_oct=0, ctr='235_639Hz_Marimba', ctr_oct=-1,
        extra='253_639Hz_Vibraphone', tex=None, pulse=639 / 8),
    'dn-963-crown': dict(title='Crown (963 Hz)', tonic=963, bpm=70,
        pad='336_963Hz_Grand_Pad', pad_start=40, pad2='347_963Hz_Piccolo_Flute_Drone', pad2_start=60,
        mel='358_963Hz_Star_Bell', mel_oct=-1, ctr=None,
        tex='333_963Hz_Fantasia_Choir', tex_start=90, pulse=963 / 8),
}

def melody_line(buf, hits, motifs, t0, beat, oct_, gain, pan_pos, tonic_oct_shift=0):
    t = t0; k = 0
    for mot in motifs:
        for pos, deg, vel in mot:
            h = hits[k % len(hits)]; k += 1
            note = shift(h, ratio(deg) * 2.0 ** (oct_ + tonic_oct_shift))
            place(buf, pan(note, pan_pos + 0.15 * np.sin(k)), t + pos * beat, gain * vel)
        t += 8 * beat

def compose(src, pid, bars=18):
    P = PIECES[pid]; beat = 60.0 / P['bpm']; bar = 4 * beat; D = bars * bar + 3.0
    L = lambda n: load(os.path.join(src, n + '.mp3'))
    out = {}
    # pads
    pad = excerpt(L(P['pad']), P['pad_start'], D); pad = pad / rms(pad) * 0.085
    pad = fade(pad, 5.0, 6.0)
    if P.get('pad2'):
        p2 = excerpt(L(P['pad2']), P['pad2_start'], D); p2 = p2 / rms(p2) * 0.035
        env = np.ones(len(p2)); a = int(2 * bar * SR); env[:a] = np.linspace(0, 1, a)
        pad += fade(p2 * env[:, None], 0, 6.0)
    out['pads'] = pad
    # melody (bars 2-9: A A2 A A3), (bars 10-15: B B A3 at +octave variation), last note bar 16
    hits = strikes(L(P['mel']), P['tonic'])
    mel = np.zeros((int(D * SR), 2))
    melody_line(mel, hits, [MOTIF_A, MOTIF_A2, MOTIF_A, MOTIF_A3], 2 * bar, beat, P['mel_oct'], 0.34 * P.get('mel_gain', 1), -0.25)
    melody_line(mel, hits, [MOTIF_B, MOTIF_B, MOTIF_A2], 10 * bar, beat, P['mel_oct'], 0.28 * P.get('mel_gain', 1), 0.2)
    place(mel, pan(shift(hits[0], 2.0 ** P['mel_oct']), 0), 16 * bar, 0.25)
    mel = reverb(echo(mel, beat), 0.32)
    out['melody'] = mel
    # counter-line in B
    if P.get('ctr'):
        ch = strikes(L(P['ctr']), P['tonic'])
        ctr = np.zeros_like(mel)
        melody_line(ctr, ch, [COUNTER] * 3, 10 * bar, beat, P['ctr_oct'], 0.16, 0.45)
        out['counter'] = reverb(ctr, 0.35)
    if P.get('extra'):
        eh = strikes(L(P['extra']), P['tonic'])
        ex = np.zeros_like(mel)
        melody_line(ex, eh, [[(0, 0, .8), (4, 3, .7)]] * 4, 6 * bar, beat, 0, 0.26, -0.5)
        out['extra'] = reverb(ex, 0.4)
    # heartbeat pulse bars 6-15
    hb = heartbeat(P['pulse'], [b * bar + q * 2 * beat for b in range(6, 16) for q in (0, 1)], D)
    out['pulse'] = reverb(hb, 0.12) * 0.35
    # texture bars 10-17
    if P.get('tex'):
        tx = excerpt(L(P['tex']), P['tex_start'], 8 * bar); tx = tx / rms(tx) * 0.06
        tx = fade(tx, 4 * beat, 6.0)
        t = np.zeros_like(mel); place(t, tx, 10 * bar); out['texture'] = t
    mix = sum(out.values())
    mix = fade(mix[:int(D * SR)], 0.0, 4.0)
    return mix, P, D

def write(mix, path):
    tmp = path + '.f32'
    (mix.astype('<f4')).tofile(tmp)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp,
                    '-af', 'highpass=f=30,loudnorm=I=-16:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', path],
                   check=True)
    os.remove(tmp)

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    ids = [a for a in sys.argv[3:] if not a.startswith('--')] or list(PIECES)
    os.makedirs(dst, exist_ok=True)
    for pid in ids:
        mix, P, D = compose(src, pid)
        path = os.path.join(dst, '%s-demo-20270102.m4a' % pid)
        write(mix, path)
        print(json.dumps({'piece': pid, 'title': P['title'], 'seconds': round(D, 1), 'file': path}))
