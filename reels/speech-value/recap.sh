#!/bin/bash
# Cover the original burned-in captions with a dark gradient and burn one clean caption line.
set -e; cd "$(dirname "$0")"
python3 subs.py >/dev/null
ffmpeg -v error -y -i "finals/勇敢说出自己的价值-90秒.mp4" -i assets/cover.png \
 -filter_complex "[0:v][1:v]overlay=0:0:enable='lt(t,90.2)',ass=build/caps.ass[v]" -map "[v]" -map 0:a \
 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -profile:v high -c:a copy -movflags +faststart \
 "finals/勇敢说出自己的价值-90秒-新字幕.mp4"
