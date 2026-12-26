#!/bin/bash
# waits for process $1 (label positions of the alcohol video), then makes those that are still missing for both videos
cd /tmp/claude-0/s/403302907423/scratchpad/lng
while kill -0 $1 2>/dev/null; do sleep 4; done
for s in $(cut -d' ' -f1 dry/q.txt age/q.txt | sort -u); do [ -f f/$s/meta.json ] || echo $s; done > need.txt; echo "to do: $(wc -l < need.txt)"; ./metas.sh 3 $(cat need.txt); for s in $(cut -d' ' -f1 dry/q.txt age/q.txt | sort -u); do [ -f f/$s/meta.json ] || echo "missing $s"; done; date -u
