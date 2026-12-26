import cv2,numpy as np,flow_v2 as F1,flow_new as F2,time
cv2.setNumThreads(1)
T=[('l10',100,102,104),('l10',72,74,76),('l10',84,86,88),('h5',36,38,40),('h5',45,47,48),('crowd',44,46,48),('f2',164,167,170),('e5',60,62,64),('trap',84,85,86),('walk',30,31,32),('w1',28,29,30),('salt',4,5,6),('pills',12,13,14),('heart',62,63,64)]
r=[]
for n,a,m,b in T:
    A,M,Bb=(cv2.imread(f'f/{n}/{k:04d}.png') for k in(a,m,b)); u=(m-a)/(b-a); t0=time.time(); x=F1.mid(A,Bb,u); t1=time.time(); y=F2.mid(A,Bb,u); t2=time.time()
    q=lambda z:(np.abs(z.astype(int)-M).mean(2)); e1,e2=q(x),q(y); print(f'{n:6s}{m:4d} mean {e1.mean():.2f}->{e2.mean():.2f}  bad% {100*(e1>25).mean():.2f}->{100*(e2>25).mean():.2f}  time {t1-t0:.2f} {t2-t1:.2f}')

o=[]
for n,a,b,y,x in (('n7',60,64,60,300),('body',51,54,60,300),('z1',152,156,230,200),('e4',160,164,0,320)):
    A,Bb=(cv2.imread(f'f/{n}/{k:04d}.png') for k in(a,b)); o.append(np.hstack([np.hstack([F.mid(A,Bb,u)[y:y+250,x:x+320] for F in(F1,F2)]) for u in(.25,.5,.75)]))
cv2.imwrite('fz.png',np.vstack(o))
