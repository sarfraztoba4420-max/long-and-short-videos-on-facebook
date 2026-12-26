cd /tmp/claude-0/s/403302907423/scratchpad/bp
while read sc s r; do python3 -I $sc $s $r 2>&1 | grep -E "TIME|Error|line [0-9]"; done < ex1.txt; echo EX1DONE
