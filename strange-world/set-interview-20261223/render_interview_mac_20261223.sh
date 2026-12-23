#!/bin/bash
# A Strange World · the interview room: test it on the Mac mini with vork.   2026-12-23
#
#   bash render_interview_mac_20261223.sh        3 full-size stills, then two small 8-second moving tests
#   bash render_interview_mac_20261223.sh film   both 8-second shots at 1280x720 (long)
#
#   If another render is running, this waits for it to finish and then starts by itself.
#   Safe to stop (Control-C) and run again: finished files are kept. To redo one, delete it from the renders folder.
#   Other sizes:  STILL=1920x1080 MOVE=640x360 SAMPLES=16 bash render_interview_mac_20261223.sh
#
# It only needs vork. Everything is written to renders/ next to this script. Nothing is uploaded, nothing costs money.
set -u
if [ -z "${SW_AWAKE:-}" ] && command -v caffeinate > /dev/null 2>&1; then export SW_AWAKE=1; exec caffeinate -i bash "$0" "$@"; fi
cd "$(dirname "$0")"
VORK=$(command -v vork || echo "$HOME/.local/bin/vork")
[ -x "$VORK" ] || { echo "vork not found. Install: curl -fsSL https://vork.world/install | sh"; exit 1; }
mkdir -p renders; LOG=renders/_log.txt; : > "$LOG"; BAD=0; T0=$(date +%s)
W=0; while pgrep -f "vork render " > /dev/null; do [ $W = 0 ] && echo "Another render is running. Waiting for it to finish; leave this window open."; W=1; sleep 20; done

one() {   # name, scene, then the render options. Renders to a temporary name first, so a half-finished file is never kept
  local out="renders/$1" tmp="renders/_part-$1"; [ -s "$out" ] && { echo "already done: $1"; return; }
  echo "making $1 ..."; local a=$(date +%s)
  if "$VORK" render "scene/$2.json" --profile std/path "${@:3}" --out "$tmp" >> "$LOG" 2>&1 < /dev/null && [ -s "$tmp" ]; then
    mv "$tmp" "$out"; rm -f "$tmp".*.json; echo "  done in $(( ($(date +%s) - a + 59) / 60 )) min"
  else echo "  FAILED $1"; BAD=1; fi
}

if [ "${1:-test}" = film ]; then
  one interview-silhouette-720p-20261223.mp4 interview-silhouette --set resolution=1280x720 --set samples="${SAMPLES:-16}"
  one interview-visible-720p-20261223.mp4    interview-visible    --set resolution=1280x720 --set samples="${SAMPLES:-16}"
else
  S="${STILL:-1920x1080}"; N="${STILL_SAMPLES:-64}"
  one 1-silhouette.png       interview-silhouette --at 3 --set resolution=$S --set samples=$N
  one 2-leaning-forward.png  interview-visible    --at 7 --set resolution=$S --set samples=$N
  one 3-whole-room.png       interview-room       --at 1 --set resolution=$S --set samples=$N
  one 4-silhouette-moving.mp4      interview-silhouette --set resolution="${MOVE:-640x360}" --set samples="${SAMPLES:-16}"
  one 5-leaning-forward-moving.mp4 interview-visible    --set resolution="${MOVE:-640x360}" --set samples="${SAMPLES:-16}"
fi
if [ $BAD = 0 ]; then echo "Done in $(( ($(date +%s) - T0 + 59) / 60 )) min. Tell Claude: the interview test is finished."; else echo "Something failed. Paste these lines to Claude:"; tail -15 "$LOG"; fi
open renders 2>/dev/null || true
