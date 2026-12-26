#!/bin/bash
# job.sh script shot step : render one shot at full size (skips frames that already exist)
cd /tmp/claude-0/s/403302907423/scratchpad/wk2; python3 -I $1 $2 0:9999:$3 576x1024 ${4:-5} f >> log/$2.log 2>&1; grep -h "TIME\|rror" log/$2.log | tail -1 >> log/all.txt
