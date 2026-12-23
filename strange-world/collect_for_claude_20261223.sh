#!/bin/bash
# A Strange World: gather today's finished Mac renders into one folder on the Desktop, ready to attach to the chat.   2026-12-23
#   cd ~/cyd && git pull && bash strange-world/collect_for_claude_20261223.sh
# It only copies. Nothing is moved, deleted or uploaded. Run it again any time: it starts the Desktop folder's list over.
# Pictures are saved as JPEG to keep them small. Everything is also put into one .zip next to the folder.
set -u
cd "$(dirname "$0")"
NAME="for-claude-$(date +%Y%m%d-%H%M)"; DEST="$HOME/Desktop/$NAME"; mkdir -p "$DEST"; shopt -s nullglob
take() {   # folder, name to put in front
  local n=0 f b
  for f in "$1"/*.mp4 "$1"/*.png "$1"/skipped.txt; do
    [ -s "$f" ] || continue
    b=$(basename "$f"); case "$b" in _part-*|_p.mp4) continue;; esac
    if [ "${b##*.}" = png ] && command -v sips > /dev/null 2>&1; then sips -s format jpeg -s formatOptions 90 "$f" --out "$DEST/$2-${b%.png}.jpg" > /dev/null 2>&1 || cp "$f" "$DEST/$2-$b"; else cp "$f" "$DEST/$2-$b"; fi
    n=$((n + 1))
  done
  [ $n = 0 ] && echo "  $2: nothing finished yet" || echo "  $2: $n files"
}
echo "Gathering:"
take trailer-20261220/renders/shot10 shot10
take set-cabin-20261223/renders cabin
take set-interview-20261223/renders interview
N=$(ls "$DEST" | wc -l | tr -d ' ')
[ "$N" = 0 ] && { rmdir "$DEST"; echo "No finished files found. Tell Claude."; exit 1; }
(cd "$HOME/Desktop" && zip -q -r "$NAME.zip" "$NAME") && echo "On your Desktop: $NAME.zip  ($(du -h "$HOME/Desktop/$NAME.zip" | awk '{print $1}'))"
echo "Attach that .zip to the chat. If the chat won't take it, attach the files inside the folder $NAME instead."
open -R "$HOME/Desktop/$NAME.zip" 2>/dev/null || true
