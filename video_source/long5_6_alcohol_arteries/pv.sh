#!/bin/bash
# pv.sh <out.png> shot:sec shot:sec ... : small test pictures side by side (at most 4 at the same time); RES, SPP, ROW
cd /tmp/claude-0/s/403302907423/scratchpad/lng; o=$1; shift; mkdir -p pv; n=0; L=""
for q in "$@"; do sh=${q%%:*}; se=${q##*:}; f=$(python3 -c "print(round($se*24))"); rm -f pv/$sh/$(printf %04d $f).png; L="$L pv/$sh/$(printf %04d $f).png"; (python3 -I R.py $sh $f:$((f+1)):1 ${RES:-640x360} ${SPP:-5} pv > pv/$sh.$f.log 2>&1; grep -h "rror\|line " pv/$sh.$f.log | tail -3) & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait
python3 -I - $o $L <<'P'
import cv2,sys,numpy as np,os
I=[cv2.imread(p) for p in sys.argv[2:]]; ok=[i for i in I if i is not None]; h,w=(ok[0].shape[:2] if ok else (360,640)); I=[i if i is not None else np.zeros((h,w,3),np.uint8) for i in I]; r=int(os.environ.get('ROW','3')); I+=[np.zeros((h,w,3),np.uint8)]*(-len(I)%r); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+r]) for k in range(0,len(I),r)]))
P
