# readyL.py dry|age : are all frames of the long video really rendered?
import json,os,sys,glob
Q={l.split()[0]:int(l.split()[1]) for q in('dry/q.txt','age/q.txt') for l in open(q) if l.strip()}
for v in sys.argv[1:]:
    bad=[];tot=mis=0
    for s in json.load(open(v+'/timeline.json'))['shots']:
        n=s['name']; k=Q.get(n)
        if k is None:
            bad.append((n,'not in list')); continue
        need=set(range(0,int(s['dur']*24+.5),k)); have={int(os.path.basename(p)[:4]) for p in glob.glob(f'f/{n}/[0-9]*.png')}; m=need-have; tot+=len(need); mis+=len(m)
        if m: bad.append((n,len(m)))
        if not os.path.exists(f'f/{n}/meta.json'): bad.append((n,'no meta'))
    print(v,'READY' if not bad else 'missing %d of %d: '%(mis,tot)+str(bad))
