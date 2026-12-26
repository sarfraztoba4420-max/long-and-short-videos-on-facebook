#!/bin/bash
# chkall.sh <video key> <output name>: picture/sound checks, speech check, contact sheet (every 1.25 s)
cd /tmp/claude-0/s/403302907423/scratchpad/wk3; O=/home/user/YouTube_Pilot/Shorts_3D/$2.mp4
python3 chk.py $O > c_$1.txt 2>&1 & K=$1 python3 hear.py $O > h_$1.txt 2>&1 & ffmpeg -v error -y -i $O -vf "fps=0.8:start_time=0.4,scale=270:480,tile=13x3" -frames:v 1 sh_$1.png & wait; cat c_$1.txt; tail -n 1 h_$1.txt | cut -c1-700; ls -la $O sh_$1.png | awk '{print $5,$9}'
