#!/bin/sh
# Rebuild images, HTML and PDFs (English, Nepali, Finnish) for "The Watermelon Boy".
set -e
DIR="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd "$DIR/tools"
python3 art.py
python3 art_fi.py
python3 build.py
mkdir -p "$DIR/../pdf"
for pair in "index.html:The_Watermelon_Boy_EN.pdf" "index_ne.html:Tarbuje_Keto_NE.pdf" "index_fi.html:Melonipoika_FI.pdf"; do
  HTML="${pair%%:*}"
  PDF="$DIR/../pdf/${pair##*:}"
  "$CHROME" --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000 \
    --print-to-pdf="$PDF" "file://$DIR/$HTML" > /dev/null 2>&1
  ls -la "$PDF"
done
