#!/bin/bash
# Usage: master_cue04_20261220.sh   -> final/strange-world-score-cue04-20261220.{wav,mp3} at -16 LUFS, then every check
set -e; cd "$(dirname "$0")"; mkdir -p out4 final
out=final/strange-world-score-cue04-20261220
python3 -I strange_world_score_cue04_20261220.py out4/c4.wav | grep -E 'wrote|kit |lead|part'
I=$(ffmpeg -hide_banner -nostats -i out4/c4.wav -af ebur128 -f null - 2>&1 | grep -A6 'Summary' | grep 'I:' | grep -oE '\-?[0-9.]+' | head -1)
G=$(python3 -I -c "print('%.2f' % (-16.0 - ($I)))")
ffmpeg -hide_banner -loglevel error -y -i out4/c4.wav -af "volume=${G}dB" -c:a pcm_s16le -ar 48000 $out.wav
ffmpeg -hide_banner -loglevel error -y -i $out.wav -c:a libmp3lame -b:a 320k -id3v2_version 3 -metadata title="A Strange World - Score Cue 04" -metadata artist="Choose Your Destiny" -metadata date="2026" $out.mp3
echo "raw $I LUFS, gain $G dB"
for f in $out.wav $out.mp3; do ffprobe -v error -show_entries format=duration -of default=nw=1 "$f" | tr '\n' ' '; ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | grep -A14 'Summary' | grep -E 'I:|LRA:|Peak:' | tr -s ' ' | tr '\n' ' '; echo; done
python3 -I check_cue_20261220.py $out.wav 33.882 45.176 90.353 | sed -n '2,4p;/tempo/,$p'
python3 -I perc_standout_20261220.py $out.wav out4/c4-hits.json 2.824 45.176 90.353
python3 -I - "$out.wav" <<'PY'
import sys, wave, numpy as np
w=wave.open(sys.argv[1]); x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float).reshape(-1,2)/32768
print('DC L/R %.5f %.5f | full-scale samples %d | largest sample-to-sample jump %.3f | level in the first second %.1f dB RMS' % (x[:,0].mean(), x[:,1].mean(), int((np.abs(x)>=0.999).sum()), np.abs(np.diff(x,axis=0)).max(), 20*np.log10(np.sqrt(np.mean(x[:48000]**2)))))
PY
python3 -I spectrogram_20261220.py $out.wav final/spec04.png 2.824 33.882 45.176 90.353 | tail -1
