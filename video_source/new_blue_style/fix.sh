#!/bin/bash
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; export OMP_NUM_THREADS=2; mkdir -p lockx
while read n; do case $n in sugar*) [ -e locks/$n/done ] || { mkdir -p locks; mkdir locks/$n 2>/dev/null || until [ -e locks/$n/done ]; do sleep 5; done; } ;; esac
mkdir lockx/$n 2>/dev/null || continue; r=$(python3 -c "import json;print(json.load(open('shots.json'))['$n']['res'])"); q=2; case $n in fat*|sugar*) ;; *) q=3;; esac
python3 -I R.py $n 0:9999:1 $r $q f > log/x_$n.log 2>&1; [ -e f/$n/meta.json ] || python3 -I R.py $n meta $r > log/m_$n.log 2>&1; mkdir -p locks/$n; touch locks/$n/done; echo $n >> log/fixed.txt; done < fix.txt; echo ALL >> log/fixed.txt
