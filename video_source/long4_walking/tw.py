import sys; sys.argv=['v_walk.py']; 
import os; os.chdir('/tmp/claude-0/s/403302907423/scratchpad/walk/')
exec(open('kitW.py').read().split("if __name__")[0])
import cv2,numpy as np
out=[]
for s,f in (('mus1',105),('mus1',59),('mus2',31),('mus2',117)):
    for g in (f-1,f,f+1): i=raw('x:'+s,g); i=cv2.resize(np.asarray(i),(1024,576)); i=i[90:450,190:830].copy(); cv2.putText(i,f'{s} {g}',(8,28),0,.9,(255,255,255),2); out.append(i)
cv2.imwrite('pvX.png',np.vstack([np.hstack(out[k:k+3]) for k in range(0,12,3)]))
