cd /tmp/claude-0/s/403302907423/scratchpad/bp
for s in "$@"; do n=$(python3 -I -c "import json;print(round(24*next(x['dur'] for x in json.load(open('timeline.json'))['shots'] if x['name']=='$s')))"); st=$(( (n-2)/2 )); python3 -I pshots.py $s 1:$((n)):$st 400x225 4 prev 2>&1 | grep -E "Error|line [0-9]" ; done
