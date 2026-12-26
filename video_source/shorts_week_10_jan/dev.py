# reusable device models. local axis = z. frm(axis) gives the 3x3 frame, WL = many round wires placed with a frame
def frm(ax,up=(0,1,0)): ez=A3(ax,float); ez/=np.linalg.norm(ez); e1=np.cross(up,ez); e1/=np.linalg.norm(e1); return np.stack([e1,np.cross(ez,e1),ez],1)
class WL:
    def __init__(s,name,n,K,m,q=5): s.q=q; s.o=mesh(name,[(0,0,0)]*(n*K*q),[(b+j*q+i,b+j*q+(i+1)%q,b+(j+1)*q+(i+1)%q,b+(j+1)*q+i) for l in range(n) for b in[l*K*q] for j in range(K-1) for i in range(q)],m)
    def set(s,C,r,R=np.eye(3),c=(0,0,0)):
        d=np.gradient(C,axis=1); d/=np.linalg.norm(d,axis=2)[...,None]+1e-9; o=C*A3([1,1,0]); o/=np.linalg.norm(o,axis=2)[...,None]+1e-9; u=o-d*(o*d).sum(2)[...,None]; u/=np.linalg.norm(u,axis=2)[...,None]+1e-9; v=np.cross(d,u); a=2*np.pi*np.arange(s.q)/s.q; X=(C[:,:,None]+r*(np.cos(a)[None,None,:,None]*u[:,:,None]+np.sin(a)[None,None,:,None]*v[:,:,None])).reshape(-1,3); setv(s.o,X@R.T+A3(c))
class Lathe:      # round body from an (r,z) outline
    def __init__(s,name,k,m,n=40): s.k,s.n=k,n; s.o=mesh(name,[(0,0,0)]*(k*n),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)],m); a=2*np.pi*np.arange(n)/n; s.cs=np.stack([np.cos(a),np.sin(a)],1)
    def set(s,p,R=np.eye(3),c=(0,0,0)): p=A3(p,float); X=np.concatenate([(p[:,0][:,None,None]*s.cs[None]),np.broadcast_to(p[:,1][:,None,None],(s.k,s.n,1))],2).reshape(-1,3); setv(s.o,X@R.T+A3(c))
def rs(P_,n): P_=A3(P_,float); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); x=np.linspace(0,l[-1],n); return np.stack([np.interp(x,l,P_[:,j]) for j in range(P_.shape[1])],1),x/l[-1]
nit=mat('nit',(.80,.83,.88),.20,.5); P(nit)['Metallic'].default_value=1.; steel=mat('steel',(.70,.73,.78),.16,.7); P(steel)['Metallic'].default_value=1.; gold_=mat('gold_',(1,.72,.25),.22,.6); P(gold_)['Metallic'].default_value=1.
class Occl:      # double disc of woven wire. s = size of one unit; q1 far disc, q2 near disc (0 folded .. 1 open)
    N,M=30,110
    def __init__(s,sc_=1.):
        p=[(.03,.33),(.07,.325),(.16,.285),(.30,.232),(.405,.186),(.440,.156),(.425,.130),(.32,.128),(.238,.124),(.214,.08),(.211,0),(.214,-.08),(.236,-.124),(.29,-.130),(.365,-.132),(.384,-.156),(.35,-.186),(.25,-.236),(.13,-.288),(.07,-.325),(.03,-.33)]; s.p,s.x=rs(p,s.M); s.k=sc_; i0=np.argmin(np.abs(s.p[:,1]-.10)+(s.p[:,0]>.3)*9); i1=np.argmin(np.abs(s.p[:,1]+.10)+(s.p[:,0]>.3)*9); s.w=np.interp(np.arange(s.M),[i0,i1],[0,1]); mid=(s.x[i0]+s.x[i1])/2; s.zf=(mid-s.x)*2.0
        s.W=WL('occ',2*s.N,s.M,nit,5); a=np.arange(s.N)*2*np.pi/s.N; tw=2*np.pi*.62*s.x; s.th=np.concatenate([a[:,None]+tw,a[:,None]-tw]); s.hub=[Lathe('hub',6,steel,20) for _ in(0,1)]; fab=mat('fab',(.95,.93,.90),.7,.1,.25,30,bd=.01,alpha=.82); s.F=[Lathe('fab',7,fab,40) for _ in(0,1,2)]
    def prof(s,q1,q2): q=q1*(1-s.w)+q2*s.w; q=q*q*(3-2*q); r=.043+(s.p[:,0]-.043)*q; z=s.zf*(1-q)+s.p[:,1]*q; return r*s.k,z*s.k
    def set(s,q1,q2,R,c,r=.0062):
        rr,zz=s.prof(q1,q2); C=np.stack([rr*np.cos(s.th),rr*np.sin(s.th),np.broadcast_to(zz,s.th.shape)],2); s.W.set(C,r*s.k,R,c); k=s.k; z0,z1=zz[0],zz[-1]
        for h,z,g in((s.hub[0],z0,1),(s.hub[1],z1,-1)): h.set([(0,z+.06*g*k),(.030*k,z+.06*g*k),(.036*k,z+.045*g*k),(.036*k,z-.02*g*k),(.03*k,z-.03*g*k),(0,z-.03*g*k)],R,c)
        for f,z,q,part in((s.F[0],.150,q1,0),(s.F[1],-.152,q2,1),(s.F[2],0,min(q1,q2),2)):      # cloth inside the mesh: folds together with it
            i_=int(np.argmin(np.abs(s.p[:,1]-z)+(0 if part==2 else np.where(s.p[:,0]>.33,0,9)))); f.set([(rr[i_]*.94*x,zz[i_]) for x in np.linspace(0,1,7)],R,c if q>.12 else A3(c)+A3([0,0,900]))
        return s
    def end(s,q1,q2): rr,zz=s.prof(q1,q2); return zz[0],zz[-1]
