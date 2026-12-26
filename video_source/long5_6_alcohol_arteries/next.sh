#!/bin/bash
# waits until the running long-video workers have ended, then carries on (nothing to do if all is finished)
cd /tmp/claude-0/s/403302907423/scratchpad/lng
while [ "$(ps -eo args= | grep -c '^/bin/bash [^ ]*workerL\.sh')" != 0 ]; do sleep 2; done
sleep 4; ps -eo pid,args | grep "^ *[0-9]* python3 -I R.py"; date -u; ./go.sh
