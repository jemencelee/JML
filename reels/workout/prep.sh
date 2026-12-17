#!/usr/bin/env bash
# 准备 assets/（不进 git）：从 5 段原片切出 6 个镜头（1080x1920，无声），字体、音乐
# 用法：./prep.sh 走路.mov 划船.mov 跳跃.mov 滑雪机.mov 抛球.mov
set -e
cd "$(dirname "$0")"
L=~/.claude/skills/ghost-editor/library; F=~/.claude/skills/effects/fonts
mkdir -p assets/fonts
cut() { # 源 开始 长度 输出
  ffmpeg -v error -y -ss "$2" -i "$1" -t "$3" -an \
    -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5:5:5:0,fps=30" \
    -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -g 15 "assets/$4.mp4"
}
cut "$1" 0.6 3.95 s1
cut "$2" 2.0 3.07 s2
cut "$3" 0.8 2.04 s3
cut "$3" 8.4 4.60 s4
cut "$4" 3.0 3.58 s5
cut "$5" 0.4 7.15 s6
cp $F/NotoSerifSC-VF.ttf $F/NotoSansSC-VF.ttf assets/fonts/
cp $L/music/brainiac.mp3 assets/music.mp3
