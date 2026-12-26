cd /tmp/claude-0/s/403302907423/scratchpad/wk4; o=tt_$RANDOM; r=$(timeout 60 python3 -I R.py $1 $2 $3 $4 $o 2>&1 | grep TIME); echo "$* -> $r"; rm -rf $o