def leaf(o,ph,Rr,zn,zc,ze,nu=31,nv=15,bel=.20,sp=np.pi/3,back=.012):      # one flap of a three-flap valve. o = 0 shut .. 1 open
    u=np.linspace(-1,1,nu)[:,None]; v=np.linspace(0,1,nv)[None]; a=ph+u*sp; au=np.abs(u); za=zn+(zc-zn)*au**1.9; A=np.stack([Rr*np.cos(a),Rr*np.sin(a),za],-1); w_=np.sqrt(u*u+.0025); w_=(w_-w_.min())/(w_.max()-w_.min()); ac=ph+np.tanh(7*u)/np.tanh(7)*sp; rc=Rr*w_
    Ec=np.stack([rc*np.cos(ac)+back*np.cos(ph)*(1-au),rc*np.sin(ac)+back*np.sin(ph)*(1-au),ze+(zc-ze)*w_**1.4],-1); ao=ph+u*sp*.985; Eo=np.stack([.93*Rr*np.cos(ao),.93*Rr*np.sin(ao),zc-.05*(1-au**2)],-1); rm=.5*Rr*(1-au**2); mid=o*(1-o)*4; E_=Ec*(1-o)+Eo*o; E_[...,2]+=.10*mid*(1-au**2)
    B=np.stack([0*u,0*u,-bel*(1-o)*(1-au**2)],-1)+np.stack([np.cos(a),np.sin(a),0*u],-1)*((.05*(1-o)+.07*o)*(1-au**2))[...,None]*Rr; vv=v[...,None]; return A*(1-vv)+E_*vv+4*vv*(1-vv)*B
class Grid:      # a sheet of a x b points with a little thickness, so both sides look solid
    def __init__(s,name,a,b,m,th=0.):
        s.a,s.b,s.th=a,b,th; n=a*b; F=[(i*b+j,i*b+j+1,(i+1)*b+j+1,(i+1)*b+j) for i in range(a-1) for j in range(b-1)]
        if th: F=F+[tuple(k+n for k in f[::-1]) for f in F]; e=[i*b for i in range(a)]+[(a-1)*b+j for j in range(1,b)]+[i*b+b-1 for i in range(a-2,-1,-1)]+[j for j in range(b-2,0,-1)]; F+=[(e[k],e[(k+1)%len(e)],e[(k+1)%len(e)]+n,e[k]+n) for k in range(len(e))]
        s.o=mesh(name,[(0,0,0)]*(n*(2 if th else 1)),F,m)
    def set(s,X,R=np.eye(3),c=(0,0,0),th=None):
        X=np.asarray(X,float); th=s.th if th is None else th
        if s.th: du=np.gradient(X,axis=0); dv=np.gradient(X,axis=1); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2)[...,None]+1e-9; s.N=N; X=np.concatenate([(X+N*th/2).reshape(-1,3),(X-N*th/2).reshape(-1,3)])
        else: X=X.reshape(-1,3)
        setv(s.o,X@R.T+A3(c))
