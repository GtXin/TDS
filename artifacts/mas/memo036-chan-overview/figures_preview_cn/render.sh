#!/bin/zsh
zmodload zsh/mathfunc
# Draw the Chinese figures, then turn each SVG into a PNG with headless Chrome (2x).
# Usage: render.sh [f01 f02 ...]
PY=/Users/coder/Public/EngineGit/obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python
export MPLCONFIGDIR=/Users/coder/Public/EngineGit/obisidianCodex2MD/multi-agent-system/temp/tech-writing/matplotlib-cache
SRC=/Users/coder/Public/EngineGit/TDS/docs/memo/memoWX_036_ChanTheoryOverview_CN
OUT=/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/figures_preview_cn
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PROFILE=${TMPDIR:-/tmp}/chrome-memo036-cn
$PY $SRC/figures_cn.py "$@" || echo "figures_cn.py reported problems"
for f in $SRC/f*.svg; do
  n=${f:t:r}
  if (( $# )) && [[ ! " $* " == *" ${n%%_*} "* ]]; then continue; fi
  # size in pt from the svg header, converted to CSS px
  read w h <<< `sed -n 's/.*width="\([0-9.]*\)pt" height="\([0-9.]*\)pt".*/\1 \2/p' $f | head -1`
  "$CHROME" --headless --disable-gpu --hide-scrollbars --user-data-dir=$PROFILE \
    --force-device-scale-factor=2 --window-size=$(( int(w*4/3+0.99) )),$(( int(h*4/3+0.99) )) \
    --screenshot=$OUT/$n.png file://$f >/dev/null 2>&1
done
