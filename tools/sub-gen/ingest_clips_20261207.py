"""Back up Vic's old bump video clips to the renders branch and catalog them on main.
Usage: python3 ingest_clips_20261207.py <clip.mp4> [...]
Copies into /home/claude/clips, appends rows to brand/choose-bumps/clip-catalog-20261207.md,
writes a mid-frame thumbnail to brand/choose-bumps/clip-thumbs/<name>.jpg, then pushes both branches.
"""
import os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CAT = os.path.join(ROOT, 'brand', 'choose-bumps', 'clip-catalog-20261207.md')
TH = os.path.join(ROOT, 'brand', 'choose-bumps', 'clip-thumbs')
LOCAL = '/home/claude/clips'
os.makedirs(TH, exist_ok=True); os.makedirs(LOCAL, exist_ok=True)
if not os.path.exists(CAT):
    open(CAT, 'w').write('# Choose-bump video clips (old subliminal bumps)\nFiles live on the `renders` branch in choose-clips/.\n\n| Clip | Length | Size | Thumb |\n|---|---|---|---|\n')
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, check=True, **k).stdout.strip()
names = []
for up in sys.argv[1:]:
    base = os.path.basename(up); name = base.split('-', 1)[1] if '-' in base[:9] else base
    dst = os.path.join(LOCAL, name); subprocess.run(['cp', up, dst], check=True)
    d = float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst))
    wh = sh('ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0:s=x', dst)
    stem = os.path.splitext(name)[0]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(d / 2), '-i', dst, '-frames:v', '1', '-vf', 'scale=480:-2', os.path.join(TH, stem + '.jpg')], check=True)
    if f'| {name} |' not in open(CAT).read():
        open(CAT, 'a').write(f'| {name} | {d:.1f} s · {wh} | {os.path.getsize(dst) // 1048576} MB | clip-thumbs/{stem}.jpg |\n')
    names.append(name); print(name, f'{d:.1f}s', wh)
os.chdir(ROOT)
subprocess.run('rm -rf /tmp/rw && git fetch -q origin renders && git worktree add -q /tmp/rw origin/renders', shell=True, check=True)
os.makedirs('/tmp/rw/choose-clips', exist_ok=True)
for n in names: subprocess.run(['cp', os.path.join(LOCAL, n), '/tmp/rw/choose-clips/'], check=True)
msg = 'Choose clips: ' + ', '.join(names) + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L'
subprocess.run(f'cd /tmp/rw && git add -f choose-clips && git commit -qm "$M" && git push -q origin HEAD:renders', shell=True, check=True, env={**os.environ, 'M': msg})
subprocess.run('git worktree remove --force /tmp/rw', shell=True)
subprocess.run(f'git add -f brand/choose-bumps tools/sub-gen && git commit -qm "$M" && git pull -q --rebase origin main && git push -q origin HEAD:main', shell=True, check=True, env={**os.environ, 'M': msg})
print('backed up', len(names))
