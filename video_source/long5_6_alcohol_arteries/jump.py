import cv2,numpy as np,glob,json,sys
from multiprocessing import Pool
S=[(v,s['src'][2:]) for v in('dry','age') for s in json.load(open(v+'/timeline.json'))['shots'] if s.get('src','').startswith('x:')]
def f(a):
    v,n=a; fs=sorted(glob.glob(f'f/{n}/0*.png')); p=None; D=[]
    for q in fs:
        i=cv2.imread(q,cv2.IMREAD_REDUCED_GRAYSCALE_4)
        if i is None: continue
        i=cv2.resize(i,(240,135)).astype(np.float32)
        if p is not None: D.append(float(np.abs(i-p).mean()))
        p=i
    D=np.array(D); J=[(int(k)*2,round(float(D[k]),1),round(float(max(D[k-1],D[k+1])),1)) for k in range(1,len(D)-1) if D[k]>9 and D[k]>2.2*max(D[k-1],D[k+1])]
    return v,n,len(fs),J
if __name__=='__main__':
    with Pool(2) as p:
        for r in p.imap(f,sorted(set(S))):
            if r[3]: print(r)
    print('scanned',len(set(S)))
