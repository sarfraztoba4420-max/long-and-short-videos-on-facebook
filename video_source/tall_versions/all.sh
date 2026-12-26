cd /tmp/claude-0/s/403302907423/scratchpad/tt; F=/home/user/YouTube_Pilot/LongForm; O=/home/user/YouTube_Pilot/TikTok_Long; mkdir -p $O
nm=(x 1_Heart_Attack 2_Blood_Pressure 3_24_Hours 4_Walk_30_Minutes); sr=(x 1_Heart_Attack_FINAL_1080p 2_High_Blood_Pressure_3D_1080p 3_24_Hours_Inside_Your_Body_1080p 4_Walk_30_Minutes_A_Day_1080p)
for n in 1 2 3 4; do t0=$(date +%s); for k in 0 1 2 3; do nice -n 5 python3 -I tall.py $n seg $k 4 & done; wait
 for k in 0 1 2 3; do echo "file 'seg/${n}_0$k.mp4'"; done > l$n.txt; o=$O/${nm[$n]}_TikTok.mp4
 if [ $n = 1 ]; then A="-af afade=t=out:st=415.90:d=0.25 -c:a aac -b:a 192k -aac_tns 0 -t 416.20"; else A="-c:a copy -shortest"; fi
 ffmpeg -v error -y -f concat -safe 0 -i l$n.txt -i $F/${sr[$n]}.mp4 -map 0:v -map 1:a -c:v copy $A -movflags +faststart $o; echo "$n $(( $(date +%s)-t0 ))s $(stat -c %s $o) $(ffprobe -v error -show_entries format=duration -of csv=p=0 $o)"; done; echo ALLDONE
