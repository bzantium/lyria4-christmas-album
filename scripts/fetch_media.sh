#!/usr/bin/env bash
# Fetch the album page's source media (art/*.png from Nano Banana 3, video/*.mp4 loops from Omni
# Flash) from the GitHub release, unpack them in place and check them against media.sha256.
#   bash scripts/fetch_media.sh            # release album-v1
#   MEDIA_TAG=album-v1 bash scripts/fetch_media.sh
# Nothing in run_all.sh or the tests needs these files; scripts/art2.py, scripts/video.py,
# bench/videos.sh and analysis/cover.py (candidate A) do.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="${MEDIA_REPO:-bzantium/lyria4-christmas-album}"
TAG="${MEDIA_TAG:-album-v1}"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
for part in art video; do
  f="lyria4-album-$part.tar"
  if command -v gh >/dev/null && gh auth status >/dev/null 2>&1; then
    gh release download "$TAG" --repo "$REPO" --pattern "$f" --dir "$tmp"
  else
    curl -fsSL -o "$tmp/$f" "https://github.com/$REPO/releases/download/$TAG/$f"
  fi
  tar -xf "$tmp/$f"
done
sha256sum -c --quiet media.sha256 && echo "media ok: $(wc -l < media.sha256) files in art/ and video/"
