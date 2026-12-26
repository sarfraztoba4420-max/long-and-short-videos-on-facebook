#!/bin/bash
# xfin.sh dry|age <N for tall.py> <long name> <tall name>: wide export, then the FOLLOW-button source and the tall TikTok version (4 parts at a time), then size check
S=/tmp/claude-0/s/403302907423/scratchpad; v=$1; N=$2; O=/home/user/YouTube_Pilot/TikTok_Long/$4; echo 0 > /proc/self/autogroup 2>/dev/null
cd $S/lng; export XF=f; echo "wide $(date -u +%T)"
$S/expL.sh lng/$v ../v_$v.py $v.wav $3 12 4 || exit 1
echo "follow source $(date -u +%T)"; mkdir -p $v/segF; cd $v
cp seg/[0-9][0-9].mp4 segF/   # only the parts with the follow moments need a new picture
P=$(python3 -c "
import json; t=json.load(open('timeline.json')); F=dict(dry=('cd3','ch1'),age=('sp2','sp4'))['$v']; T=t['total']; L=[(s.get('t0',s.get('start')),s['dur']) for s in t['shots'] if s['name'] in F]; assert len(L)==2
print(' '.join(str(k) for k in range(12) if any(a<T*(k+1)/12 and a+d>T*k/12 for a,d in L)))"); echo "parts $P"
echo $P | tr ' ' '\n' | FOLLOWWORD=FOLLOW SEGD=segF xargs -P 4 -I{} python3 ../v_$v.py seg {} 12 || exit 1
for k in $(seq 0 11); do printf "file '%02d.mp4'\n" $k; done > segF/list.txt; ffmpeg -v error -y -f concat -safe 0 -i segF/list.txt -c copy tall_src.mp4
echo "tall $(date -u +%T)"; cd $S/tt; seq 0 11 | xargs -P 4 -I{} python3 -I tall.py $N seg {} 12 || exit 1
for k in $(seq 0 11); do printf "file '%d_%02d.mp4'\n" $N $k; done > seg/l$N.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/l$N.txt -i $S/lng/$v/seg/a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709 $O.mp4
s=$(stat -c %s $O.mp4); if [ $s -gt 104000000 ]; then d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O.mp4); b=$(python3 -c "print(int(98.5e6*8/$d-198000))"); C="-c:v libx264 -preset medium -b:v $b -maxrate $((b*3)) -bufsize $((b*4)) -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv"; ffmpeg -v error -y -i $O.mp4 $C -pass 1 -passlogfile seg/p$N -an -f null /dev/null && ffmpeg -v error -y -i $O.mp4 $C -pass 2 -passlogfile seg/p$N -c:a copy -movflags +faststart ${O}_upload.mp4; fi; ls -la $O*.mp4; echo "ALLDONE $(date -u +%T)"