tissue=mat('tissue',(.72,.52,.33),.36,.55,.20,14,bd=.01,col2=(.84,.66,.46),cs=5); cloth=mat('cloth',(.93,.93,.92),.75,.05,.35,60,bd=.006)
class TV:      # folding heart valve: metal frame, cloth skirt, three tissue flaps. radius 1 when open. e = 0 folded .. 1 open
    NC,RW=12,[(0.0,.25),(.25,.50),(.50,.76),(.76,1.20),(1.20,1.36)]
    def __init__(s):
        k=5; s.t=[]; s.z=[]
        for r_,(a,b) in enumerate(s.RW):
            if r_==4: continue
            for c in range(s.NC):
                for g in(1,-1): t0=2*np.pi/s.NC*(c+(.5 if r_%2 else 0)); s.t.append(t0+g*np.pi/s.NC*np.linspace(0,1,k)); s.z.append(np.linspace(a,b,k))
        s.t,s.z=A3(s.t),A3(s.z); s.W=WL('tv',len(s.t),k,nit,6); s.sk=Grid('skirt',73,9,cloth,.02); s.cu=Grid('cuff',73,9,cloth,.02); s.L=[Grid('nl',31,15,tissue,.022) for _ in range(3)]; s.C=WL('com',3,4,nit,6)
    def set(s,e,o,R=np.eye(3),c=(0,0,0),k=1.,rf=None,spin=0.):      # rf(z) = radius along the valve when the balloon opens it unevenly
        f=(lambda z:.27+.73*e+0*z) if rf is None else rf; h=1+.16*(1-e); r=f(s.z); C=np.stack([r*np.cos(s.t+spin),r*np.sin(s.t+spin),s.z*h],2)*k; s.W.set(C,.021*k,R,c); a=np.linspace(0,2*np.pi,73)[:,None]+spin; v=np.linspace(0,1,9)[None]
        dd=np.min([np.abs(((a-spin-np.pi/3-i*2*np.pi/3+np.pi)%(2*np.pi))-np.pi) for i in range(3)],axis=0)/(np.pi/3); zt=.26+.86*dd**1.9+.02; z=.02+v*zt; r=f(z)*.965; s.sk.set(np.stack([r*np.cos(a),r*np.sin(a),z*h+0*a],-1)*k,R,c,.012*k); z=.0+v*.33; r=f(z)*(1.02+.035*np.sin(a*24)*np.sin(np.pi*v)*e+.03*np.sin(np.pi*v)); s.cu.set(np.stack([r*np.cos(a),r*np.sin(a),z*h+0*a],-1)*k,R,c,.014*k); rl=float(f(A3(.7)))*.93
        for i,g in enumerate(s.L): X=leaf(o if e>.6 else .9,spin+np.pi/3+i*2*np.pi/3,rl,.26,1.12,.74,bel=.27)*k; g.set(X,R,c,.020*k)
        s.C.set(np.stack([np.stack([rl*1.03*np.cos(spin+i*2*np.pi/3)*np.ones(4),rl*1.03*np.sin(spin+i*2*np.pi/3)*np.ones(4),np.linspace(.62,1.14,4)*h],1) for i in range(3)])*k,.026*k,R,c)
ti=mat('ti',(.80,.83,.87),.24,.7); P(ti)['Metallic'].default_value=.35; dark=mat('dark_',(.22,.24,.28),.30,.5); P(dark)['Metallic'].default_value=.7
class Caps:      # whole pacemaker, 26 x 6.7 mm: length 1, four hooks at the far end (z = 0), docking knob at the near end (z = -1)
    def __init__(s):
        r=.129; n=14; cap=[(r*math.sin(a),-r*.55+r*.55*math.cos(a)) for a in np.linspace(0,math.pi/2,9)]; s.b=[(.0001,0)]+cap[1:]+[(r,-.10)]; s.m=[(r,-.10),(r*1.004,-.105),(r*1.004,-.60),(r,-.605)]; s.e=[(r,-.605),(r*.985,-.61),(r*.985,-.645),(r,-.65)]; s.f=[(r,-.65),(r,-.90)]+[(r*math.cos(a)*1.,-.90-.055*math.sin(a)) for a in np.linspace(.2,math.pi/2*.72,6)]+[(.055,-.965),(.050,-.985),(.030,-.99),(.030,-1.01),(.052,-1.015),(.052,-1.045),(.0001,-1.05)]; s.g=[(.045,.002),(.045,.03),(.03,.038),(.0001,.038)]
        s.p=[(Lathe('cb',len(q),m_,36),q) for q,m_ in((s.b,ti),(s.m,ti),(s.e,dark),(s.f,ti),(s.g,gold_))]; s.H=WL('hook',4,18,nit,8)
    def set(s,R,c,k=1.,hk=1.,spin=.4):      # hk: 0 = hooks straight ahead (still in the sheath) .. 1 = curled back into the wall
        for l,q in s.p: l.set(A3(q)*k,R,c)
        u=np.linspace(0,1,18); L_=.24; C=[]
        for i in range(4): a=spin+i*np.pi/2; ph=u*np.pi*1.08*hk; rad=L_/np.pi/max(hk,1e-3)/1.08; x=.095+(rad*(1-np.cos(ph)) if hk>.03 else 0*u); z=-.012+(rad*np.sin(ph) if hk>.03 else u*L_); C.append(np.stack([x*np.cos(a),x*np.sin(a),z],1))
        s.H.set(A3(C)*k,.0135*k,R,c)
