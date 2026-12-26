# after the export: make a copy under Buffer's 100 MB limit where needed (two-pass, same sound)
cd /tmp/claude-0/s/403302907423/scratchpad/tt; O=/home/user/YouTube_Pilot/TikTok_Long
while ! grep -q ALLDONE all.log; do sleep 10; done
enc(){ f=$1; s=$(stat -c %s $f); u=${f%.mp4}_upload.mp4; [ $s -le 104857600 ] && { echo "ok $f $s" >> upl.log; return; }
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); a=$(ffprobe -v error -select_streams a:0 -show_entries stream=bit_rate -of csv=p=0 $f); b=$(python3 -c "print(int(98.5e6*8/$d-$a-6000))"); p=/tmp/claude-0/s/403302907423/scratchpad/tt/pass_$(basename $f .mp4)
 C="-c:v libx264 -preset medium -b:v $b -maxrate $((b*3)) -bufsize $((b*4)) -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -threads 2"
 nice -n 5 ffmpeg -v error -y -i $f $C -pass 1 -passlogfile $p -an -f null /dev/null && nice -n 5 ffmpeg -v error -y -i $f $C -pass 2 -passlogfile $p -c:a copy -movflags +faststart $u; rm -f $p*; echo "made $u $(stat -c %s $u) video $b" >> upl.log; }
enc $O/1_Heart_Attack_TikTok.mp4 & enc $O/2_Blood_Pressure_TikTok.mp4 & wait; enc $O/3_24_Hours_TikTok.mp4 & enc $O/4_Walk_30_Minutes_TikTok.mp4 & wait; echo UPLDONE >> upl.log
