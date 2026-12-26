import cv2,glob,json,numpy as np
T=json.load(open('timeline.json')); R={}
for s in T['shots']:
    if s['video'] not in('fat','sugar'): continue
    n=s['name']; x0,x1,y0,y1=1,0,1,0
    for f in (sorted(glob.glob(f'f/{n}/[0-9]*.png'))[::5]+sorted(glob.glob(f'f/{n}/[0-9]*.png'))[-1:]):
        a=cv2.resize(cv2.imread(f),(512,288),interpolation=cv2.INTER_AREA); h,w=a.shape[:2]; H=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); bg=(abs(H[...,0].astype(int)-103)<9)&(H[...,1]>185)
        m=cv2.erode((~bg).astype(np.uint8),np.ones((5,5))); c=m.sum(0)>h*.02; r=m.sum(1)>w*.01
        if c.any() and r.any(): X=np.flatnonzero(c)/w; Y=np.flatnonzero(r)/h; x0=min(x0,X[0]);x1=max(x1,X[-1]);y0=min(y0,Y[0]);y1=max(y1,Y[-1])
    W=x1-x0; hp=1150; cx=.5
    if W<=.9 and W>0: hp=int(np.clip(1010/(W*16/9),620,1300)); cx=(x0+x1)/2
    R[n]=[hp,round(cx,3),.5]; print(n,round(x0,2),round(x1,2),R[n][:2]) if abs(json.load(open('tall.json'))[n][0]-hp)>90 or abs(json.load(open('tall.json'))[n][1]-cx)>.04 else None
json.dump(R,open('tall_auto2.json','w'))
