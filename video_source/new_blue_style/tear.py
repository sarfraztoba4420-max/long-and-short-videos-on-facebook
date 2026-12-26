# tear.py i n video : EVERY neighbouring pair of a step-2 shot: score of the worst torn tile; writes tear/<shot>.json = odd frames that need a real render
import sys,json,os,cv2,numpy as np; cv2.setNumThreads(1); i,n=int(sys.argv[1]),int(sys.argv[2]); vs=sys.argv[3].split(',')
T=[s for s in json.load(open('timeline.json'))['shots'] if s['video'] in vs]; os.makedirs('tear',exist_ok=True); D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
for s in T[i::n]:
    d='f/'+s['name']; fr=sorted(int(f[:4]) for f in os.listdir(d) if f[0].isdigit()) if os.path.isdir(d) else []
    P=[(a,b) for a,b in zip(fr,fr[1:]) if b-a==2]
    if not P: continue
    im={}; g=lambda k:im.setdefault(k,cv2.resize(cv2.imread(f'{d}/{k:04d}.png'),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA)); out=[]
    for a,b in P:
        A,B=g(a),g(b); ga,gb=(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)); f=D.calc(ga,gb,None); r=D.calc(gb,ga,None); h,w=ga.shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        p=cv2.remap(A,X-f[...,0]*.5,Y-f[...,1]*.5,1,borderMode=1).astype(np.float32); q=cv2.remap(B,X-r[...,0]*.5,Y-r[...,1]*.5,1,borderMode=1).astype(np.float32); e=(np.abs(p-q).max(2)>45).astype(np.float32)
        out.append((a+1,round(float(cv2.blur(e,(20,20)).max()),2))); im.pop(a-2,None)
    bad=[k for k,x in out if x>.42]; json.dump(dict(all=out,bad=bad),open(f'tear/{s["name"]}.json','w')); print(s['name'],len(P),'pairs, torn',len(bad),bad[:40],flush=True)
