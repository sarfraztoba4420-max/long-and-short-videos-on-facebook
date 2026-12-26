cd /tmp/claude-0/s/403302907423/scratchpad/cig
for o in 0 1; do python3 -I scene.py beat $o:81:2; python3 -I scene.py now $o:160:2; python3 -I scene.py day1 $o:101:2; echo PASS$o; done
python3 -I scene.py cig 1:84:2; echo ALLDONE
