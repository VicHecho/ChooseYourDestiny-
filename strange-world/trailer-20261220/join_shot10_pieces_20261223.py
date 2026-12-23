# join_shot10_pieces_20261223.py: join the pieces from render_shot10_fix_20261223.sh into one shot 10 video.   2026-12-23
# Each piece-NNN.mp4 starts at frame NNN. A frame vork refused (listed in skipped.txt, or simply missing) is filled with
# the frame before it. Output: 1280x720 (or the pieces' size), 24 fps, H.264, the same as the other renders.
# Usage: python3 join_shot10_pieces_20261223.py PIECES_DIR LAST_FRAME OUT.mp4
import glob, os, re, subprocess, sys
import cv2

src, last, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
frames = {}
for p in sorted(glob.glob(os.path.join(src, 'piece-*.mp4'))):
    k = int(re.search(r'piece-(\d+)\.mp4$', p).group(1))
    cap = cv2.VideoCapture(p)
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames[k] = fr; k += 1
assert 0 in frames, 'no frame 0'
h, w = frames[0].shape[:2]
filled = [i for i in range(last + 1) if i not in frames]
tmp = out[:-4] + '.tmp.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', '24', '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
prev = None
for i in range(last + 1):
    fr = frames.get(i, prev)
    enc.stdin.write(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).tobytes()); prev = fr
enc.stdin.close(); assert enc.wait() == 0
os.replace(tmp, out)
print('wrote', out, last + 1, 'frames; filled with the frame before:', filled or 'none')
