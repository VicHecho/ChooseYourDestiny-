#!/bin/bash
# usage: ship.sh N   (copies out/dNN + posts md into the repo, commits files, then READY, pushes)
set -e
N=$1; D=$(printf %02d $N); DT=202611$D
REPO=/home/claude/chooseyourdestiny-
mkdir -p /home/claude/htm/day$D
cp /home/claude/htm/pipeline/out/d$D/*.html /home/claude/htm/day$D/
cp /home/claude/htm/htm-day-$D-posts-$DT.md /home/claude/htm/day$D/
cd $REPO
git checkout -q htm-daily
git pull -q --rebase
mkdir -p daily/2026-11-$D
cp /home/claude/htm/pipeline/out/d$D/*.html /home/claude/htm/htm-day-$D-posts-$DT.md daily/2026-11-$D/
git add daily/2026-11-$D
git commit -q -m "HTM Day $N drop (files)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L"
date -u +%FT%TZ > daily/2026-11-$D/READY
git add daily/2026-11-$D/READY
git commit -q -m "HTM Day $N drop

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L"
git -c push.negotiate=true push -q 2>&1 | grep -v -i "moved\|^remote: *$" || true
git log --oneline -2
git status -sb | head -1
