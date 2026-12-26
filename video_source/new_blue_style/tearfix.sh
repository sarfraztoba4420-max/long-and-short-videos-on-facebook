#!/bin/bash
# tearfix.sh <shot> : renders the real frame wherever the computed in-between frame would look torn
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; n=$1; [ -e tear/$n.ok ] && exit; mkdir -p tear; mkdir tear/$n.lock 2>/dev/null || exit; export OMP_NUM_THREADS=2
r=$(python3 -c "import json;print(json.load(open('shots.json'))['$n']['res'])"); L=$(python3 tear1.py $n); echo "$n torn: $L" >> log/tear.txt; ok=1
for q in $L; do nice -n 5 python3 -I R.py $n $q $r 5 f >> log/t_$n.log 2>&1 || ok=0; done
[ $ok = 1 ] && touch tear/$n.ok; rmdir tear/$n.lock
