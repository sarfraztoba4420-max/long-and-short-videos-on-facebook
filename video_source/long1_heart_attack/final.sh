cd /tmp/claude-0/s/403302907423/scratchpad/long
python3 -I hshots.py blockturn anim > log_bt.txt 2>&1; echo blockturn $(ls shots/blockturn | wc -l)
python3 -I compose.py > compose.log 2>&1; tail -1 compose.log; python3 -I freeze.py
L=/home/user/YouTube_Pilot/LongForm; O=$L/1_Heart_Attack_3D.mp4
ffmpeg -v error -y -i $O -vf scale=1280:720 -c:v libx264 -preset medium -b:v 420k -pass 1 -passlogfile p -an -f null /dev/null && ffmpeg -v error -y -i $O -vf scale=1280:720 -c:v libx264 -preset medium -b:v 420k -pass 2 -passlogfile p -c:a aac -b:a 96k $L/1_Heart_Attack_3D_fixed_720p.mp4
ls -l $L/*.mp4
ffmpeg -v error -y -i $O -vf "fps=1/17,scale=384:-1,tile=5x5" -frames:v 1 full_grid.png
