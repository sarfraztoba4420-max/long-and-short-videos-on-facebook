# flowchk.py <frames folder> [shots...] : where does the picture move so far between two rendered frames that the in-between frames could tear?
import cv2,numpy as np,glob,os,sys,json
R=sys.argv[1]; sh=sys.argv[2:] or sorted(os.listdir(R)); dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
for s in sh:
    F=sorted(glob.glob(f'{R}/{s}/0*.png')); P=None; out=[]
    for p in F:
        g=cv2.resize(cv2.imread(p,0),(512,288),interpolation=cv2.INTER_AREA); n=int(p[-8:-4])
        if P is not None and n-P[0]>1:
            f=dis.calc(P[1],g,None); b=dis.calc(g,P[1],None); m=np.hypot(f[...,0],f[...,1])*2; y,x=np.mgrid[0:288,0:512]; X=np.clip(x+f[...,0],0,511).astype(int); Y=np.clip(y+f[...,1],0,287).astype(int); e=np.hypot(f[...,0]+b[Y,X,0],f[...,1]+b[Y,X,1])*2; bad=((e>10)&(np.abs(g.astype(int)-P[1])>18)).mean()*100; out.append((round(bad,1),round(float(np.percentile(m,95))),P[0],n))
        P=(n,g)
    w=[o for o in out if o[0]>2.2 or o[1]>70]
    print(s,'max mismatch %.1f%% move %d px'%(max([o[0] for o in out] or [0]),max([o[1] for o in out] or [0])),('LOOK '+str([(float(a),b,c) for a,b,c,d in w])) if w else '')
