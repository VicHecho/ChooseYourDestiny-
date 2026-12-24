#!/bin/bash
# A Strange World: tonight's renders on the Mac mini, one after another.   2026-12-23
#   cd ~/cyd && git pull && bash strange-world/overnight_mac_20261223.sh
#   1. shot 10 of trailer v1 (skipped if it is already finished)
#   2. Milly's cabin, second version: every strike of lightning finds her higher on the wall (9 s, 1280x720)
#   3. the informant leaning forward in the interview room (8 s, 1280x720)
# About 2 to 2.5 hours. Keeps the Mac awake. Free, nothing is uploaded. Safe to stop and run again: finished files are kept.
set -u
if [ -z "${SW_AWAKE:-}" ] && command -v caffeinate > /dev/null 2>&1; then export SW_AWAKE=1; exec caffeinate -i bash "$0" "$@"; fi
[ "$(uname)" = Darwin ] || [ -n "${SW_TEST:-}" ] || { echo "This one is for the Mac mini. Nothing was started."; exit 1; }
cd "$(dirname "$0")"; ROOT=$PWD
VORK=$(command -v vork || echo "$HOME/.local/bin/vork"); [ -x "$VORK" ] || { echo "vork not found."; exit 1; }
RES="${RES:-1280x720}"; SAMPLES="${SAMPLES:-32}"; BAD=""; T0=$(date +%s)
W=0; while pgrep -f "vork render " > /dev/null; do [ $W = 0 ] && echo "Another render is running. Waiting for it to finish; leave this window open."; W=1; sleep 20; done

echo "1 of 3: shot 10  $(date '+%H:%M')"
S10=trailer-20261220/renders/shot10
if ls $S10/piece-*.mp4 > /dev/null 2>&1 && [ -f $S10/_finished ]; then echo "  already done"
elif (unset RES SAMPLES; bash trailer-20261220/render_shot10_fix_20261223.sh) && ls $S10/piece-*.mp4 > /dev/null 2>&1; then touch $S10/_finished
else BAD="$BAD shot10"; echo "  shot 10 did not finish; going on with the rest"; fi

one() {   # number, folder, scene, output name
  echo "$1 of 3: $4  $(date '+%H:%M')"; cd "$ROOT/$2" && mkdir -p renders; local out="renders/$4" tmp="renders/_part-$4"
  if [ -s "$out" ]; then echo "  already done"
  elif "$VORK" render "scene/$3.json" --profile std/path --set resolution=$RES --set samples=$SAMPLES --out "$tmp" >> renders/_overnight-log.txt 2>&1 < /dev/null && [ -s "$tmp" ]; then mv "$tmp" "$out"; rm -f "$tmp".*.json; echo "  done  $(date '+%H:%M')"
  else BAD="$BAD $4"; echo "  FAILED. The last lines:"; tail -5 renders/_overnight-log.txt; fi
  cd "$ROOT"
}
one 2 set-cabin-20261223 cabin-underbed-standins cabin-v2-climbing-720p-20261224.mp4
one 3 set-interview-20261223 interview-visible interview-leaning-forward-720p-20261224.mp4
echo; [ -z "$BAD" ] && echo "All done in $(( ($(date +%s) - T0) / 60 )) minutes. Tell Claude: the overnight renders are finished." || echo "Finished, but these failed:$BAD. Tell Claude."
