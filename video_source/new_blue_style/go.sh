#!/bin/bash
# go.sh : after a restart: free the unfinished shots, drop broken frames, start two workers on everything left
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; pgrep -f "^/bin/bash ./worker.sh" >/dev/null && { echo running; exit; }
A="nrg key lpa stk cig slp sit sod stn clo hol val pac sock stand cut vein skip"
rm -rf tear/*.lock; for v in $A; do for d in locks/$v[0-9]*; do [ -d $d ] && [ ! -e $d/done ] && { n=$(basename $d); rmdir $d; echo "again $n"; ls -t f/$n/0*.png 2>/dev/null | head -2 | xargs -r rm -f; }; done; done
for k in 1 2; do setsid nohup ./worker.sh "$A" > log/w$k.out 2>&1 < /dev/null & done; sleep 3; pgrep -f worker.sh | wc -l
setsid nohup ./auto.sh > log/auto.out 2>&1 < /dev/null &
