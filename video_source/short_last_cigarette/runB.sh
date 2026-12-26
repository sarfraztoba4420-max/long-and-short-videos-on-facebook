cd /tmp/claude-0/s/403302907423/scratchpad/cig
for o in 0 1; do python3 -I scene.py risk $o:214:2; python3 -I scene.py seats $o:166:2; python3 -I scene.py plaque $o:178:2; echo PASS$o; done
echo ALLDONE
