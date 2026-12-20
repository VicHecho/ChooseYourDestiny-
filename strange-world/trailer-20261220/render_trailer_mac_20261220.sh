#!/bin/bash
# A Strange World trailer v1: render the real 3D shots on the Mac mini with vork.   2026-12-20
#
#   bash render_trailer_mac_20261220.sh test    one small still per shot, plus a speed test. About 10 minutes. DO THIS FIRST.
#   bash render_trailer_mac_20261220.sh film    every shot as video. Long: leave it running.
#                                               Safe to stop (Ctrl-C) and run again: finished shots are skipped.
#   Film size and quality default to 1280x720 and 32 samples. To change them, put them in front:
#       RES=1920x1080 SAMPLES=64 bash render_trailer_mac_20261220.sh film
#
# Everything is written to renders/ next to this script (test stills in renders/test/). Nothing is uploaded.
set -u
cd "$(dirname "$0")"
VORK=$(command -v vork || echo "$HOME/.local/bin/vork")
[ -x "$VORK" ] || { echo "vork not found. Install: curl -fsSL https://vork.world/install | sh"; exit 1; }
MODE="${1:-test}"; RES="${RES:-1280x720}"; SAMPLES="${SAMPLES:-32}"
python3 gen_trailer_scenes_20261220.py scenes || { echo "could not write the scene files"; exit 1; }
mkdir -p renders/test
IDS=$(python3 -c "import json;print(' '.join(i['id'] for i in json.load(open('scenes/index.json'))))")
mid() { python3 -c "import json,sys;print([i['mid'] for i in json.load(open('scenes/index.json')) if i['id']==sys.argv[1]][0])" "$1"; }

if [ "$MODE" = "test" ]; then
  : > renders/test/_log.txt
  ("$VORK" --version; "$VORK" --help; "$VORK" render --help) > renders/test/_vork-help.txt 2>&1
  for id in $IDS; do
    echo "still $id"
    "$VORK" render scenes/$id.json --profile std/path --at "$(mid $id)" --set resolution=480x270 --set samples=16 --out renders/test/$id.png >> renders/test/_log.txt 2>&1 || echo "  FAILED $id (see renders/test/_log.txt)"
  done
  echo "speed test: one frame of shot 11 at $RES, three ways ..."
  : > renders/test/_speed.txt
  for prof in std/path std/final std/previs; do
    name=$(echo $prof | tr '/' '-')
    if [ "$prof" = "std/path" ]; then extra="--set samples=$SAMPLES"; else extra=""; fi
    "$VORK" render scenes/11.json --profile $prof --at 3 --set resolution=$RES $extra --out renders/test/_speed-$name.png > renders/test/_speed-$name.log 2>&1
    secs=$(grep -o 'Rendered 1 frames in [0-9.]*s' renders/test/_speed-$name.log | grep -o '[0-9.]*' | tail -1)
    echo "$prof at $RES: ${secs:-FAILED} s for one frame" | tee -a renders/test/_speed.txt
  done
  FR=$(python3 -c "import json;print(sum(i['frames'] for i in json.load(open('scenes/index.json'))))")
  echo "frames to render in all: $FR" | tee -a renders/test/_speed.txt
  echo "stills written: $(ls renders/test/*.png 2>/dev/null | grep -v _speed | wc -l | tr -d ' ') of $(echo $IDS | wc -w | tr -d ' ')"
  echo "Done. Tell Claude: the trailer test finished."
else
  for id in $IDS; do
    [ -f renders/$id.mp4 ] && { echo "skip $id (already done)"; continue; }
    echo "render $id ..."
    if "$VORK" render scenes/$id.json --profile std/path --set resolution=$RES --set samples=$SAMPLES --out renders/_part-$id.mp4 >> renders/_log.txt 2>&1; then
      mv renders/_part-$id.mp4 renders/$id.mp4
    else
      echo "  FAILED $id (see renders/_log.txt)"
    fi
  done
  echo "shots done: $(ls renders/*.mp4 2>/dev/null | grep -v _part | wc -l | tr -d ' ') of $(echo $IDS | wc -w | tr -d ' ')"
  echo "Done. Tell Claude: the trailer render finished."
fi
