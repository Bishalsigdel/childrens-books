#!/bin/sh
# Rebuild images, HTML and PDF for शिशिर र वसन्तको कथा.
set -e
DIR="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd "$DIR/tools"
python3 art.py
python3 build.py
mkdir -p "$DIR/../pdf"
"$CHROME" --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000 \
  --print-to-pdf="$DIR/../pdf/Shishir_ra_Basantako_Katha_NE.pdf" "file://$DIR/index.html" > /dev/null 2>&1
echo "PDF pages: $(mdls -raw -name kMDItemNumberOfPages "$DIR/../pdf/Shishir_ra_Basantako_Katha_NE.pdf" 2>/dev/null)"
ls -la "$DIR/../pdf/Shishir_ra_Basantako_Katha_NE.pdf"
