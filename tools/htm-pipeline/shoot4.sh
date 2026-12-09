#!/bin/bash
# usage: shoot4.sh <out folder> <tag>  -> sheets/<tag>_{briefing,vault,expansion,glitch}.jpg
O=out/$1; T=$2
python3 shoot.py "$(ls $O/*Briefing*.html)" sheets/${T}_briefing.jpg 1.5,5,12,20,25,28.5,33,39 > /tmp/sh_b.log 2>&1 &
python3 shoot.py "$(ls $O/*Vault*.html)" sheets/${T}_vault.jpg 4.5,9,13.5,16,21,28,34,39.5 > /tmp/sh_v.log 2>&1 &
python3 shoot.py "$(ls $O/*Expansion*.html)" sheets/${T}_expansion.jpg 4,9,13.5,18,22.5,28,34,41 > /tmp/sh_e.log 2>&1 &
python3 shoot.py "$(ls $O/*Glitch*.html)" sheets/${T}_glitch.jpg > /tmp/sh_g.log 2>&1 &
wait
for x in b v e g; do echo "== $x"; grep -v "BABEL" /tmp/sh_$x.log | tail -4; done
