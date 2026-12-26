cd /tmp/claude-0/s/403302907423/scratchpad/bp
# waits for the artery queue, then renders whatever is listed in queue.txt, one shot at a time, until END appears
while ! grep -q "DONE art.py" runA.log; do sleep 5; done
n=1; while true; do l=$(sed -n "${n}p" queue.txt); if [ -z "$l" ]; then sleep 5; continue; fi; [ "$l" = END ] && break; bash runA.sh $l; n=$((n+1)); done; echo QUEUE_DONE
