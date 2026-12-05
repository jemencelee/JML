#!/usr/bin/env bash
# 准备 assets/（不进 git）：照片、字体、配乐、音效
set -e
cd "$(dirname "$0")"
R=../../文案/照片; L=~/.claude/skills/ghost-editor/library; F=~/.claude/skills/effects/fonts
mkdir -p assets/fonts assets/sfx
cp "$R/侧身微笑.jpg" assets/p1.jpg
cp "$R/坐姿-低头.jpg" assets/p2.jpg
cp "$R/手放胸口.jpg" assets/p3.jpg
cp "$R/近照-手托颈.jpg" assets/p4.jpg
cp "$R/站姿-黑旗袍.jpg" assets/p5.jpg
cp $F/NotoSerifSC-VF.ttf $F/NotoSansSC-VF.ttf assets/fonts/
cp $L/music/silent-descent.mp3 assets/music.mp3
for s in cc0-swell-short cinematic-drone-swell ding-1 send-swoosh; do cp $L/sfx/$s.wav assets/sfx/; done
