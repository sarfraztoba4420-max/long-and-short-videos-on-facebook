cd /tmp/claude-0/s/403302907423/scratchpad/long
for s in rupture stent grow healthy; do python3 -I ashots.py $s anim > log_$s.txt 2>&1; echo done $s $(ls shots/$s | wc -l); done
for s in turn cor block; do python3 -I hshots.py $s anim > log_$s.txt 2>&1; echo done $s $(ls shots/$s | wc -l); done
