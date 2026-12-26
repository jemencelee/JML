#!/usr/bin/env bash
# 准备 assets/（不进 git）。用法：./prep.sh 跳操.mov 合照1.jpg 合照2.jpg 合照3.jpg
set -e
cd "$(dirname "$0")"
F=~/.claude/skills/effects/fonts
mkdir -p assets/fonts
ffmpeg -v error -y -i "$1" -vf "scale=1280:720:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=30" \
  -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -g 15 -c:a aac -b:a 192k assets/dance.mp4
cp "$2" assets/p1.jpg; cp "$3" assets/p2.jpg; cp "$4" assets/p3.jpg
cp $F/NotoSerifSC-VF.ttf $F/NotoSansSC-VF.ttf assets/fonts/
