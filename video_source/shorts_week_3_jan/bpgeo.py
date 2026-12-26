# BodyParts3D helpers: load a part (cm; x = subject's left, -y = front, z = up), outer skin, centre lines of tubes
import numpy as np,os
N='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz/'; GEO='/tmp/claude-0/s/403302907423/scratchpad/wk2/geo/'
def part(n): d=np.load(N+n+'.npz'); return d['V'].astype(float)*100,d['F']
def sub(V,F,keep):      # keep = mask per vertex
    F=F[keep[F].all(1)]; u=np.unique(F); m=-np.ones(len(V),int); m[u]=np.arange(len(u)); return V[u],m[F]
def outer():            # the skin file also holds an inner surface and loose bits: keep only faces that can see the outside world
    p=GEO+'skin_outer.npz'
    if os.path.exists(p): d=np.load(p); return d['V'],d['F']
    from mathutils.bvhtree import BVHTree; from mathutils import Vector
    V,F=part('FMA7163'); T=BVHTree.FromPolygons(V.tolist(),F.tolist()); c=V[F].mean(1); n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
    rg=np.random.default_rng(1); Q=rg.normal(size=(14,3)); Q/=np.linalg.norm(Q,axis=1)[:,None]; ok=np.zeros(len(F),bool)
    for i in range(len(F)):
        o=Vector(c[i]+n[i]*.03)
        for j in range(-1,14):
            d=n[i] if j<0 else (n[i]*.75+Q[j]*.9)
            if j>=0 and d@n[i]<=.05: continue
            if T.ray_cast(o,Vector(d))[0] is None: ok[i]=True; break
    from collections import defaultdict
    E=defaultdict(list)
    for i,f in enumerate(F):
        for a_,b_ in((0,1),(1,2),(2,0)): E[(min(f[a_],f[b_]),max(f[a_],f[b_]))].append(i)
    A=np.array([q for q in E.values() if len(q)==2])
    for _ in range(4): s_=ok.astype(float)*1.01; np.add.at(s_,A[:,0],ok[A[:,1]]); np.add.at(s_,A[:,1],ok[A[:,0]]); c_=np.full(len(F),1.01); np.add.at(c_,A[:,0],1); np.add.at(c_,A[:,1],1); ok=s_/c_>.5
    # keep only the big connected sheets
    lab=np.arange(len(F)); par=lab.copy()
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for x,y in A:
        if ok[x] and ok[y]: rx,ry=find(x),find(y); par[rx]=ry
    r=np.array([find(i) if ok[i] else -1 for i in range(len(F))]); u,k=np.unique(r[r>=0],return_counts=True); big=u[k>400]; print('sheets',sorted(k.tolist())[-6:],'kept',len(big)); ok&=np.isin(r,big)
    F=F[ok]; u=np.unique(F); m=-np.ones(len(V),int); m[u]=np.arange(len(u)); V,F=V[u],m[F]; np.savez_compressed(p,V=V,F=F); return V,F
def centre(V,F,start,n):      # centre line of a tube: rings of equal walking distance from the start
    import heapq; adj=[[] for _ in V]
    for f in F:
        for a,b in((0,1),(1,2),(2,0)): d=float(np.linalg.norm(V[f[a]]-V[f[b]])); adj[f[a]].append((f[b],d)); adj[f[b]].append((f[a],d))
    D=np.full(len(V),np.inf); s=np.argsort(np.linalg.norm(V-np.array(start,float),axis=1))[:6]; q=[(0.,int(i)) for i in s]; D[s]=0
    while q:
        d,i=heapq.heappop(q)
        if d>D[i]: continue
        for j,w in adj[i]:
            if d+w<D[j]: D[j]=d+w; heapq.heappush(q,(d+w,int(j)))
    ok=np.isfinite(D); e=np.linspace(0,D[ok].max(),n+1); C=[]
    for a,b in zip(e[:-1],e[1:]):
        m=ok&(D>=a)&(D<=b)
        if m.sum()>3: C.append(V[m].mean(0))
    return np.array(C),D
