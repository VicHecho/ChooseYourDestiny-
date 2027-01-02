# Adds background music under finished Daily Numerology videos without re-filming them (Jan 1, 2027).
# The picture is copied as is; the voice track is kept, the music loops under it, dips a little more while the
# voice speaks (sidechain), and fades in 0.6 s and out 2 s. Every track is first levelled to -16 LUFS so the gain means
# the same for each. The voice keeps its own -16 LUFS level; only a peak limiter goes on the mix (no second loudnorm,
# which would push the music up in the long quiet stretches of the Full Day exercise).
# Music must come from music-pool/README-approved-music-20261220.md (Vic's rule). Which track goes under which
# day: daily-numerology/music-rotation-20270101.json (Shorts: the Hack The Matrix-era TikTok tracks; Full Day: our own music).
#
# One file:  python3 dn_add_bgm_20270101.py <in.mp4> <music file> <out.mp4> [gain dB, default -12] [seconds, default whole video]
# A day:     python3 dn_add_bgm_20270101.py --day <repo> <YYYY-MM-DD> <short.mp4> <fullday.mp4>
#            mixes both files in place with that day's tracks (run it once, on freshly built files).
import sys, subprocess, os, json, datetime

def mix(src, music, out, gain=-12.0, seconds=None):
    D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
    if seconds: D = min(D, float(seconds))
    fc = ('[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v1][v2];'
          '[1:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=11,volume=%.1fdB,'
          'afade=t=in:d=0.6,afade=t=out:st=%.2f:d=2[m];'
          '[m][v2]sidechaincompress=threshold=0.02:ratio=3:attack=30:release=500[md];'
          '[v1][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=false[a]') % (gain, max(D - 2, 0))
    tmp = out[:-4] + '.bgm-tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-stream_loop', '-1', '-i', music, '-t', '%.3f' % D,
                    '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-ar', '48000', '-c:a', 'aac',
                    '-b:a', '160k', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    return out

def picks(repo, iso):
    rot = json.load(open(os.path.join(repo, 'daily-numerology', 'music-rotation-20270101.json')))
    k = (datetime.date.fromisoformat(iso) - datetime.date.fromisoformat(rot['start'])).days
    return rot['short'][k % len(rot['short'])], rot['fullday'][k % len(rot['fullday'])], float(rot.get('gain_db', -12))

def day(repo, iso, short, full):
    s_track, f_track, gain = picks(repo, iso)
    mix(short, os.path.join(repo, s_track), short, gain)
    mix(full, os.path.join(repo, f_track), full, gain)
    print('music: short', s_track, '| full day', f_track)
    return s_track, f_track

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--day':
        day(*a[1:5])
    else:
        print(mix(a[0], a[1], a[2], float(a[3]) if len(a) > 3 else -12.0, a[4] if len(a) > 4 else None))
