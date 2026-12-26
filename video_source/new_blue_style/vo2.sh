cd /tmp/claude-0/s/403302907423/scratchpad/wk4
while pgrep -f "vo.py (fat|sugar)" >/dev/null; do sleep 2; done
python3 -I vo.py fat > log/vo3 2>&1 & python3 -I vo.py sugar > log/vo4 2>&1 & wait
