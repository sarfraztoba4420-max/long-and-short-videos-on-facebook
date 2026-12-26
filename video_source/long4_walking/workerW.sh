#!/bin/bash
# workerW.sh <seconds to wait for new jobs>: walking video shots from qW.txt (shot step size). Starts only when the "24 hours" shots are all taken and fewer than two renders run
cd /tmp/claude-0/s/403302907423/scratchpad/walk; idle=0; mkdir -p locks log
active(){ local a=0 d; for d in ../day/locks/* locks/*; do [ -d "$d" ] && [ ! -f "$d/done" ] && a=$((a+1)); done; echo $a; }
left(){ while read -r n k; do [ -z "$n" ] || [ -d ../day/locks/$n ] || echo 1; done < ../day/qL.txt | wc -l; }
sleep $((RANDOM%4+${2:-0}))
while [ $idle -lt ${1:-900} ]; do
  if [ "$(left)" -gt 0 ] || [ "$(active)" -ge 2 ]; then sleep 5; continue; fi
  got=0
  while read -r n k r; do
    [ -z "$n" ] && continue
    if mkdir locks/$n 2>/dev/null; then got=1; python3 -I R.py $n meta >> log/$n.log 2>&1; python3 -I R.py $n 0:9999:$k $r 5 f >> log/$n.log 2>&1; grep -h "TIME\|rror" log/$n.log | tail -1 >> log/all.txt; touch locks/$n/done; break; fi
  done < qW.txt
  if [ $got = 0 ]; then sleep 5; idle=$((idle+5)); else idle=0; fi
done
echo "walking worker finished"
