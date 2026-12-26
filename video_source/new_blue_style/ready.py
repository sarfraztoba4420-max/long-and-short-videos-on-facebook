# ready.py <video>... : are all frames of the video really rendered?
import json,os,sys,glob
A=json.load(open('timeline.json')); Q={k:v['step'] for k,v in json.load(open('shots.json')).items()}
for v in sys.argv[1:]:
    bad=[]
    for s in A['shots']:
        if s['video']!=v: continue
        n=s['name']; k=Q.get(n)
        if k is None: bad.append((n,'not in list')); continue
        need=set(range(0,int(s['dur']*24+.5),k)); have={int(os.path.basename(p)[:4]) for p in glob.glob(f'f/{n}/[0-9]*.png')}; miss=need-have
        if miss: bad.append((n,'missing',len(miss),'of',len(need),sorted(miss)[:3]))
        if k==2 and not os.path.exists(f'tear/{n}.ok'): bad.append((n,'torn frames not fixed yet'))
        if not os.path.exists(f'f/{n}/meta.json'): bad.append((n,'no meta'))
    print(v,'READY' if not bad else bad)
