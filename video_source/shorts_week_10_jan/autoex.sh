#!/bin/bash
# autoex.sh <video> <output>: waits until all scenes exist, exports and checks
cd /tmp/claude-0/s/403302907423/scratchpad/wk3; echo 0 > /proc/self/autogroup; until python3 ready.py $1 | grep -q READY; do sleep 5; done; ./export.sh $1 $2 > ex_$1.txt 2>&1; ./chkall.sh $1 $2; date -u
