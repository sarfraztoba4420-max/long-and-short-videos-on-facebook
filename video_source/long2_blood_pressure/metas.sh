cd /tmp/claude-0/s/403302907423/scratchpad/bp
m(){ sc=$1; shift; for s in "$@"; do [ -f f/$s/meta.json ] || python3 -I $sc $s meta 2>&1 | grep -E "META|Error|line [0-9]"; done; }
m slab.py slab1 slab2 slab3 osc & m art.py burst thick fluid relax; wait
m organs.py body heart brain kidney body2 kidney2 & m micro.py glom eye fundus; m people.py crowd walk; m props.py salt sodium trap veg trio pills; wait
m pshots.py w1 f0 f1 f2 f3 f4 f5 f6 f7 f8 f9 n1 n7 h8 c6 l1 l10 e1 e3 e4 e5 z1 z2 z3
echo METADONE
