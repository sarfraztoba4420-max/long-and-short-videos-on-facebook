cd /tmp/claude-0/s/403302907423/scratchpad/bp
# usage: runA.sh script shot shot ...
sc=$1; shift
for s in "$@"; do st=$(python3 -I -c "import json;print(next(x['step'] for x in json.load(open('timeline.json'))['shots'] if x['name']=='$s'))")
  [ -f f/$s/meta.json ] || python3 -I $sc $s meta 2>&1 | grep -E "META|Error"; python3 -I $sc $s 0:9999:$st 2>&1 | grep -E "TIME|Error|line [0-9]"; done; echo DONE $sc
