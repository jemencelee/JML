#!/bin/bash
# build.mjs, then declare the Chinese font (build.mjs only declares its bundled latin/cyrillic fonts)
set -e
P=$(cd "$(dirname "$0")" && pwd); S=~/.claude/skills/ghost-editor
[ -f $P/assets/fonts/NotoSansSC-VF.ttf ] || { mkdir -p $P/assets/fonts; cp ~/.claude/skills/effects/fonts/NotoSansSC-VF.ttf $P/assets/fonts/; }
node $S/scripts/build.mjs $P > $P/build/build.log
python3 - "$P/index.html" <<'PY'
import sys
p=sys.argv[1]; h=open(p,encoding='utf-8').read()
ff='@font-face { font-family: "Noto Sans CJK SC"; src: url(assets/fonts/NotoSansSC-VF.ttf) format("truetype"); font-weight: 100 900; }\n  '
if 'NotoSansSC-VF' not in h: h=h.replace('@font-face', ff+'@font-face', 1)
open(p,'w',encoding='utf-8').write(h)
PY
tail -n 20 $P/build/build.log
