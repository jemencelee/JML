#!/bin/bash
# Ending: drop the cut-off half sentence after "美丽绽放" (8.708s) and replay only
# "秘密就在这3瓶！" from the opening (frames 27-54, 1.083-2.25s, lip-synced), then hold 8 frames.
# usage: splice.sh <patched frames dir> <original clip> <out.mp4>
set -e
OUT_FR=$1; SRC=$2; DST=$3
SEQ=$(mktemp -d)
n=0; for i in $(seq 1 209) $(seq 27 54) 54 54 54 54 54 54 54 54; do n=$((n+1)); ln -s "$(realpath $OUT_FR)/$(printf %03d $i).png" "$SEQ/$(printf %03d $n).png"; done
ffmpeg -v error -y -framerate 24 -i "$SEQ/%03d.png" -i "$SRC" -filter_complex \
 "[1:a]atrim=0:8.708,asetpts=PTS-STARTPTS,afade=t=out:st=8.688:d=0.02[a1];[1:a]atrim=1.0833:2.25,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,apad=pad_dur=0.333,afade=t=out:st=1.27:d=0.23[a2];[a1][a2]concat=n=2:v=0:a=1[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$DST"
rm -rf "$SEQ"
