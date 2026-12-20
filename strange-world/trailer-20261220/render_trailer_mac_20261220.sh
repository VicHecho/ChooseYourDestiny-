#!/bin/bash
# A Strange World trailer v1: render the real 3D shots on the Mac mini with vork.   2026-12-20
#
#   bash render_trailer_mac_20261220.sh test    one small still per shot, plus speed tests. A few minutes.
#   bash render_trailer_mac_20261220.sh film    every shot as video. Long: leave it running.
#                                               Safe to stop (Ctrl-C) and run again: finished shots are skipped.
#   bash render_trailer_mac_20261220.sh auto    test, then (only if all 36 stills came out) film, at the best quality
#                                               that the speed test says will finish in about 9 hours. For overnight.
#   Film size and quality default to 1280x720 and 32 samples. To set them yourself, put them in front:
#       RES=1920x1080 SAMPLES=64 bash render_trailer_mac_20261220.sh film
#   A shot is rendered again by itself when its scene changes. To force one: delete renders/<id>.mp4 and run film again.
#
# Everything is written to renders/ next to this script (test stills in renders/test/). Nothing is uploaded.
set -u
cd "$(dirname "$0")"
VORK=$(command -v vork || echo "$HOME/.local/bin/vork")
[ -x "$VORK" ] || { echo "vork not found. Install: curl -fsSL https://vork.world/install | sh"; exit 1; }
MODE="${1:-test}"
REDO="05a 05b 09 12b 12d 15b 15d"      # shots whose lighting changed after the first full render (Dec 20, 5:10 AM): made again once
python3 gen_trailer_scenes_20261220.py scenes || { echo "could not write the scene files"; exit 1; }
mkdir -p renders/test
IDS=$(python3 -c "import json;print(' '.join(i['id'] for i in json.load(open('scenes/index.json'))))")
NIDS=$(echo $IDS | wc -w | tr -d ' ')
FR=$(python3 -c "import json;print(sum(i['frames'] for i in json.load(open('scenes/index.json'))))")
mid() { python3 -c "import json,sys;print([i['mid'] for i in json.load(open('scenes/index.json')) if i['id']==sys.argv[1]][0])" "$1"; }

run_test() {
  : > renders/test/_log.txt
  rm -f renders/test/*.png renders/test/*.json renders/test/_speed*
  ("$VORK" --version; "$VORK" --help; "$VORK" render --help; "$VORK" help profiles) > renders/test/_vork-help.txt 2>&1
  for id in $IDS; do
    echo "still $id"
    "$VORK" render scenes/$id.json --profile std/path --at "$(mid $id)" --set resolution=480x270 --set samples=16 --out renders/test/$id.png >> renders/test/_log.txt 2>&1 || echo "  FAILED $id (see renders/test/_log.txt)"
  done
  echo "speed tests: one frame of shot 11 ..."
  : > renders/test/_speed.txt
  #        profile    size      samples (0 = the profile's own)
  for cfg in "std/path 1280x720 32" "std/path 1280x720 16" "std/path 960x540 16" "std/final 1280x720 0" "std/previs 1280x720 0"; do
    set -- $cfg; name=$(echo "$1-$2-$3" | tr '/' '-')
    if [ "$3" != "0" ]; then extra="--set samples=$3"; else extra=""; fi
    "$VORK" render scenes/11.json --profile $1 --at 3 --set resolution=$2 $extra --out renders/test/_speed-$name.png > renders/test/_speed-$name.log 2>&1
    secs=$(grep -o 'Rendered 1 frames in [0-9.]*s' renders/test/_speed-$name.log | grep -o '[0-9.]*' | tail -1)
    echo "$1 $2 $3 ${secs:-FAILED}" | tee -a renders/test/_speed.txt
  done
  echo "frames $FR" >> renders/test/_speed.txt
  NOK=$(ls renders/test/*.png 2>/dev/null | grep -v _speed | wc -l | tr -d ' ')
  echo "stills written: $NOK of $NIDS"
}

run_film() {
  echo "film: $RES, $SAMPLES samples" | tee renders/_settings.txt
  for id in $IDS; do
    # a shot is done when its video exists and was made from the scene file as it is now (renders/<id>.sha remembers that).
    # Videos from before this check existed have no .sha: they count as done, except the shots in REDO, whose scenes changed since.
    NOW=$(shasum scenes/$id.json | cut -d' ' -f1); OLD=$(cat renders/$id.sha 2>/dev/null || echo none)
    if [ -f renders/$id.mp4 ]; then
      if [ "$OLD" = "$NOW" ]; then echo "skip $id (already done)"; continue; fi
      if [ "$OLD" = "none" ] && ! echo " $REDO " | grep -q " $id "; then echo "$NOW" > renders/$id.sha; echo "skip $id (already done)"; continue; fi
      echo "redo $id (its scene changed)"
    fi
    echo "render $id ...  $(date '+%H:%M')"
    if "$VORK" render scenes/$id.json --profile std/path --set resolution=$RES --set samples=$SAMPLES --out renders/_part-$id.mp4 >> renders/_log.txt 2>&1; then
      mv renders/_part-$id.mp4 renders/$id.mp4; echo "$NOW" > renders/$id.sha
    else
      echo "  FAILED $id (see renders/_log.txt)"
    fi
  done
  echo "shots done: $(ls renders/*.mp4 2>/dev/null | grep -v _part | wc -l | tr -d ' ') of $NIDS"
}

case "$MODE" in
  test) run_test; echo "Done. Tell Claude: the trailer test finished." ;;
  film) RES="${RES:-1280x720}"; SAMPLES="${SAMPLES:-32}"; run_film; echo "Done. Tell Claude: the trailer render finished." ;;
  auto)
    run_test
    if [ "$NOK" != "$NIDS" ]; then echo "Some shots did not render, so the long render was NOT started. Tell Claude."; exit 1; fi
    # the best path-traced setting whose worst-case time fits in about 9 hours; otherwise the fastest of the three
    PICK=$(python3 - <<'PY'
rows=[l.split() for l in open('renders/test/_speed.txt') if l.startswith('std/path')]
fr=int([l.split()[1] for l in open('renders/test/_speed.txt') if l.startswith('frames')][0])
ok=[(r[1], r[2], float(r[3])) for r in rows if r[3] != 'FAILED']
fit=[r for r in ok if r[2]*fr/3600 <= 9.0]
best=fit[0] if fit else (min(ok, key=lambda r: r[2]) if ok else None)
print('%s %s %.1f' % (best[0], best[1], best[2]*fr/3600) if best else 'none')
PY
)
    [ "$PICK" = "none" ] && { echo "The speed test failed, so the long render was NOT started. Tell Claude."; exit 1; }
    set -- $PICK; RES=$1; SAMPLES=$2
    echo "auto: rendering at $RES, $SAMPLES samples. Worst case about $3 hours. Leave this window open."
    run_film; echo "Done. Tell Claude: the trailer render finished." ;;
  *) echo "use: test, film or auto"; exit 1 ;;
esac
