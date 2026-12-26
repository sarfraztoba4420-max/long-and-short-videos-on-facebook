cd /tmp/claude-0/s/403302907423/scratchpad/bp
[ -f e4meta.ok ] || { python3 -I pshots.py e4 meta 2>&1 | grep -E "META|Error" && touch e4meta.ok; }
for s in n1 n7 h8 c6 l1 l10 e1 e3 e4 e5 z1 z2 z3; do
  st=$(python3 -I -c "import json;print(next(x['step'] for x in json.load(open('/tmp/claude-0/s/403302907423/scratchpad/bp/timeline.json'))['shots'] if x['name']=='$s'))")
  python3 -I pshots.py $s 0:9999:$st 2>&1 | grep -E "TIME|Error|line [0-9]"
done; echo ALLDONE
