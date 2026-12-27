#!/bin/bash
# A Strange World: two shots for the preview, on the Mac mini.   2026-12-27
#   cd ~/cyd && git pull && bash strange-world/set-host-20261227/render_preview_mac_20261227.sh
#   1. the host walks out of the mist and talks to us (8.5 s, 1280x720)
#   2. the silhouette in the interview room, sharp this time (8 s, 1280x720)
# About an hour and a half. Keeps the Mac awake. Free, nothing is uploaded. Safe to stop and run again: finished pieces are kept.
# Each shot is made in short pieces, because vork can refuse a single foggy frame and then throws away everything it was making.
# A refused frame is tried with three other seeds; if all are refused it is left out and Claude fills it with the frame before it.
set -u
if [ -z "${SW_AWAKE:-}" ] && command -v caffeinate > /dev/null 2>&1; then export SW_AWAKE=1; exec caffeinate -i bash "$0" "$@"; fi
[ "$(uname)" = Darwin ] || [ -n "${SW_TEST:-}" ] || { echo "This one is for the Mac mini. Nothing was started."; exit 1; }
cd "$(dirname "$0")"; HERE=$PWD
VORK=$(command -v vork || echo "$HOME/.local/bin/vork"); [ -x "$VORK" ] || { echo "vork not found."; exit 1; }
RES="${RES:-1280x720}"; SAMPLES="${SAMPLES:-24}"; BLOCK="${BLOCK:-34}"; T0=$(date +%s); BAD=""
W=0; while pgrep -f "vork render " > /dev/null; do [ $W = 0 ] && echo "Another render is running. Waiting for it to finish; leave this window open."; W=1; sleep 20; done

film() {   # number, title, folder, scene name, last frame
  local dir="$HERE/renders/$4" S E D F last=${SW_TEST_LAST:-$5} q="" seed ok; mkdir -p "$dir"; cd "$HERE/$3" || return 1
  echo "$1 of 2: $2  $(date '+%H:%M')"; [ -f "$dir/_finished" ] && { echo "  already done"; cd "$HERE"; return; }
  go() { "$VORK" render "scene/$SC.json" --profile std/path --set resolution=$RES --set samples=$SAMPLES ${3:+--set seed=$3} --frame-start "$1" --frame-end "$2" --out "$dir/_p.mp4" >> "$dir/_log.txt" 2>&1 < /dev/null && [ -s "$dir/_p.mp4" ]; }
  local SC=$4; S=0; while [ $S -le $last ]; do E=$((S + BLOCK - 1)); [ $E -gt $last ] && E=$last; q="$q $S:$E"; S=$((E + 1)); done
  while [ -n "${q// /}" ]; do
    set -- $q; S=${1%%:*}; E=${1##*:}; shift; q="$*"; F=$(printf "$dir/piece-%03d-%03d.mp4" $S $E); [ -s "$F" ] && continue
    if [ $S = $E ]; then
      ok=""; for seed in "" 7 19 31; do if go $S $S "$seed"; then mv "$dir/_p.mp4" "$F"; ok=1; break; fi; done
      [ -n "$ok" ] || { echo "  frame $S refused 4 times: left out"; echo $S >> "$dir/skipped.txt"; }; continue
    fi
    if go $S $E ""; then mv "$dir/_p.mp4" "$F"; echo "  frames $S to $E of $last done  $(date '+%H:%M')"; continue; fi
    rm -f "$dir/_p.mp4"; D=$(tail -60 "$dir/_log.txt" | grep -o 'reports [0-9]*/[0-9]* ([0-9<]*%); failed' | tail -1 | sed 's/reports \([0-9]*\)\/.*/\1/')
    [ -n "$D" ] || { echo "  FAILED. The last lines:"; tail -4 "$dir/_log.txt"; BAD="$BAD $SC"; cd "$HERE"; return; }
    D=$((S + D)); echo "  frame $D was refused; going around it"; local n=""; [ $D -gt $S ] && n="$S:$((D - 1))"; n="$n $D:$D"; [ $D -lt $E ] && n="$n $((D + 1)):$E"; q="$n $q"
  done
  rm -f "$dir"/_p.mp4*; touch "$dir/_finished"; echo "  finished  $(date '+%H:%M')"; cd "$HERE"
}
film 1 "the host" . host-arrives 203
film 2 "the silhouette" ../set-interview-20261223 interview-silhouette 191
echo; [ -z "$BAD" ] && echo "All done in $(( ($(date +%s) - T0) / 60 )) minutes. Tell Claude: the host is finished." || echo "Finished, but this failed:$BAD. Tell Claude."
