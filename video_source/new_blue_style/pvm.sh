#!/bin/bash
# pvm.sh "<shot names>" : one quick test picture (60%) of each named shot, two at a time
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; export OMP_NUM_THREADS=2
python3 - $1 <<'P' > log/pvm_$$.lst
import json,sys
Q=json.load(open('shots.json')); U=json.load(open('timeline.json'))['shots']
for x in U:
    if x['name'] in sys.argv[1:] or x['video'] in sys.argv[1:]: n=int(x['dur']*24); print(x['name'],int(n*.35),int(n*.85))
P
xargs -P ${PP:-2} -L 1 bash -c 'rm -rf pv/$0; timeout 280 python3 -I R.py $0 $1:$(($2+1)):$(($2-$1)) 360x640 3 pv > log/pv_$0.log 2>&1 || true; grep -h "Error\|line [0-9]" log/pv_$0.log | tail -2 | sed "s/^/$0 /"' < log/pvm_$$.lst
