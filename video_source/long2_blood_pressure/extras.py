# python3 -I extras.py -> list "script shot a:b" covering bad gaps
import json
B='/tmp/claude-0/s/403302907423/scratchpad/bp/'; G=json.load(open(B+'gaps.json')); K={s['name']:s['kind'] for s in json.load(open(B+'timeline.json'))['shots']}
SC={}
for f,ns in {'art.py':'pulse shut burst thick fluid relax','slab.py':'slab1 slab2 slab3 osc','organs.py':'body body2 heart brain kidney kidney2','micro.py':'glom eye fundus','people.py':'crowd walk','props.py':'salt sodium trap veg trio pills'}.items():
    for n in ns.split(): SC[n]=f
for n,r in G.items():
    if n=='walk': print('people.py walk 1:9999:2'); continue
    b=[x for x in r if x[2]>800]
    if not b: continue
    c=[[b[0][0],b[0][1]]]
    for x in b[1:]:
        if x[0]-c[-1][1]<=8: c[-1][1]=x[1]
        else: c.append([x[0],x[1]])
    for a,z in c: print(SC.get(n,'pshots.py'),n,f'{a}:{z}:1')
