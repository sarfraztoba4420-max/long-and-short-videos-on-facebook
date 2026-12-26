#!/bin/bash
# tst.sh "<shot frame> ..." : small widescreen test stills
cd /tmp/claude-0/s/403302907423/scratchpad/day; for q in "$@"; do set -- $q; python3 -I L.py $1 $2:$(($2+1)):1 512x288 3 t >> t.log 2>&1; done
