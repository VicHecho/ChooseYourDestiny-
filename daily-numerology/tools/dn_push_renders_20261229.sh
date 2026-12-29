#!/usr/bin/env bash
# Daily Numerology · add files to branch "renders" without fetching it whole, 2026-12-29.
# Usage: bash dn_push_renders_20261229.sh <repo_clone_with_remote> <dest_dir_in_renders> <file>... ; prints the new renders commit SHA.
# Uses a temporary index over a blobless depth-1 clone of renders, so the big videos already on that branch are never downloaded.
set -euo pipefail
REPO="$1"; DEST="$2"; shift 2
URL=$(git -C "$REPO" remote get-url "$(git -C "$REPO" remote | head -1)")
R=$(mktemp -d); IDX=$(mktemp -u)
git clone -q --filter=blob:none --no-checkout --depth 1 -b renders "$URL" "$R" 2>/dev/null
cd "$R"; export GIT_INDEX_FILE="$IDX"
git read-tree HEAD
for f in "$@"; do B=$(git hash-object -w "$f"); git update-index --add --cacheinfo 100644,"$B","$DEST/$(basename "$f")"; done
T=$(git write-tree --missing-ok)
C=$(printf "Daily Numerology renders: %s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n" "$DEST" | git commit-tree "$T" -p HEAD)
git push -q origin "$C:refs/heads/renders" 2>/dev/null
rm -rf "$R" "$IDX"; echo "$C"
