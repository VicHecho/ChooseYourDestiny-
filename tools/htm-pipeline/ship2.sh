#!/bin/bash
# usage: ship2.sh <out folder name, e.g. d29 or dec01> <date YYYY-MM-DD> <day number>
# copies out/<folder> + posts md into /home/claude/htm/<folder> and daily/<date>/, commits files, then READY, pushes.
set -e
F=$1; DATE=$2; N=$3; D=$(printf %02d $N); DT=${DATE//-/}
REPO=/home/claude/chooseyourdestiny-
POSTS=/home/claude/htm/htm-day-$D-posts-$DT.md
test -f "$POSTS"
mkdir -p /home/claude/htm/$F
cp /home/claude/htm/pipeline/out/$F/*.html /home/claude/htm/$F/
cp $POSTS /home/claude/htm/$F/
cd $REPO
git checkout -q htm-daily
git pull -q --rebase
mkdir -p daily/$DATE
cp /home/claude/htm/pipeline/out/$F/*.html $POSTS daily/$DATE/
git add daily/$DATE
git commit -q -m "HTM Day $N drop ($DATE files)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L"
date -u +%FT%TZ > daily/$DATE/READY
git add daily/$DATE/READY
git commit -q -m "HTM Day $N drop ($DATE)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01C2pRLUPzUxPXJLujsLHM5L"
git -c push.negotiate=true push -q 2>&1 | grep -v -i "moved\|^remote: *$" || true
git log --oneline -2
git status -sb | head -1
