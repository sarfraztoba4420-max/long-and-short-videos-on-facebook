#!/bin/bash
# autoL.sh dry|age <N> <long name> <tall name>: waits for all frames, then the full export
cd /tmp/claude-0/s/403302907423/scratchpad/lng; until python3 readyL.py $1 | grep -q READY; do sleep 10; done; ./xfin.sh "$@"
