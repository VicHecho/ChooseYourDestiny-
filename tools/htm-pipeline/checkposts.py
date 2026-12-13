#!/usr/bin/env python3
# usage: checkposts.py posts.md  -> caption chars and voice words; fails on >500 / >140 / Discord / "your dayplanner"
import re, sys
s = open(sys.argv[1]).read()
cap, voice = s.split('## Voice scripts')
bad = 0
for name, body in re.findall(r'\*\*(\d · \w+)\*\*\n(.*?)(?=\n\*\*\d|\n---|\Z)', cap, re.S):
    t = body.strip(); n = len(t); bad += n > 500; print('caption', name, n)
for name, body in re.findall(r'\*\*(\d · \w+)\*\*\n(.*?)(?=\n\*\*\d|\Z)', voice, re.S):
    n = len(body.split()); bad += n > 140; print('voice  ', name, n)
for w in ['discord', 'your dayplanner']:
    if w in s.lower(): print('contains', w); bad += 1
sys.exit(1 if bad else 0)
