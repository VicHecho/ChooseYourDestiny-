#!/bin/bash
# Strange World pilot "The Crossroads" — render on the Mac mini (Apple Silicon GPU).
#   ./render_mac_20261211.sh            → 3 preview stills (fast, ~minutes)
#   ./render_mac_20261211.sh film       → full 30 s 16:9 film + 9:16 version (long: leave it running)
# Output goes to ~/Downloads/persona_ID_template/strange-world/ so Claude can see it.
set -e
cd "$(dirname "$0")"
VORK=$(command -v vork || echo "$HOME/.local/bin/vork")
[ -x "$VORK" ] || { echo "vork not found. Install: curl -fsSL https://vork.world/install | sh"; exit 1; }
OUT="$HOME/Downloads/persona_ID_template/strange-world/pilot-crossroads-$(date +%Y%m%d)"
mkdir -p "$OUT" generated
python3 gen_crossroads_20261211.py generated
if [ "$1" = "film" ]; then
  "$VORK" render generated/scene.json --profile std/path --set samples=64 --out "$OUT/crossroads-16x9-$(date +%Y%m%d).mp4"
  "$VORK" render generated/scene-9x16.json --profile std/path --set samples=64 --out "$OUT/crossroads-9x16-$(date +%Y%m%d).mp4"
else
  for t in 2 15 28; do
    "$VORK" render generated/scene.json --profile std/path --at $t --set resolution=960x540 --set samples=32 --out "$OUT/still-16x9-t$t.png"
  done
  "$VORK" render generated/scene-9x16.json --profile std/path --at 28 --set resolution=540x960 --set samples=32 --out "$OUT/still-9x16-t28.png"
fi
echo "Done. Files in: $OUT"
open "$OUT" 2>/dev/null || true
