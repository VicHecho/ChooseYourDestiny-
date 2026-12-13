#!/bin/bash
# usage: ship7.sh <day> : push out/decDD + posts to branch htm-daily as daily/2026-12-DD/ (files commit, then READY commit), using a separate worktree
set -e
N=$1; D=$(printf %02d $N); DATE=2026-12-$D; DT=${DATE//-/}
REPO=/home/claude/chooseyourdestiny-; OUT=/home/claude/htm/pipeline/out/dec$D; POSTS=/home/claude/htm/htm-day-$D-posts-$DT.md
test -f "$POSTS"; ls "$OUT"/*.html >/dev/null
mkdir -p /home/claude/htm/dec$D && cp "$OUT"/*.html "$POSTS" /home/claude/htm/dec$D/
cd $REPO && git fetch -q github htm-daily && git worktree prune && rm -rf /tmp/hd && git worktree add -q -f /tmp/hd github/htm-daily
cd /tmp/hd && git checkout -q -B hd-push
mkdir -p daily/$DATE && cp "$OUT"/*.html "$POSTS" daily/$DATE/
git add daily/$DATE && git commit -q -m "HTM Day $N drop ($DATE files)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L"
date -u +%FT%TZ > daily/$DATE/READY && git add daily/$DATE/READY && git commit -q -m "HTM Day $N drop ($DATE)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L"
git push -q github hd-push:htm-daily 2>&1 | grep -v -i -e moved -e "new location" -e "^remote: *$" || true
git log --oneline -2
cd $REPO && git worktree remove --force /tmp/hd && git branch -D -q hd-push 2>/dev/null || true
