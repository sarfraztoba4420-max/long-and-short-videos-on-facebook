import cv2,numpy as np,sys
h=int(sys.argv[1]); W=1720; rows=[[]]; x=0; a=[]
for q in sys.argv[2:]:
    n,f=q.split(':'); im=cv2.imread(f'pv/{n}/{int(f):04d}.png')
    if im is None: print('missing',q); continue
    im=cv2.resize(im,(int(im.shape[1]*h/im.shape[0]),h)); cv2.putText(im,q,(6,18),0,.55,(0,255,255),1)
    if x+im.shape[1]>W and rows[-1]: rows.append([]); x=0
    rows[-1].append(im); x+=im.shape[1]
R=[np.hstack(r) for r in rows if r]; w=max(r.shape[1] for r in R); cv2.imwrite('see.png',np.vstack([np.hstack([r,np.zeros((h,w-r.shape[1],3),np.uint8)]) for r in R]))
