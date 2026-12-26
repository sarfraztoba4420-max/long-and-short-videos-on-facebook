#!/bin/bash
# workerL.sh <seconds to wait for new jobs> : renders the widescreen shots listed in qL.txt (shot step), one at a time per worker
cd /tmp/claude-0/s/403302907423/scratchpad/day; idle=0
while [ $idle -lt ${1:-60} ]; do
  got=0
  while read -r n k; do
    [ -z "$n" ] && continue
    if mkdir locks/$n 2>/dev/null; then got=1; python3 -I L.py $n meta >> log/$n.log 2>&1; python3 -I L.py $n 0:9999:$k 1024x576 5 f >> log/$n.log 2>&1; grep -h "TIME\|rror" log/$n.log | tail -1 >> log/all.txt; touch locks/$n/done; break; fi
  done < qL.txt
  if [ $got = 0 ]; then sleep 5; idle=$((idle+5)); else idle=0; fi
done
echo "widescreen worker finished"
