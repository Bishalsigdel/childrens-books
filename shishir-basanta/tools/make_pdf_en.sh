#!/bin/sh
# Build the English edition of The Tale of Shishir and Basanta.
set -e
DIR="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PDF="$DIR/../pdf/The_Tale_of_Shishir_and_Basanta_EN.pdf"
cd "$DIR/tools"
python3 build_en.py
mkdir -p "$DIR/../pdf"
"$CHROME" --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000 \
  --print-to-pdf="$PDF" "file://$DIR/index_en.html" > /dev/null 2>&1
echo "PDF pages: $(mdls -raw -name kMDItemNumberOfPages "$PDF" 2>/dev/null)"
ls -la "$PDF"
