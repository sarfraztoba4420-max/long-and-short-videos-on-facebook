cd /tmp/claude-0/s/403302907423/scratchpad/cig
until grep -q ALLDONE runA.log; do sleep 5; done; python3 -I scene.py seats 0:166:2; echo ALLDONE
