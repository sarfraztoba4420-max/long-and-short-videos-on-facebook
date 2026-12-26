# t.sh shot frame [size] [spp]: one quick test picture
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; rm -f pv/$1/$(printf %04d $2).png; python3 -I R.py $1 $2:$(($2+1)):1 ${3:-432x768} ${4:-4} pv 2>&1 | grep -i "error\|TIME\|assert\|line [0-9]" | tail -4
