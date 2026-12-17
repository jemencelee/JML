#!/usr/bin/env bash
# 准备 assets/（不进 git）：放大原片、字体、音效
# 用法：./prep.sh <原片.mov>
set -e
cd "$(dirname "$0")"
L=~/.claude/skills/ghost-editor/library; F=~/.claude/skills/effects/fonts
mkdir -p assets/fonts assets/sfx
ffmpeg -v error -y -i "$1" -vf "scale=1080:1440:flags=lanczos,unsharp=5:5:0.6:5:5:0" \
  -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -g 30 -c:a aac -b:a 192k assets/clip.mp4
cp $F/NotoSerifSC-VF.ttf $F/NotoSansSC-VF.ttf assets/fonts/
cp $L/sfx/ding-1.wav assets/sfx/
