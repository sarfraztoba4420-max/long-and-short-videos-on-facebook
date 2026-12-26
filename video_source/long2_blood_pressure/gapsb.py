# finds in-between frames where the two warped pictures disagree (limbs crossing, fast zooms)
import cv2,numpy as np,glob,os,json,sys
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); TL=json.load(open('timeline.json')); done=json.load(open('gapsb.json')) if os.path.exists('gapsb.json') else {}
def one(n):
    h=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(f'f/{n}/*.png')); r=[]; G=[]
    for k in h: G.append(cv2.resize(cv2.imread(f'f/{n}/{k:04d}.png',0),(480,270),interpolation=cv2.INTER_AREA))
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); Y,X=np.mgrid[0:270,0:480].astype(np.float32)
    for i in range(len(h)-1):
        if h[i+1]-h[i]<2 or h[i+1]-h[i]>8: continue
        a,b=G[i],G[i+1]; f=d.calc(a,b,None); g=d.calc(b,a,None); A=cv2.remap(a,X-.5*f[...,0],Y-.5*f[...,1],1,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(b,X-.5*g[...,0],Y-.5*g[...,1],1,borderMode=cv2.BORDER_REPLICATE)
        e=cv2.erode((np.abs(A.astype(np.int16)-B)>28).astype(np.uint8),np.ones((3,3),np.uint8)); r.append((h[i],h[i+1],int(e[:14].sum()+e[14:225,:14].sum()+e[14:225,-14:].sum())))
    return n,r
if __name__=='__main__':
    N=[s['name'] for s in TL['shots'] if s['name'] not in('gauge',) and s['name'] not in done and len(glob.glob(f"f/{s['name']}/*.png"))>=.97*len(range(0,round(s['dur']*24),s['step']))]
    if len(sys.argv)>1: N=sys.argv[1:]
    with ProcessPoolExecutor(2) as P:
        for n,r in P.map(one,N): done[n]=r
    json.dump(done,open('gapsb.json','w'))
    for n in N: r=done[n]; b=[x for x in r if x[2]>90]; print(n,'gaps',len(r),'bad',len(b),' '.join(f'{a}-{c}:{e}' for a,c,e in b)[:260])
