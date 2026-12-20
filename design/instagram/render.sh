#!/bin/zsh
# Rebuilds the 9 posts: writes the HTML from build.py, then renders each to a 1080x1350 PNG.
cd "${0:A:h}"
python3 -I build.py
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for f in [1-9]-*.html; do
  "$C" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=1 \
    --window-size=1080,1350 --virtual-time-budget=8000 --screenshot="$PWD/${f%.html}.png" "file://$PWD/$f" 2>/dev/null
done
magick 1-*.png 2-*.png 3-*.png +append /tmp/fn_r1.png && magick 4-*.png 5-*.png 6-*.png +append /tmp/fn_r2.png && magick 7-*.png 8-*.png 9-*.png +append /tmp/fn_r3.png
magick /tmp/fn_r1.png /tmp/fn_r2.png /tmp/fn_r3.png -append -resize 1620x grid-preview.png
echo rendered
