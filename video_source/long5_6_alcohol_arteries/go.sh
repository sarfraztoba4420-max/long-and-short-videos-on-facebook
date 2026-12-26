#!/bin/bash
# go.sh : clears unfinished locks and starts two render workers
S=/tmp/claude-0/s/403302907423/scratchpad; for d in $S/wk3/locks/*/ $S/lng/locks/*/; do [ -d "$d" ] && { [ -f "$d/done" ] || rmdir "$d"; }; done; chmod +x $S/wk3/*.sh $S/lng/*.sh; echo 10 > /proc/self/autogroup 2>/dev/null
$S/lng/workerL.sh 300 & sleep 12; $S/lng/workerL.sh 300 & wait; date -u
