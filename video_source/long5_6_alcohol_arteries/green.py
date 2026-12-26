import cv2,numpy as np,glob,sys,os
for p in sorted(glob.glob(f'f/{sys.argv[1]}/[0-9]*.png')):
    a=cv2.imread(p,-1); f=a[...,:3].astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]
    red=((r-np.maximum(g,b))/np.maximum(r,1)>.52)&(r>110)
    n,lab,st,_=cv2.connectedComponentsWithStats(red.astype(np.uint8)); keep=np.zeros(red.shape,np.uint8)
    for i in range(1,n):
        if st[i,4]>25: keep[lab==i]=1
    k=cv2.dilate(keep,np.ones((9,9),np.uint8)).astype(bool)&(r>g)
    if len(sys.argv)>2: print(p[-8:],st[1:,:][st[1:,4]>25].tolist()); 
    o=a.copy(); G=np.where(k,np.minimum(255,r*.80),g); R=np.where(k,g,r); B=np.where(k,b*.55+R*.45,b)
    o[...,1]=G; o[...,2]=R; o[...,0]=B
    if len(sys.argv)>2: cv2.imwrite(sys.argv[2]+os.path.basename(p),o)
    else: cv2.imwrite(p,o)
