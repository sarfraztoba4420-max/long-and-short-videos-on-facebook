#!/bin/bash
# prev.sh <script> <out.png> shot:sec shot:sec ... : small test pictures, side by side (at most 4 at the same time)
cd /tmp/claude-0/s/403302907423/scratchpad/wk3; s=$1; o=$2; shift 2; mkdir -p pv; n=0; L=""
for q in "$@"; do sh=${q%%:*}; se=${q##*:}; f=$(python3 -c "print(round($se*24))"); rm -f pv/$sh/$(printf %04d $f).png; L="$L pv/$sh/$(printf %04d $f).png"; (python3 -I $s $sh $f:$((f+1)):1 ${RES:-360x640} ${SPP:-5} pv > pv/$sh.$f.log 2>&1; grep -h "rror\|line " pv/$sh.$f.log | tail -3) & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait
python3 -I - $o $L <<'P'
import cv2,sys,numpy as np
I=[cv2.imread(p) for p in sys.argv[2:]]; h=max(i.shape[0] for i in I if i is not None); I=[i if i is not None else np.zeros((h,360,3),np.uint8) for i in I]; r=int(__import__('os').environ.get('ROW','8')); R=[np.hstack(I[k:k+r]) for k in range(0,len(I),r)]; w=max(x.shape[1] for x in R); cv2.imwrite(sys.argv[1],np.vstack([np.pad(x,((0,0),(0,w-x.shape[1]),(0,0))) for x in R]))
P
