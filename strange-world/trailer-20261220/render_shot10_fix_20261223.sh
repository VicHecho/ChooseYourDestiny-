#!/bin/bash
# A Strange World trailer v1: re-render shot 10 ("Face to face") in pieces.   2026-12-23
#
# On Dec 23 the overnight render made 35 of 36 shots. Shot 10 stopped at frame 106 of 136: vork refused that one frame
# ("world fog optical depth cannot be certified over this ray distance"), and a refused frame throws the whole shot away.
# This script renders the shot in pieces around any refused frame:
#   - frames 0-105, then frame 106 on its own, then frames 107 to the end
#   - a refused single frame is tried again with three other random seeds; if all three are refused it is left out
#     (Claude fills it with the frame before it: one repeated frame in a slow push is not visible)
#   - any new refusal elsewhere is split the same way
# Pieces go to renders/shot10/ (piece-NNN.mp4, NNN = first frame). Claude joins them in the cloud.
# Run on the Mac mini:  cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_shot10_fix_20261223.sh
# About 25 minutes. Keeps the Mac awake while it runs. Safe to run again: it starts the shot over.
set -u
if [ -z "${SW_AWAKE:-}" ] && command -v caffeinate > /dev/null 2>&1; then export SW_AWAKE=1; exec caffeinate -i bash "$0" "$@"; fi
cd "$(dirname "$0")"
VORK=$(command -v vork || echo "$HOME/.local/bin/vork")
[ -x "$VORK" ] || { echo "vork not found."; exit 1; }
if pgrep -f "vork render scenes/" > /dev/null; then
  echo "Another render is still running. Press Control-C in its Terminal window, wait a few seconds, then run this again."; exit 1
fi
[ -f scenes/10.json ] || { echo "scenes/10.json is missing: run the main render script once first."; exit 1; }
RES="${RES:-1280x720}"; SAMPLES="${SAMPLES:-16}"
OUT=renders/shot10; mkdir -p "$OUT"; rm -f "$OUT"/*.mp4 "$OUT"/skipped.txt
PLOG="$OUT/_log.txt"; : > "$PLOG"
LAST=$(python3 -c "import json,math;r=json.load(open('scenes/10.json'))['render'];print(math.ceil(r['duration']*r['fps']-1e-6)-1)")
echo "shot 10: frames 0-$LAST at $RES, $SAMPLES samples" | tee -a "$PLOG"

render() {   # $1 first frame, $2 last frame, $3 seed (empty = vork's default)
  "$VORK" render scenes/10.json --profile std/path --set resolution=$RES --set samples=$SAMPLES ${3:+--set seed=$3} \
    --frame-start "$1" --frame-end "$2" --out "$OUT/_p.mp4" >> "$PLOG" 2>&1 < /dev/null
}
keep() { mv "$OUT/_p.mp4" "$OUT/piece-$(printf %03d "$1").mp4"; }

QUEUE="0:105 106:106 107:$LAST"            # frame 106 is the one refused on Dec 23
while [ -n "$QUEUE" ]; do
  set -- $QUEUE; R=$1; shift; QUEUE="$*"
  S=${R%%:*}; E=${R##*:}
  [ "$S" -gt "$E" ] && continue
  if [ "$S" = "$E" ]; then                  # a single frame: default seed, then three others
    ok=""
    for seed in "" 7 19 31; do
      echo "frame $S ${seed:+(seed $seed) }...  $(date '+%H:%M')"
      if render "$S" "$S" "$seed"; then keep "$S"; ok=1; break; fi
      rm -f "$OUT/_p.mp4"
    done
    [ -n "$ok" ] || { echo "  frame $S refused 4 times: left out"; echo "$S" >> "$OUT/skipped.txt"; }
    continue
  fi
  echo "frames $S-$E ...  $(date '+%H:%M')"
  if render "$S" "$E" ""; then keep "$S"; continue; fi
  rm -f "$OUT/_p.mp4"
  D=$(tail -60 "$PLOG" | grep -o 'reports [0-9]*/[0-9]* ([0-9<]*%); failed' | tail -1 | sed 's/reports \([0-9]*\)\/.*/\1/')
  [ -n "$D" ] || { echo "  vork failed in a way this script does not know (see $PLOG). Tell Claude."; exit 1; }
  F=$((S + D)); echo "  vork refused frame $F; splitting around it"
  NEW=""; [ "$D" -gt 0 ] && NEW="$S:$((F - 1))"
  NEW="$NEW $F:$F"; [ "$F" -lt "$E" ] && NEW="$NEW $((F + 1)):$E"
  QUEUE="$NEW $QUEUE"
done
echo "pieces: $(ls "$OUT"/piece-*.mp4 2>/dev/null | wc -l | tr -d ' ')  left out: $(cat "$OUT/skipped.txt" 2>/dev/null | tr '\n' ' ')"
echo "Done. Tell Claude: shot 10 finished."
