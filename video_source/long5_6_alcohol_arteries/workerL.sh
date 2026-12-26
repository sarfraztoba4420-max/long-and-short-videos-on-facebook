#!/bin/bash
# workerL.sh <seconds to wait for new jobs>: first any Short scenes that are left, then the scenes of the two long videos (alcohol first)
S=/tmp/claude-0/s/403302907423/scratchpad; $S/wk3/worker.sh 6; cd $S/lng; idle=0; mkdir -p locks log
while [ $idle -lt ${1:-300} ]; do
  got=0
  while read -r n k r; do
    [ -z "$n" ] && continue
    if mkdir locks/$n 2>/dev/null; then got=1; [ -f f/$n/meta.json ] || python3 -I R.py $n meta >> log/$n.log 2>&1; python3 -I R.py $n 0:9999:$k $r 5 f >> log/$n.log 2>&1; grep -h "TIME\|rror" log/$n.log | tail -1 >> log/all.txt; touch locks/$n/done; break; fi
  done < <(cat dry/q.txt age/q.txt)
  if [ $got = 0 ]; then sleep 5; idle=$((idle+5)); else idle=0; fi
done
echo "worker finished"
