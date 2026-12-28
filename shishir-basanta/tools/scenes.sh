#!/bin/sh
# Make 1600px JPEG copies of the user's scene pictures (img/*.png, "brothers in forest.jpeg")
# in img/scenes, so the book and PDF stay small. The originals are not changed.
set -e
DIR="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$DIR/img/scenes"
cd "$DIR/img"
for f in "Agent Image - Scene "*.png "brothers in forest.jpeg"; do
  [ -e "$f" ] || continue
  out="$(echo "$f" | sed 's/^Agent Image - //; s/\.[a-z]*$//').jpg"
  magick "$f" -resize '1600x1600>' -strip -quality 84 "scenes/$out"
done
ls "$DIR/img/scenes" | wc -l
du -sh "$DIR/img/scenes"
