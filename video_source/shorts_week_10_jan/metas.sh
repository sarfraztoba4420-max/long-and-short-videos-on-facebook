#!/bin/bash
# label positions for every shot that has none yet (no pictures are rendered)
cd /tmp/claude-0/s/403302907423/scratchpad/wk3; echo 10 > /proc/self/autogroup 2>/dev/null
grep -v '^$' q1.txt | while read -r s n k r; do [ -s f/$n/meta.json ] || echo "$s $n"; done | xargs -P 2 -L 1 bash -c 'timeout 200 python3 -I $0 $1 meta 576x1024 > log/meta_$1.log 2>&1 || echo "failed $1"'
echo "metas finished $(ls f/*/meta.json | wc -l)"
