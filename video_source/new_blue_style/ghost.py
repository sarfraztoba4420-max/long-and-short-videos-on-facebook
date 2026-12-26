# ghost.py i n : measures how much the two half-way warps of each neighbouring frame pair disagree (ghosts) ; worst 96px tile per pair
import sys,json,os,cv2,numpy as np; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp'); import flow
cv2.setNumThreads(1); i,n=int(sys.argv[1]),int(sys.argv[2]); vs=sys.argv[3].split(','); T=[s for s in json.load(open('timeline.json'))['shots'] if s['video'] in vs]
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
for s in T[i::n]:
    d='f/'+s['name']; 
    if not os.path.isdir(d): continue
    fr=sorted(int(f[:4]) for f in os.listdir(d) if f[0].isdigit())
    if len(fr)<3: continue
    st=fr[1]-fr[0]
    if st==1: continue
    R=[]; pairs=list(zip(fr,fr[1:])); pairs=pairs[::max(1,len(pairs)//14)]
    for a,b in pairs:
        A=cv2.resize(cv2.imread(f'{d}/{a:04d}.png'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); B=cv2.resize(cv2.imread(f'{d}/{b:04d}.png'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
        g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY); f=D.calc(g(A),g(B),None); r=D.calc(g(B),g(A),None); h,w=f.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        p=cv2.remap(A,X-f[...,0]*.5,Y-f[...,1]*.5,1,borderMode=1).astype(np.float32); q=cv2.remap(B,X-r[...,0]*.5,Y-r[...,1]*.5,1,borderMode=1).astype(np.float32)
        e=(np.abs(p-q).max(2)>45).astype(np.float32); R.append((round(float(cv2.blur(e,(24,24)).max()),2),a))
    R.sort(reverse=True); print(s['name'],'step',st,'share of pairs with ghosts',round(np.mean([x>.45 for x,_ in R]),2),'worst',R[:3],flush=True)
