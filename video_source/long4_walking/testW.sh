#!/bin/bash
# testW.sh <n of m> : quick look at three frames of every shot
cd /tmp/claude-0/s/403302907423/scratchpad/walk; i=0
while read -r n k r; do i=$((i+1)); [ $((i % $2)) = $1 ] || continue
  F=$(python3 -c "import json;q=json.load(open('shots.json'))['$n'];f=round(q['dur']*24);print(f'0:{f-1}:{max(1,(f-3)//2)}')")
  S=512x288; [ "$r" = 384x576 ] && S=192x288
  python3 -I R.py $n $F $S 2 tst > log/$n.t 2>&1; grep -h "TIME\|rror" log/$n.t | tail -1
done < qW.txt
