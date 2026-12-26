#!/bin/bash
# seen.sh <height> <shots...> : contact sheet of every test picture of these shots
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; h=$1; shift; a=""; for s in "$@"; do for f in pv/$s/0*.png; do [ -e $f ] && a="$a $s:$(basename $f .png)"; done; done; python3 see.py $h $a
