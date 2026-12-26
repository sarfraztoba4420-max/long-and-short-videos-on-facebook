#!/bin/bash
# pvall.sh <video> [n of m] : two quick test pictures of every shot (30% and 78%)
cd /tmp/claude-0/s/403302907423/scratchpad/wk4
python3 - "$1" ${2:-0} ${3:-1} <<'P' | while read n a b s r; do rm -rf pv/$n; timeout 280 python3 -I R.py $n $a:$b:$s $r 3 pv > log/pv_$n.log 2>&1 || true; grep -h "Error\|line [0-9]" log/pv_$n.log | tail -2 | sed "s/^/$n /"; done
import json,sys,os
T=json.load(open('timeline.json')); v,i,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[x for x in T['shots'] if x['video']==v]
ON=os.environ.get("ONLY","").split()
for k,x in enumerate(L):
    if ON and x["name"] not in ON: continue
    if k%m!=i: continue
    n=int(x['dur']*24); a=int(n*.30); b=int(n*.78); print(x['name'],a,b+1,max(1,b-a),'360x640' if v not in('fat','sugar') else '512x288')
P
