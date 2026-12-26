#!/bin/bash
# worker.sh <video list> : renders every shot of the listed videos at full size; a lock folder per shot stops two workers taking the same shot; frames that exist are skipped
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; mkdir -p locks f log; export OMP_NUM_THREADS=2
for v in $1; do python3 -c "
import json,sys; Q=json.load(open('shots.json')); T=json.load(open('timeline.json')); [print(x['name'],Q[x['name']]['step']) for x in T['shots'] if x['video']=='$v']" > log/list_$v.$$; while read n k; do
  if mkdir locks/$n 2>/dev/null; then for try in 1 2; do r=$(python3 -c "import json;print(json.load(open('shots.json'))['$n']['res'])"); nice -n 5 python3 -I R.py $n 0:9999:$k $r 2 f > log/$n.log 2>&1 && break; done; [ -e f/$n/meta.json ] || python3 -I R.py $n meta $r > log/m_$n.log 2>&1; touch locks/$n/done; grep -h TIME log/$n.log | tail -1 >> log/all.txt; fi
done < log/list_$v.$$; done; echo "worker $$ finished" >> log/all.txt
