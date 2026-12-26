# sheet.py <out.png> <video> <t0> <step s> <n> : contact sheet of a finished part, to look through it quickly
import cv2,sys,numpy as np
o,v=sys.argv[1:3]; t0,st=float(sys.argv[3]),float(sys.argv[4]); n=int(sys.argv[5]); C=cv2.VideoCapture(v); T=[]; f=-1; want=[int(round((t0+k*st)*24)) for k in range(n)]; last=None
for w in want:
    while f<w:
        ok,im=C.read()
        if not ok: break
        f+=1; last=im
    if f<w: break
    i=cv2.resize(last,(384,216),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{w/24:.2f}',(6,208),0,.42,(255,255,255),1,cv2.LINE_AA); T.append(i)
while len(T)%5: T.append(np.zeros((216,384,3),np.uint8))
cv2.imwrite(o,np.vstack([np.hstack(T[k:k+5]) for k in range(0,len(T),5)]))
