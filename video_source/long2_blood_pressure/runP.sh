cd /tmp/claude-0/s/403302907423/scratchpad/bp
for s in h1 h2 h4 h5 h6 w1 f0 f1 f2 f3 f4 f5 f6 f7 f8 f9 n1 n7 h8 c6 l1 l10 e1 e3 e4 e5 z1 z2 z3; do
  st=$(python3 -I -c "import json;print(next(x['step'] for x in json.load(open('timeline.json'))['shots'] if x['name']=='$s'))")
  python3 -I pshots.py $s meta 2>&1 | grep -E "META|Error"; python3 -I pshots.py $s 0:9999:$st 2>&1 | grep -E "TIME|Error|line [0-9]"
done; echo ALLDONE
