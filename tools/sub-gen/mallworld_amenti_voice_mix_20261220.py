"""MALLWORLD: Amenti · voice placement + final loop mix (2026-12-20).

Vic's voice memo (3:44, 16 kHz AAC) has 11 sections, one per part of the loop, with 2-3 s pauses between them.
Section times were found from the memo (silence gaps + a rough offline transcript). Each section is placed where
its bumps play in the 330 s loop (33 bumps, 10 s per bump+slide), starting 1 s into its slot (2 s for the first,
after the title fade-in). Nothing is sped up, slowed down or reversed.

Level (Vic, Dec 20, 6:50 AM: subliminal = reduced to just below normal human perception): the voice sits 31 dB under
the bed, as in A New Door ("voice ~-31 dB under the bed"): about -53 LUFS of speech under a -22 LUFS bed.
(The first mix put the voice at -31 LUFS, only 9 dB under; Vic heard it at normal volume.)
Vic, 6:56 AM: "This is good. Reduce my volume by 50% of current" -> half the amplitude (-6 dB): -59 LUFS, 37 dB under.
The bed is the circular 330 s 963 Hz + 4 Hz binaural bed (mall_world_bed_20261219.py ... 330); it only gets a fixed
gain, so the loop seam stays clean. The voice never crosses the seam.

Usage: python3 mallworld_amenti_voice_mix_20261220.py <voice.m4a> <bed330.wav> <outdir> [voice_db=-59]
Writes: mallworld-amenti-voice-placed-20261220.wav, mallworld-amenti-loop-audio-20261220.{wav,flac,m4a}
        and mallworld-amenti-voicecheck-20261220.m4a (voice raised to bed level, for checking only).
"""
import os, subprocess, sys, json, re
import numpy as np

SR = 48000
LOOP = 330.0
# (name, speech start s, speech end s in Vic's memo, slot start s in the loop)
SECTIONS = [
    ('arrival',        2.30,  13.68,   0.0),
    ('crossing',      16.11,  37.09,  20.0),
    ('doors',         39.67,  56.36,  60.0),
    ('you-are-here',  59.48,  86.05,  80.0),
    ('telepath',      89.04, 108.16, 110.0),
    ('library',      110.41, 118.18, 150.0),
    ('cineplex',     120.37, 150.14, 170.0),
    ('arena',        152.51, 162.24, 230.0),
    ('festival',     164.93, 188.00, 250.0),
    ('hall',         190.36, 208.94, 280.0),
    ('home',         211.22, 221.47, 310.0),
]
PRE, POST = 0.25, 0.45      # keep a breath before and the tail after each section
FADE = 0.05


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


def read_wav_f32(path, ch):
    raw = run_bytes(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'])
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()


def run_bytes(cmd):
    return subprocess.run(cmd, check=True, capture_output=True).stdout


def write_wav(path, x):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(x.shape[1]), '-i', '-',
                          '-c:a', 'pcm_s24le', path], stdin=subprocess.PIPE)
    p.communicate(x.astype(np.float32).tobytes())
    assert p.returncode == 0


def lufs(path):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    s = out[out.rfind('Summary'):]
    i = float(re.search(r'I:\s+(-?[0-9.]+) LUFS', s).group(1))
    pk = re.search(r'Peak:\s+(-?[0-9.inf]+) dBFS', s)
    return i, (float(pk.group(1)) if pk else None)


def main():
    voice_in, bed_in, out = sys.argv[1], sys.argv[2], sys.argv[3]
    vdb = float(sys.argv[4]) if len(sys.argv) > 4 else -59.0
    os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, '_voice_proc.wav')
    # gentle clean-up: rumble cut, light compression; the memo is 16 kHz so the top is already soft
    run(['ffmpeg', '-v', 'error', '-y', '-i', voice_in, '-ac', '1', '-af',
         'aresample=48000:resampler=soxr,highpass=f=90,lowpass=f=7600,'
         'acompressor=threshold=-30dB:ratio=2.5:attack=15:release=250:makeup=2', '-c:a', 'pcm_s24le', tmp])
    v = read_wav_f32(tmp, 1)[:, 0]
    # place the sections on a silent 330 s voice track
    track = np.zeros(int(LOOP * SR), np.float32)
    report = []
    prev_end = 0.0
    for i, (name, s, e, slot) in enumerate(SECTIONS):
        a, b = int((s - PRE) * SR), int((e + POST) * SR)
        seg = v[a:b].copy()
        f = int(FADE * SR)
        seg[:f] *= np.linspace(0, 1, f, dtype=np.float32); seg[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
        speech_at = slot + (2.0 if i == 0 else 1.0)
        start = speech_at - PRE
        assert start >= prev_end, (name, start, prev_end)
        end = start + len(seg) / SR
        nxt = SECTIONS[i + 1][3] if i + 1 < len(SECTIONS) else LOOP - 3.0   # keep 3 s clear before the seam
        assert end <= nxt, (name, end, nxt)
        track[int(start * SR):int(start * SR) + len(seg)] += seg
        report.append((name, speech_at, speech_at + (e - s), slot, nxt))
        prev_end = end
    vt = os.path.join(out, '_voice_track_unleveled.wav')
    write_wav(vt, track[:, None])
    vi, _ = lufs(vt)                       # gated loudness ~ the loudness of the speech itself
    gain = 10 ** ((vdb - vi) / 20)
    bi, _ = lufs(bed_in)
    bgain = 10 ** ((-22.0 - bi) / 20)
    bed = read_wav_f32(bed_in, 2) * bgain
    n = min(len(bed), len(track))
    assert abs(len(bed) - LOOP * SR) < 2, len(bed)
    voice = (track[:n] * gain)[:, None]
    mix = bed[:n] + voice
    pk = float(np.abs(mix).max())
    names = {}
    for tag, arr in (('voice-placed', np.repeat(voice, 2, axis=1)), ('loop-audio', mix)):
        p = os.path.join(out, f'mallworld-amenti-{tag}-20261220.wav'); write_wav(p, arr); names[tag] = p
    base = names['loop-audio']
    run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-c:a', 'flac', '-compression_level', '8', base[:-4] + '.flac'])
    run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-c:a', 'aac', '-b:a', '192k', base[:-4] + '.m4a'])
    # check copy: voice raised to the bed's level so Vic can hear placement and clean-up (not for release)
    chk = bed[:n] + voice * 10 ** (31 / 20)
    pc = os.path.join(out, '_voicecheck.wav'); write_wav(pc, chk / max(1.0, float(np.abs(chk).max()) / 0.89))
    run(['ffmpeg', '-v', 'error', '-y', '-i', pc, '-c:a', 'aac', '-b:a', '160k', os.path.join(out, 'mallworld-amenti-voicecheck-20261220.m4a')])
    mi, mp = lufs(base)
    print(json.dumps({'voice_memo_lufs_after_cleanup': round(vi, 1), 'voice_gain_db': round(20 * np.log10(gain), 1),
                      'voice_target_lufs': vdb, 'bed_lufs_before': round(bi, 1), 'mix_lufs': round(mi, 1),
                      'mix_peak_dbfs': round(20 * np.log10(pk), 1), 'ebur128_peak': mp,
                      'seam_jump': float(np.abs(mix[0] - mix[-1]).max()),
                      'typical_step_p99': float(np.percentile(np.abs(np.diff(mix[:, 0])), 99))}, indent=1))
    for name, a, b, slot, nxt in report:
        print(f'{name:13s} slot {slot:5.0f}s  voice {a:6.1f}-{b:6.1f}s  (slot ends {nxt:5.0f}s)')


if __name__ == '__main__':
    main()
