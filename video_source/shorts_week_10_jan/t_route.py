exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); from bpgeo import part as _p1
N2='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz2/'
def prt(i):
    if os.path.exists(N2+i+'.npz'): d=np.load(N2+i+'.npz'); return d['V'].astype(float)*100,d['F']
    return _p1(i)
def comps(V,F):
    p=np.arange(len(V)); 
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for a,b,c in F: 
        x,y=f(a),f(b); p[x]=y; x,y=f(b),f(c); p[x]=y
    r=np.array([f(a) for a in range(len(V))]); return [np.where(r==u)[0] for u in np.unique(r)]
for i in('FMA3736','FMA3768','FMA3784','FMA14765','FMA14766','FMA18806','FMA18807','FMA3941','FMA4058','FMA3953','FMA4694','FMA4720','FMA10951','FMA18885','FMA18886','FMA21387','FMA21388','FMA3932','FMA4751','FMA4761'):
    try: V,F=prt(i)
    except Exception as e: print(i,'none'); continue
    lo,hi=V.min(0),V.max(0); print(i,len(V),'x',lo[0].round(1),hi[0].round(1),'y',lo[1].round(1),hi[1].round(1),'z',lo[2].round(1),hi[2].round(1))
    zz=np.linspace(lo[2]+.3,hi[2]-.3,7); print('   ',[tuple(V[np.abs(V[:,2]-z)<.45].mean(0).round(1).tolist()) for z in zz])
V,F=prt('FMA7274'); print('heart',V.min(0).round(1),V.max(0).round(1),V.mean(0).round(1))
