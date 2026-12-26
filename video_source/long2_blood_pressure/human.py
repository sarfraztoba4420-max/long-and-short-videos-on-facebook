# Realistic posed people from MakeHuman CC0 data: body shape targets, fitted clothes, skeleton skinning, two-bone IK
import gzip,json,struct,math,functools,numpy as np
A='/tmp/claude-0/s/403302907423/scratchpad/mh/npm/ara3d-data/x/package/assets/'
TY=dict(Uint32Array=np.uint32,Uint8Array=np.uint8,Uint16Array=np.uint16,Float32Array=np.float32)
@functools.lru_cache(None)
def pack(p):
    b=gzip.decompress(open(A+p,'rb').read()); n=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+n]); o=8+n
    return h['meta'],{a['name']:np.frombuffer(b,TY[a['type']],a['length'],o+a['offset']) for a in h['arrays']}
def toB(v): return np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1            # MakeHuman (y up, dm) -> Blender (z up, m); person faces -Y, their left is +X
def macro(sex='male',race='caucasian',old=.35,muscle=0,weight=0,height=0,extra={}):
    t={}; ages={'young':1-old,'old':old}; mu={'averagemuscle':1-abs(muscle),('maxmuscle' if muscle>0 else 'minmuscle'):abs(muscle)}; we={'averageweight':1-abs(weight),('maxweight' if weight>0 else 'minweight'):abs(weight)}
    for a,x in ages.items():
        t[f'macrodetails/{race}-{sex}-{a}']=x
        for m,y in mu.items():
            for w,z in we.items():
                t[f'macrodetails/universal-{sex}-{a}-{m}-{w}']=x*y*z
                if height: t[f'macrodetails/height/{sex}-{a}-{m}-{w}-{"max" if height>0 else "min"}height']=x*y*z*abs(height)
    t.update(extra); return {k:v for k,v in t.items() if v>1e-6}
def rotv(a,b):       # smallest rotation taking direction a to b
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c) if c>-.9999 else -np.eye(3)
def axr(ax,deg):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); t=math.radians(deg); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
class Body:
    def __init__(s,targets,outfit=None,hair=None,shoes=None,skin='middleage_caucasian_male',eyes='brown',brows='eyebrow001',teeth=True):
        m,a=pack('base.pack'); s.meta=m; V=a['positions'].reshape(-1,3).astype(np.float64).copy(); s.a=a; s.base=V; s.off={}
        V=V+s.delta(targets); s.V=V; s.J={}
        s.skin=skin; s.eyesname=eyes; s.parts=[]; s.hide=np.zeros(len(V),bool)
        s.bones=m['bones']; s.bi={b['name']:i for i,b in enumerate(s.bones)}
        W=np.zeros((len(V),len(s.bones)),np.float32); wo=a['wOff']
        for v in range(len(V)): W[v,a['wBone'][wo[v]:wo[v+1]]]=a['wVal'][wo[v]:wo[v+1]]
        s.W=W/np.maximum(W.sum(1,keepdims=True),1e-9)
        for kind,name in (('outfit',outfit),('shoes',shoes),('hair',hair),('eyebrows',brows),('eyelashes','eyelashes01'),('eyes','high-poly'),('teeth','teeth_base' if teeth else None)):
            if name: s.add(kind,name)
        B=toB(V); s.B=B
        for b in s.bones: s.J[b['name']]=(B[m['joints'][b['head']]].mean(0),B[m['joints'][b['tail']]].mean(0))
        s.order=[b['name'] for b in s.bones]; s.par={b['name']:b['parent'] for b in s.bones}
        done=[]; q=list(s.order)
        while q:
            for b in list(q):
                if not s.par[b] or s.par[b] in done: done.append(b); q.remove(b)
        s.order=done; s.floor=B[a['regions']!=255][:,2].min()
    def delta(s,t):
        m,a=pack('targets.pack'); D=np.zeros((19158,3))
        for k,w in t.items():
            o,n,sc=m['targets'][k]; i=np.cumsum(a['idx'][o:o+n].astype(np.int64))       # both indices and offsets are stored as running differences
            for c,ax in enumerate('xyz'): D[i,c]+=w*sc*np.cumsum(((a[ax+'hi'][o:o+n].astype(np.uint16)<<8)|a[ax+'lo'][o:o+n]).astype(np.uint16).view(np.int16).astype(np.int64))
        return D
    def fit(s,meta,a,V):
        sc=np.array([1.0 if not k else abs(V[k[0],c]-V[k[1],c])/k[2] for c,k in enumerate(meta['scale'] or (None,)*3)]); r=a['refs'].reshape(-1,3); w=a['weights'].reshape(-1,3)
        return (V[r]*w[...,None]).sum(1)+a['offsets'].reshape(-1,3)*sc
    def add(s,kind,name):
        m,a=pack(f'proxies/{kind}_{name}.pack'); r=a['refs'].reshape(-1,3); w=a['weights'].reshape(-1,3); s.hide[a['deleteVerts']]=True
        F=[];U=[];k=0
        for n in a['faceSizes'].tolist(): F.append(a['faceVerts'][k*4:k*4+n] if len(a['faceVerts'])==4*len(a['faceSizes']) else None); U.append(a['faceUVs'][k*4:k*4+n]); k+=1
        s.parts.append(dict(kind=kind,name=name,meta=m,a=a,F=F,U=U,uv=a['uvs'].reshape(-1,2),W=np.einsum('vk,vkb->vb',w,s.W[r])))
    def skel(s,G):          # G: bone -> global rotation relative to rest; missing bones follow their parent
        R={};P={}; root=G.get('_loc',np.zeros(3))
        for b in s.order:
            p=s.par[b]; h=s.J[b][0]; R[b]=G.get(b,R[p] if p else np.eye(3)); P[b]=(P[p]+R[p]@(h-s.J[p][0])) if p else h+root
        return R,P
    def skin_(s,X,W,R,P):
        Rm=np.stack([R[b['name']] for b in s.bones]); H=np.stack([s.J[b['name']][0] for b in s.bones]); Pm=np.stack([P[b['name']] for b in s.bones]); T=Pm-np.einsum('bij,bj->bi',Rm,H)
        return np.einsum('vb,bij,vj->vi',W,Rm,X,optimize=True)+W@T
    def aim(s,G,bone,d,twist=0,kid=None):  # point a bone along direction d
        h,t=s.J[bone]; t=s.J[kid][0] if kid else t; R,_=s.skel(G); p=s.par[bone]; Rp=R[p]; cur=Rp@(t-h); d=np.array(d,float); G[bone]=axr(d,twist)@rotv(cur,d)@Rp
    def ik(s,G,up,lo,end,T,pole,tu=0,tl=0):
        R,P=s.skel(G); S_=P[up]; a=np.linalg.norm(s.J[lo][0]-s.J[up][0]); b=np.linalg.norm(s.J[end][0]-s.J[lo][0]); v=np.array(T)-S_; L=min(np.linalg.norm(v),(a+b)*.999); v/=np.linalg.norm(v)
        x=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(0,a*a-x*x)); n=np.array(pole,float); n-=v*(n@v); n/=np.linalg.norm(n); E=S_+v*x+n*h
        s.aim(G,up,E-S_,tu,lo); s.aim(G,lo,S_+v*L-E,tl,end); return E
