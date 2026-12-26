import sys,cv2,numpy as np; sys.path.insert(0,'../bp'); import flow
from concurrent.futures import ThreadPoolExecutor
o=sys.argv[1]; L=[]
for q in sys.argv[2:]:
    n,a,st=q.split(':'); a=int(a); st=int(st); A,B=[cv2.imread(f'f/{n}/{k:04d}.png')[...,::-1].copy() for k in(a,a+st)]; m=flow.mid(A,B,1/st)[...,::-1].copy(); h,w=m.shape[:2]
    m=cv2.resize(m,(640,int(640*h/w)) if w>h else (int(560*w/h),560)); cv2.putText(m,q,(8,20),0,.6,(0,255,255),2); L.append(m)
c=3 if L[0].shape[1]>400 else 6; L+=[np.zeros_like(L[0])]*(-len(L)%c); cv2.imwrite(o,np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
