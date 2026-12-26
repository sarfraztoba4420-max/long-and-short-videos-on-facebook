#!/bin/bash
# export.sh <video> <output name>: four parts at the same time, joined, voice level set to -14 LUFS, phone copy
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; v=$1; O=/home/user/YouTube_Pilot/$2; mkdir -p seg out
for k in ${SEG:-0 1 2 3}; do python3 v.py $v seg $k 4 & done; wait
for k in 0 1 2 3; do echo "file '$v$k.mp4'"; done > seg/$v.txt
L=$(ffmpeg -hide_banner -nostats -i aud/${v%_t}.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$L" | python3 -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -f concat -safe 0 -i seg/$v.txt -i aud/${v%_t}.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=192000,alimiter=limit=0.72:attack=1:release=60:level=disabled,aresample=48000" -c:a aac -aac_tns 0 -b:a 192k -shortest -movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709 $O.mp4
ls -la $O.mp4 | awk '{print $5,$9}'
