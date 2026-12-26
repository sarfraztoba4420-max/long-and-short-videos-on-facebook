import os,cv2,numpy as np
cv2.setNumThreads(1); D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def score(n):
    d='f/'+n; fr=sorted(int(f[:4]) for f in os.listdir(d) if f[0].isdigit()); P=[(a,b) for a,b in zip(fr,fr[1:]) if b-a==2]
    im={}; g=lambda k:im.setdefault(k,cv2.resize(cv2.imread(f'{d}/{k:04d}.png'),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA)); out=[]
    for a,b in P:
        A,B=g(a),g(b); ga,gb=(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)); f=D.calc(ga,gb,None); r=D.calc(gb,ga,None); h,w=ga.shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        p=cv2.remap(A,X-f[...,0]*.5,Y-f[...,1]*.5,1,borderMode=1).astype(np.float32); q=cv2.remap(B,X-r[...,0]*.5,Y-r[...,1]*.5,1,borderMode=1).astype(np.float32); e=(np.abs(p-q).max(2)>45).astype(np.float32)
        out.append((a+1,round(float(cv2.blur(e,(20,20)).max()),2))); im.pop(a-2,None)
    return out
