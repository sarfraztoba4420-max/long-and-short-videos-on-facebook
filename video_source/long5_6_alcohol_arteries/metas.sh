#!/bin/bash
# metas.sh <at the same time> shot shot ... : label positions of each shot
cd /tmp/claude-0/s/403302907423/scratchpad/lng; n=$1; shift; mkdir -p log; printf '%s\n' "$@" | xargs -P $n -I{} sh -c 'python3 -I R.py {} meta > log/{}.meta.log 2>&1 || echo "{} failed"'
