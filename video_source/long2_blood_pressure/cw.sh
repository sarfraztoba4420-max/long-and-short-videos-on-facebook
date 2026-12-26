# compose worker: claims segments listed in $1
cd /tmp/claude-0/s/403302907423/scratchpad/bp
for k in $1; do mkdir lock/$k 2>/dev/null || continue; s=$(date +%s); nice python3 compose.py seg $k 16 > lock/$k/log 2>&1; echo "$k exit $? $(( $(date +%s)-s ))s" >> cw.log; done
