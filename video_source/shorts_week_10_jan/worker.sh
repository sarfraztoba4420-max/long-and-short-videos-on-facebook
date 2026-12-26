#!/bin/bash
# worker.sh <seconds to wait for new jobs> : takes jobs from q1.txt one at a time (a lock folder per shot stops two workers taking the same shot)
cd /tmp/claude-0/s/403302907423/scratchpad/wk3; idle=0
while [ $idle -lt ${1:-60} ]; do
  got=0
  while read -r s n k r; do
    [ -z "$n" ] && continue
    if mkdir locks/$n 2>/dev/null; then got=1; ./job.sh $s $n $k $r; python3 -I $s $n meta 576x1024 >> log/$n.log 2>&1; touch locks/$n/done; break; fi
  done < q1.txt
  if [ $got = 0 ]; then sleep 5; idle=$((idle+5)); else idle=0; fi
done
echo "worker finished"
