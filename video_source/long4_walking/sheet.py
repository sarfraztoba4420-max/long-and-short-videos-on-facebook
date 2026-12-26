# sheet.py out.png shot1 shot2 ... : test frames of several shots, one shot per half row
import cv2,numpy as np,glob,sys,os
D='/tmp/claude-0/s/403302907423/scratchpad/walk/'+os.environ.get('SRC','tst')+'/'; W,H=426,240; R=[]
for n in sys.argv[2:]:
    f=sorted(glob.glob(D+n+'/[0-9]*.png')); I=[]
    if len(f)>3: f=[f[0],f[len(f)//2],f[-1]]
    for p in f:
        a=cv2.imread(p); h,w=a.shape[:2]; k=min(W/w,H/h); b=cv2.resize(a,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA); c=np.zeros((H,W,3),np.uint8); c[:b.shape[0],:b.shape[1]]=b; I.append(c)
    I+=[np.zeros((H,W,3),np.uint8)]*(3-len(I)); r=np.hstack(I); cv2.putText(r,n,(8,24),cv2.FONT_HERSHEY_SIMPLEX,.7,(0,0,0),4); cv2.putText(r,n,(8,24),cv2.FONT_HERSHEY_SIMPLEX,.7,(255,255,255),2); R.append(r)
if len(R)%2: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
