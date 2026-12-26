import json,os,cv2,numpy as np
T=[s for s in json.load(open('timeline.json'))['shots'] if s['video']=='sugar']
for s in T:
    d='f/'+s['name']; fr=sorted(int(f[:4]) for f in os.listdir(d) if f[0].isdigit()); im=[cv2.resize(cv2.imread(f'{d}/{k:04d}.png',0),(480,270),interpolation=cv2.INTER_AREA).astype(np.float32) for k in fr]
    m=[np.abs(a-b).mean()/(q-p) for a,b,p,q in zip(im,im[1:],fr,fr[1:])]; k=max(1,round(24/(fr[1]-fr[0])*.8)); r=np.convolve(m,np.ones(k)/k,'valid') if len(m)>=k else np.array([np.mean(m)])
    if r.min()<.42: print(s['name'],round(float(r.min()),2),'at',round(fr[int(r.argmin())]/24,1),'of',round(s['dur'],1),end=' | ')
