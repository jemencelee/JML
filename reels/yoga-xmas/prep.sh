#!/usr/bin/env bash
# 准备 assets/（不进 git）。用法：./prep.sh 8809.jpg 8807.jpg 8805.jpg 8811.jpg 8810.jpg
set -e
cd "$(dirname "$0")"
L=~/.claude/skills/ghost-editor/library; F=~/.claude/skills/effects/fonts
mkdir -p assets/fonts
i=0; for p in "$@"; do i=$((i+1)); cp "$p" assets/p$i.jpg; done
cp $F/NotoSerifSC-VF.ttf $F/NotoSansSC-VF.ttf assets/fonts/
cp $L/music/happy-times.mp3 assets/music.mp3
