#!/bin/bash
# A Strange World trailer v1: render the real 3D shots on the Mac mini with vork.   2026-12-20
#
#   bash render_trailer_mac_20261220.sh auto    For overnight. Makes a small test still of every shot, measures the faces
#                                               and sets the face lights (lightcheck_20261220.py), then renders every shot
#                                               as video at 1280x720, 16 samples (about 11 s a frame here: up to ~7 hours).
#   bash render_trailer_mac_20261220.sh test    only the stills and the light check. A few minutes.
#   bash render_trailer_mac_20261220.sh film    only the videos.
#   bash render_trailer_mac_20261220.sh speed   one frame of shot 11 at five settings, to time them.
#
#   The Mac is kept awake while it runs. After a power cut or a restart, run the same command again: it picks up where it
#   stopped (only the shot that was being rendered starts over).
#   Safe to stop (Control-C) and run again: a finished shot is skipped unless its scene or a model file it uses changed
#   (scenes/keys.txt, written by the scene generator). To force a shot again: delete renders/<id>.mp4.
#   Other size or quality:  RES=1920x1080 SAMPLES=32 bash render_trailer_mac_20261220.sh film
#
# Everything is written to renders/ next to this script (test stills in renders/test/). Nothing is uploaded.
set -u
# Keep the Mac awake while this runs (caffeinate is part of macOS and lets go when the render ends; elsewhere this line does nothing).
if [ -z "${SW_AWAKE:-}" ] && command -v caffeinate > /dev/null 2>&1; then export SW_AWAKE=1; exec caffeinate -i bash "$0" "$@"; fi
cd "$(dirname "$0")"
VORK=$(command -v vork || echo "$HOME/.local/bin/vork")
[ -x "$VORK" ] || { echo "vork not found. Install: curl -fsSL https://vork.world/install | sh"; exit 1; }
if pgrep -f "vork render scenes/" > /dev/null; then
  echo "Another render is still running. Press Control-C in its Terminal window, wait a few seconds, then run this again."; exit 1
fi
MODE="${1:-test}"
mkdir -p renders/test
GAINS=renders/gains.json
gen() { python3 gen_trailer_scenes_20261220.py scenes "$GAINS" > /dev/null || { echo "could not write the scene files"; exit 1; }; }
gen
IDS=$(awk '{print $1}' scenes/keys.txt)
NIDS=$(echo $IDS | wc -w | tr -d ' ')
key() { awk -v i="$1" '$1==i {print $2}' scenes/keys.txt; }
legacy() { awk -v i="$1" '$1==i {print $3}' scenes/keys.txt; }
mid() { python3 -c "import json,sys;print([i['mid'] for i in json.load(open('scenes/index.json')) if i['id']==sys.argv[1]][0])" "$1"; }
PROBES=$(python3 -c "import json;print(' '.join(i['id'] for i in json.load(open('scenes/index.json')) if i.get('probe')))")

still() {   # a small still of one shot, at the middle of the shot; remembers which scene it was made from
  "$VORK" render scenes/$1.json --profile std/path --at "$(mid $1)" --set resolution=480x270 --set samples=16 --out renders/test/$1.png >> renders/test/_log.txt 2>&1 < /dev/null \
    && key $1 > renders/test/$1.key || echo "  FAILED still $1 (see renders/test/_log.txt)"
}

run_test() {
  : > renders/test/_log.txt; : > renders/test/_lightcheck.txt
  rm -f renders/test/*.png renders/test/*.key
  echo "stills of all $NIDS shots ..."
  for id in $IDS; do still $id; done
  for round in 1 2 3; do                        # measure the faces; if a light was off, fix it and redo only those stills
    echo "light check $round:"
    python3 lightcheck_20261220.py scenes renders/test "$GAINS"; rc=$?
    [ $rc -ne 1 ] && break
    gen; for id in $PROBES; do still $id; done
  done
  [ ${rc:-0} -eq 1 ] && { python3 lightcheck_20261220.py scenes renders/test "$GAINS" > /dev/null; gen; }
  for id in $IDS; do                            # every still now matches its scene, so the stills show what the film will be
    [ "$(cat renders/test/$id.key 2>/dev/null)" = "$(key $id)" ] || still $id
  done
  NOK=$(ls renders/test/*.png 2>/dev/null | wc -l | tr -d ' ')
  echo "stills written: $NOK of $NIDS"
}

run_film() {
  echo "film: $RES, $SAMPLES samples" | tee renders/_settings.txt
  for id in $IDS; do
    K=$(key $id); OLD=$(cat renders/$id.key 2>/dev/null || echo none)
    if [ -f renders/$id.mp4 ]; then
      if [ "$OLD" = "$K" ]; then echo "skip $id (already done)"; continue; fi
      # made by the first long render (before keys existed): kept only for shots without people whose scene is unchanged
      if [ "$OLD" = "none" ] && [ "$(legacy $id)" = "1" ]; then echo "$K" > renders/$id.key; echo "skip $id (already done)"; continue; fi
      echo "redo $id (its scene changed)"
    fi
    echo "render $id ...  $(date '+%H:%M')"
    if "$VORK" render scenes/$id.json --profile std/path --set resolution=$RES --set samples=$SAMPLES --out renders/_part-$id.mp4 >> renders/_log.txt 2>&1 < /dev/null; then
      mv renders/_part-$id.mp4 renders/$id.mp4; echo "$K" > renders/$id.key
    else
      echo "  FAILED $id (see renders/_log.txt)"
    fi
  done
  NDONE=0; for id in $IDS; do [ -f renders/$id.mp4 ] && [ "$(cat renders/$id.key 2>/dev/null)" = "$(key $id)" ] && NDONE=$((NDONE + 1)); done
  echo "shots done: $NDONE of $NIDS"
}

run_speed() {
  : > renders/test/_speed.txt
  for cfg in "std/path 1280x720 32" "std/path 1280x720 16" "std/path 960x540 16" "std/final 1280x720 0" "std/previs 1280x720 0"; do
    set -- $cfg; name=$(echo "$1-$2-$3" | tr '/' '-')
    if [ "$3" != "0" ]; then extra="--set samples=$3"; else extra=""; fi
    "$VORK" render scenes/11.json --profile $1 --at 3 --set resolution=$2 $extra --out renders/test/_speed-$name.png > renders/test/_speed-$name.log 2>&1 < /dev/null
    secs=$(grep -o 'Rendered 1 frames in [0-9.]*s' renders/test/_speed-$name.log | grep -o '[0-9.]*' | tail -1)
    echo "$1 $2 $3 ${secs:-FAILED}" | tee -a renders/test/_speed.txt
  done
}

RES="${RES:-1280x720}"; SAMPLES="${SAMPLES:-16}"
case "$MODE" in
  test)  run_test; echo "Done. Tell Claude: the trailer test finished." ;;
  film)  run_film; echo "Done. Tell Claude: the trailer render finished." ;;
  speed) run_speed ;;
  auto)
    run_test
    if [ "$NOK" != "$NIDS" ]; then echo "Some shots did not render, so the long render was NOT started. Tell Claude."; exit 1; fi
    echo "auto: rendering at $RES, $SAMPLES samples. Leave this window open; it can take up to about 7 hours."
    run_film; echo "Done. Tell Claude: the trailer render finished." ;;
  *) echo "use: auto, test, film or speed"; exit 1 ;;
esac
