# every finished frame: the file must end with a PNG end marker and have a normal size
import os,sys
from concurrent.futures import ThreadPoolExecutor
D='/tmp/claude-0/s/403302907423/scratchpad/walk/f/'; bad=[]; n=0
def one(p):
    s=os.path.getsize(p)
    with open(p,'rb') as f: h=f.read(8); f.seek(-12,2); e=f.read(12)
    return None if h==b'\x89PNG\r\n\x1a\n' and e[4:8]==b'IEND' and s>20000 else (p,s)
P=[os.path.join(D,d,q) for d in sorted(os.listdir(D)) if os.path.isdir(D+d) for q in os.listdir(D+d) if q.endswith('.png')]
with ThreadPoolExecutor(8) as X: bad=[r for r in X.map(one,P) if r]
print(len(P),'frames checked; damaged:',bad)
