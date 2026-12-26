cd /tmp/claude-0/s/403302907423/scratchpad/wk4
while pgrep -f "w3.sh sock" >/dev/null; do sleep 5; done
for n in $(cat log/redo0.txt); do mv f/$n/0000.png log/old0_$n.png; python3 -I R.py $n 0:1:1 576x1024 3 f > log/r0_$n.log 2>&1; done &
./w3.sh "fat sugar" & sleep 3; ./w3.sh "fat sugar" & wait
