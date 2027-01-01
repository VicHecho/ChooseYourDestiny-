# The Zodiac · Capricorn bed from A Strange World score cue 01 (Vic picked it Jan 1, 2027: "I love option 5").
# Cue 01 is 50 s and falls silent by ~47 s, shorter than an episode. This plays it through its nine-bar build
# (9.882-35.294 s, ends on E7b9) and then the build again from bar 1 (A minor: dominant back to tonic), then the
# held final chord. REPEATS = extra passes of the build (2 = about 100 s, enough for a long episode).
# 0.3 s equal-power crossfade on each bar-line seam. Same loudness as the cue.
# Usage: python3 cap_bed_sw_cue01_20270101.py <out.m4a>
import sys, subprocess, numpy as np
SRC = 'strange-world/music/strange-world-score-cue01-20261220.mp3'
SR = 48000; A, B, F = 35.294, 9.882, 0.3; REPEATS = 2
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
x = np.frombuffer(r, '<f4').reshape(-1, 2).astype(np.float64)
i1, j0, f = int((A - F / 2) * SR), int((B - F / 2) * SR), int(F * SR)
t = np.linspace(0, np.pi / 2, f)[:, None]
build = x[j0 + f:i1]                                   # one pass of the build, between the two seams
seam = x[i1:i1 + f] * np.cos(t) + x[j0:j0 + f] * np.sin(t)
y = np.concatenate([x[:i1]] + [seam, build] * (REPEATS - 1) + [seam, x[j0 + f:]])
tmp = sys.argv[1] + '.wav'
import wave
w = wave.open(tmp, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', sys.argv[1]], check=True)
import os; os.remove(tmp)
print(sys.argv[1], round(len(y) / SR, 2), 's')
