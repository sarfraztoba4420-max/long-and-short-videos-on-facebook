cd /tmp/claude-0/s/403302907423/scratchpad/cig
until grep -q ALLDONE runA.log && grep -q ALLDONE runB.log && grep -q ALLDONE runC.log; do sleep 5; grep -qE "Error|Traceback" run?.log && break; done; grep -hE "TIME|ALLDONE|Error" run?.log | tail -12; for n in cig beat now day1 risk seats plaque; do echo $n $(ls f/$n | wc -l); done; date
