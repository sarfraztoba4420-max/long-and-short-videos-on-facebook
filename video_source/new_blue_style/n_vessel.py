# blood vessel cut open lengthwise (axis = x, opening towards the camera). EV m: leak | squeeze | plug | plaque | valve | sugar | lining | tight
MD=EV['m']; CM=EV['cam']; g=np.random.default_rng(EV.get('seed',4)); L_=EV.get('L',7.)
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
class Ves:
    def __init__(s,R=1.,W=.34,a0=78,nx=150,nq=46,L=L_,mats=None,hole=None,L0=None):
        s.x=np.linspace(-(L0 or L),L,nx); s.q=np.radians(np.linspace(a0,360-a0,nq)); s.R0,s.W0,s.nx,s.nq=R,W,nx,nq; M=mats or dict(inn=clay('inn',(.86,.30,.24),.22,.8,.12,3,.05),med=clay('med',(.74,.13,.10),.34,.5,.4,5,.05,stretch=(3,1,1),col2=(.82,.22,.17),cs=2.5),adv=clay('adv',(.93,.62,.50),.42,.4,.3,4,.06)); s.M=M
        F=gridf(nx,nq); X,Q=np.meshgrid(s.x,s.q,indexing='ij'); s.X,s.Q=X,Q; s.hole=hole
        if hole: h=hole; ok=np.array([not h(.5*(s.x[i]+s.x[i+1]),.5*(s.q[j]+s.q[j+1])) for i in range(nx-1) for j in range(nq-1)]); F=[f for f,k in zip(F,ok) if k]
        s.i=mesh('inn',np.zeros((nx*nq,3)),F,M['inn']); s.o=mesh('out',np.zeros((nx*nq,3)),F,M['adv']); s.c=[]
        s.rim=None
        if hole:
            from collections import Counter
            C_=Counter(tuple(sorted((f[i],f[(i+1)%4]))) for f in F for i in range(4)); E=[e for e,k in C_.items() if k==1 and all(0<v//nq<nx-1 for v in e) and not all(v%nq in(0,nq-1) for v in e)]; s.rv=sorted({v for e in E for v in e}); ix={v:i for i,v in enumerate(s.rv)}; m_=len(s.rv); s.rim=mesh('rim',np.zeros((m_*2,3)),[(ix[a],ix[b],ix[b]+m_,ix[a]+m_) for a,b in E],clay('rim',(.80,.24,.18),.4,.4,emit=.28),False)
        for e in(0,1):
            Fc=[f for f in gridf(nx,2) if not (hole and hole(.5*(s.x[f[0]//2]+s.x[f[2]//2]),s.q[0 if e==0 else -1]))]
            for k,m in enumerate(('inn','med','adv')): s.c.append((e,k,mesh('cap',np.zeros((nx*2,3)),Fc,M[m])))
        s.set()
    def r(s,R=None,W=None): return (np.full((s.nx,s.nq),s.R0) if R is None else np.broadcast_to(R(s.X,s.Q),(s.nx,s.nq))),(np.full((s.nx,s.nq),s.W0) if W is None else np.broadcast_to(W(s.X,s.Q),(s.nx,s.nq)))
    def set(s,R=None,W=None,c=None):      # R(x,phi), W(x,phi) radius and wall thickness, c(x)->(y,z) middle line
        R,W=s.r(R,W); cy,cz=(0,0) if c is None else c(s.X); pt=lambda r:np.stack([s.X,cy-np.cos(s.Q)*r,cz+np.sin(s.Q)*r],-1); a,b=pt(R),pt(R+W); setv(s.i,a.reshape(-1,3)); setv(s.o,b.reshape(-1,3)); (setv(s.rim,np.concatenate([a.reshape(-1,3)[s.rv],b.reshape(-1,3)[s.rv]])) if s.rim else None)
        for e,k,o in s.c: j=0 if e==0 else -1; f=(0,.14,.80,1.)[k:k+2]; A,B=a[:,j],b[:,j]; setv(o,np.stack([A+(B-A)*f[0],A+(B-A)*f[1]],1).reshape(-1,3))
RB=lambda n,m=None,r=.30: Batch('rb',*disc(20,10,r),n,m or clay('rbc',(.74,.010,.010),.22,.7))
def spiky(k=9,seed=2,r=1.,a=1.5):      # an activated platelet: small body with long arms
    v,f=ball(26,18,r); v=A3(v); h=np.random.default_rng(seed); d=h.normal(size=(k,3)); d/=np.linalg.norm(d,axis=1)[:,None]; c=(v/np.linalg.norm(v,axis=1)[:,None])@d.T; return v*(.62+a*np.clip((c-.90)/.10,0,1).max(1)**1.5)[:,None],f
class Plate:      # platelets: smooth lens -> spiky with arms
    def __init__(s,n,r=.16): v,f=ball(18,12,1); m=clay('plt','purple',.22,.8,emit=.10); s.n=n; s.a=Batch('pa',A3(v)*A3([1,1,.55])*r*1.05,f,n,m); v,f=spiky(); s.b=Batch('pb',v*r*1.12,f,n,m)
    def set(s,X,E_,k,sc=1.): R=rots(E_); k=np.clip(np.broadcast_to(np.asarray(k,float),(s.n,)),0,1); q=np.broadcast_to(np.asarray(sc,float),(s.n,)); s.a.set(R*np.maximum(1e-5,q*(1-k*.9))[:,None,None],np.where((k<.99)[:,None],X,away)); s.b.set(R*np.maximum(1e-5,q*k)[:,None,None],np.where((k>.02)[:,None],X,away))
def tissue(n,xr=6.,r0=1.75,r1=3.6,s=.62):      # turquoise body cells with purple cores packed round the vessel
    P_=[]; k=0
    while len(P_)<n and k<9000:
        k+=1; x=g.uniform(-xr,xr); q=g.uniform(0,2*np.pi); r=g.uniform(r0,r1); p=A3([x,r*math.cos(q),r*math.sin(q)])
        if p[1]<-.9 or any(np.linalg.norm(p-o)<s*1.62 for o in P_): continue
        P_.append(p)
    P_=A3(P_); v,f=ball(22,14,s); v=A3(v); b=Batch('tc',v*(1+.10*A3([noise.noise(Vector((p*1.6).tolist())) for p in v]))[:,None],f,len(P_),clay('tc','teal',.25,.7,alpha=.58)); n_=Batch('tn',*ball(14,10,s*.40),len(P_),clay('tn',(.22,.04,.55),.3,.6)); return P_,b,n_
def fx(n,rm=.62,sp=1.,L=L_): u=g.random((n,6)); rr=rm*np.sqrt(u[:,1]); q=u[:,2]*2*np.pi; return dict(x0=u[:,0]*2*L-L,y=rr*np.cos(q),z=rr*np.sin(q),v=sp*(1.25-.6*(rr/rm)**2),e=u[:,3:]*6.28,L=L)
def flow(d,adv,rot=1.): x=(d['x0']+adv*d['v']+d['L'])%(2*d['L'])-d['L']; return x,rots(np.stack([d['e'][:,0]+.7*adv*rot,d['e'][:,1]+.9*adv*rot],1))
if MD in('leak','tight','sugar','lining','calm'):
    vein=EV.get('vein',MD=='leak'); mats=dict(inn=clay('inn',(.42,.30,.62),.22,.8,.10,3,.05),med=clay('med',(.20,.17,.55),.34,.5,.4,5,.05,stretch=(3,1,1)),adv=clay('adv',(.35,.34,.75),.40,.4)) if vein else None; WL=EV.get('W',.20 if vein else .36); V=Ves(1.,WL,mats=mats); n=EV.get('n',70); D=fx(n,.60,EV.get('sp',1.)); R_=RB(n,clay('rbc',(.50,.008,.03) if vein else (.74,.010,.010),.22,.7),EV.get('rr',.27)); keyl((0,0,0),1.05,.92); Z_=EV.get('hit',[]); ADV=[0.]; 
    if EV.get('tis',MD=='leak'): TP,TB,TN=tissue(EV.get('nt',46))
    if MD=='leak': nw=130; W0=g.random((nw,6)); WB=Balls(nw,clay('wat','water',.08,1.,emit=.28),1.,(16,11))
    if MD in('sugar','lining'): ns=EV.get('ns',90); SD=fx(ns,.80,EV.get('sp',1.)*.9); SG=Batch('sg',*(lambda o:(A3([v.co[:] for v in o.data.vertices]),[tuple(p.vertices) for p in o.data.polygons],bpy.data.objects.remove(o))[:2])(rbox((.17,.17,.17),clay('x','white'),.035,seg=2)),ns,clay('sug',(.95,.95,.97),.18,.6,emit=.22)); SA_=g.random((ns,3))
    if EV.get('part')=='nic': [m_.node_tree.nodes for m_ in ()]; bpy.data.objects.remove(SG.o); SG=Balls(ns,clay('nic',(.62,.42,.02),.2,.9,emit=.12),1.,(14,10)); _sb=SG.set; SG.set=lambda R,X:_sb(X,.105*np.linalg.norm(np.asarray(R)[:,0],axis=-1))
    if EV.get('part')=='ldl': exec(open(WD_+'lpakit.py').read()); bpy.data.objects.remove(SG.o); _h,_b,_t=ldl(False); SG=Batch('sg',_h[0]*.17,_h[1],ns,LMAT['h']); SB_=Batch('sb',_b[0]*.17,_b[1],ns,LMAT['b']); _sg=SG.set; SG.set=lambda R,X:(_sg(R,X),SB_.set(R,X))
    if MD=='lining': GL=glow((1,.05,.02)); DP=[(x,q) for x,q in((-1.5,150),(.3,205),(1.7,165),(-.6,250),(2.9,220),(-2.8,200))]; attrmix(V.M['inn'],'red',(.45,.015,.02))
    def pose(t):
        pu=.03*math.sin(t*6.5); k=0.
        if MD=='leak': a=EV['pr']; k=sm(t,a,a+1.0); R=lambda x,q:1+pu*.6+.24*k; adv=t*(1.5-1.1*k); V.set(R); f=1+.24*k
        elif MD=='tight': a=EV['sq']; k=sm(t,a,a+.6); R=lambda x,q:1+pu-.40*k+.03*k*np.sin(x*7); V.set(R,lambda x,q:WL+.17*k); f=1-.40*k; adv=t*2.0+max(0,t-a)*2.2*k
        elif MD=='lining':
            a=EV['dam']; k=sm(t,a,a+1.2); q0=lambda x,q:sum(np.exp(-((x-dx)/.38)**2-((q-math.radians(dq))/.36)**2) for dx,dq in DP); R=lambda x,q:1+pu+k*q0(x,q)*(.20+.16*np.sin(x*17)*np.sin(q*15)); V.set(R); seta(V.i,'red',np.clip(q0(V.X,V.Q)*1.3*k,0,1).ravel()); f=1; adv=t*1.7; GL((0,.6,0),2.2,.22*k*(.7+.3*math.sin(t*6)),1.8)
        else: V.set(lambda x,q:1+pu); f=1; adv=t*EV.get('fl',1.8)
        x,Rt=flow(D,adv); R_.set(Rt,np.stack([x,D['y']*f+.05,D['z']*f],1))
        if EV.get('tis',MD=='leak'): sh=1+.02*np.sin(t*2+TP[:,0]*3); push=1+.10*k; X=TP*A3([1,push,push]); TB.set(np.eye(3)[None]*sh[:,None,None],X); TN.set(np.eye(3)[None]*sh[:,None,None],X+A3([0,-.05,0]))
        if MD=='leak':
            a=EV['pr']+.25; age=(t-a)*.62-W0[:,0]*1.1; on=age>0; u=np.clip(age,0,1.6); q=np.radians(80+200*W0[:,1]); q=np.where(W0[:,1]<.5,np.radians(76+18*W0[:,2]),np.radians(284-18*W0[:,2])); r=.85+1.9*np.minimum(u,1.0+.35*W0[:,3]); X=np.stack([(W0[:,4]-.5)*7.5+.12*np.sin(t*2+W0[:,5]*6),-np.cos(q)*r-.35*np.minimum(u,1),np.sin(q)*r],1); WB.set(X,np.where(on,(.075+.085*W0[:,5])*np.clip(u*4,.0,1),0))
        if MD in('sugar','lining'):
            kn=np.clip(EV.get('s0',0)+(EV.get('s1',1)-EV.get('s0',0))*sm(t,*EV.get('st',[0,.1])),0,1)*ns; w=np.clip(kn-np.arange(ns),0,1); x=(SD['x0']+adv*SD['v']+L_)%(2*L_)-L_; Rk=rots(np.stack([SA_[:,0]*6+t*1.5,SA_[:,1]*6+t],1)); SG.set(Rk*np.maximum(w,1e-5)[:,None,None]*EV.get('ss',1.),np.where((w>.01)[:,None],np.stack([x,SD['y']-.12,SD['z']],1),away))
        view(t); return dict(up=(0,-.3,1.9),wall=(0,-.25,1.15),mid=(0,-.6,0),dn=(0,-.3,-1.9))
if MD in('squeeze','plug'):
    hx=.62; HO=lambda x,q:abs(x+.10*math.sin(q*7))<hx*(1-.0*q) and q<math.radians(122); V=Ves(1.02,.36,hole=HO,nx=190); keyl((0,0,.4),1.05,.92); n=EV.get('n',80); D=fx(n,.62); R_=RB(n); RL=RB(60); LQ=g.random((60,6)); np_=EV.get('np',64); PT=Plate(np_,EV.get('pr_',.20)); PQ=g.random((np_,7))
    qs=np.radians(np.linspace(78,122,12)); RI=[Tube('rim',12,V.M['med'],10) for _ in(0,1)]
    # where each platelet ends up: a plug filling the gap
    TG=[]; k=0
    while len(TG)<np_ and k<40000:
        k+=1; p=A3([g.uniform(-.80,.80),g.uniform(-.50,.40),g.uniform(.72,1.62)]); 
        if abs(p[0])>.62+.22*(p[2]<.95 or p[2]>1.40) : continue
        if any(np.linalg.norm(p-o)<.215 for o in TG): continue
        TG.append(p)
    TG=A3(TG); np_=len(TG); PT.n=np_; TG=TG[np.argsort(np.abs(TG[:,0])*-1+g.random(np_)*.35)]; PT=Plate(np_,.20); PQ=PQ[:np_]
    NF_=EV.get('nf',46); FB=[Tube('fb',26,clay('fib',(.98,.80,.30),.30,.6,emit=.25) if i==0 else bpy.data.materials['fib'],7) for i in range(NF_)]; FC=[]
    for i in range(NF_): a=A3([-g.uniform(.55,1.25),g.uniform(-.62,.1),g.uniform(.85,1.62)]); b=A3([g.uniform(.55,1.25),g.uniform(-.62,.1),g.uniform(.85,1.62)]); m1=(a*2+b)/3+g.normal(size=3)*.12; m2=(a+2*b)/3+g.normal(size=3)*.12; m1[1]-=.28; m2[1]-=.28; FC.append(spline([a,m1,m2,b],26))
    TR=g.random((26,6)); RT_=RB(26,None,.27); TT=np.stack([TR[:,0]*1.5-.75,-.40-.30*TR[:,1],.82+.85*TR[:,2]],1)
    def pose(t):
        sq=sm(t,EV.get('sq',-9),EV.get('sq',-9)+.8); pl=EV.get('pl',99); fb=EV.get('fb',99); tr=EV.get('tr',99); pu=.03*math.sin(t*6.5)
        fr=lambda x:1-sq*(.36*np.exp(-(x/1.9)**2)); V.set(lambda x,q:(1.02+pu)*fr(x),lambda x,q:.36*(1+.32*sq*np.exp(-(x/1.9)**2)))
        for i,o in enumerate(RI): xx=(hx if i else -hx)+0*qs-.10*np.sin(qs*7); f=float(fr(hx)); r=1.02*f+.19; o.set(np.stack([xx,-np.cos(qs)*r,np.sin(qs)*r],1),.20*(1+.3*sq))
        seal=max(sm(t,pl+.6,pl+1.8)*.75,sm(t,fb+.4,fb+1.4)*.9 if fb<90 else 0,sm(t,tr+.2,tr+1.) if tr<90 else 0) if min(pl,fb,tr)<90 else 0
        x,Rt=flow(D,t*1.7); fz=1-sq*(.36*np.exp(-(x/1.9)**2)); R_.set(Rt,np.stack([x,D['y']*fz+.05,D['z']*fz*.95],1))
        age=((t+3)*(.62-.30*sq)-LQ[:,0]*1.0)%1.0; on=(LQ[:,1]>(.0+.55*sq))&(LQ[:,1]>seal*1.05); zz=-.2+age*(3.1); w=np.where(zz>1.5,.35+(zz-1.5)*.7,.42*(1-.36*sq)); X=np.stack([(LQ[:,2]-.5)*2*w,-.25-.5*LQ[:,3]*0+(LQ[:,3]-.5)*.5,zz],1); RL.set(rots(LQ[:,3:5]*6+t*3)*np.where(on,np.clip(age*8,0,1)*np.clip((1-age)*6,0,1),1e-5)[:,None,None],np.where(on[:,None],X,away))
        if pl<90:
            ta=pl+np.arange(np_)/np_*EV.get('pd',1.5); u=np.clip((t-ta+.55)/.55,0,1); u=u*u*(3-2*u); side=np.sign(PQ[:,0]-.5); st=np.stack([side*(3.2+PQ[:,1]*2.4),(PQ[:,2]-.7)*.8,(PQ[:,3]-.5)*1.1],1); st[:,0]+=np.where(u<=0,.25*np.sin(t*2+PQ[:,4]*6),0); mid=TG*A3([.55,1,.35]); X=((1-u)**2)[:,None]*st+(2*u*(1-u))[:,None]*mid+(u**2)[:,None]*TG; k=np.clip((t-ta)/.30,0,1); wob=.012*np.sin(t*7+PQ[:,5]*6); X[:,2]+=wob; PT.set(X,PQ[:,4:6]*6+(1-u)[:,None]*t*4,k,1+.35*np.sin(np.pi*np.clip((t-ta)/.4,0,1)))
        else: PT.set(np.tile(away,(np_,1)),PQ[:,4:6],0)
        for i,(o,c) in enumerate(zip(FB,FC)):
            u=sm(t,fb+i/NF_*EV.get('fd',1.5),fb+i/NF_*EV.get('fd',1.5)+.45) if fb<90 else 0
            if u<=0: o.o.hide_render=True; continue
            o.o.hide_render=False; m_=np.linspace(0,u,26); o.set(np.stack([np.interp(m_,np.linspace(0,1,26),c[:,j]+(.012*math.sin(t*5+i) if j==2 else 0)) for j in range(3)],1),.026)
        if tr<90: ta=tr+TR[:,3]*1.2; u=np.clip((t-ta+.5)/.5,0,1); u=u*u*(3-2*u); X=TT*u[:,None]+(TT*A3([1.4,1,.0])+A3([0,.1,-.2]))*(1-u)[:,None]; RT_.set(rots(TR[:,3:5]*6+(1-u)[:,None]*5),np.where((u>0)[:,None],X,away))
        else: RT_.set(rots(TR[:,3:5]),np.tile(away,(26,1)))
        view(t); return dict(hole=(0,-.4,1.25),rim=(.9,-.3,1.4))
if MD=='plaque':
    V=Ves(1.02,.38); attrmix(V.M['inn'],'red',(.5,.02,.02)); keyl((0,0,0),1.05,.92); nx,nq=120,40; xx=np.linspace(-2.5,2.5,nx); qq=np.radians(np.linspace(180,282,nq)); X,Q=np.meshgrid(xx,qq,indexing='ij'); pm=lumpy(clay('plq',(.95,.62,.12),.28,.7,col2=(.99,.76,.30),cs=2.5),2.6,.6,.12); attrmix(pm,'crk',(.42,.01,.015)); PL=mesh('pl',np.zeros((nx*nq,3)),gridf(nx,nq),pm); CF=mesh('pc',np.zeros((nx*2,3)),gridf(nx,2),pm); PH=EV.get('ph',1.05)
    n=EV.get('n',90); D=fx(n,.80); R_=RB(n); np_=70; PQ=g.random((np_,7)); PT=Plate(np_,.17); nc=EV.get('nc',130); CQ=g.random((nc,7)); RC=RB(nc,clay('rcl',(.50,.006,.010),.26,.6),.27); G_=glow((1,.05,.02)); CP=[]; k=0
    def top(x): return -1.02+PH*np.exp(-(np.abs(x)/1.45)**2.6)
    while len(CP)<nc and k<60000:
        k+=1; p=A3([g.normal()*1.0,g.uniform(-.75,.55),g.uniform(-.9,1.0)]); 
        if p[2]<top(p[0])+.10 or p[1]**2+p[2]**2>.86 or abs(p[0])>2.1: continue
        if any(np.linalg.norm(p-o)<.21 for o in CP): continue
        CP.append(p)
    CP=A3(CP); CP=CP[np.argsort(np.linalg.norm(CP-A3([0,-.2,.1]),axis=1)+.3*g.random(len(CP)))]; nc=len(CP); bpy.data.objects.remove(RC.o); RC=RB(nc,bpy.data.materials['rcl'],.27); CQ=CQ[:nc]; pi_=g.choice(nc,min(nc,np_),replace=False); FB=[Tube('fb',22,clay('fib',(.98,.80,.30),.30,.6,emit=.25) if i==0 else bpy.data.materials['fib'],6) for i in range(26)]; FC=[spline([A3([-1.3+g.random()*.6,g.uniform(-.85,-.3),g.uniform(-.1,.8)]),A3([g.uniform(-.3,.3),-.86,g.uniform(.0,.7)]),A3([.7+g.random()*.6,g.uniform(-.85,-.3),g.uniform(-.1,.8)])],22) for _ in range(26)]
    def pose(t):
        global PH
        if 'grow' in EV: PH=float(smk(t,[(a,b) for a,b in EV['grow']]))
        cr=EV.get('crack',99); cl=EV.get('clot',99); cd=EV.get('cd',2.2); o_=sm(t,cr,cr+.25)*(1+.0*t); pu=.03*math.sin(t*6.5); V.set(lambda x,q:1.02+pu); fill=sm(t,cl,cl+cd) if cl<90 else 0
        w=(.02+.20*o_); gx=X+.10*np.sin(Q*9)+.05*np.sin(Q*21); cg=o_*np.exp(-np.abs(gx/ (w+1e-3))**2.2); h=np.exp(-(np.abs(X)/1.45)**2.6)*(1+.07*np.sin(X*5+Q*3)); zb=-1.02*np.abs(np.sin(np.minimum(Q,np.radians(270))))*0
        yw,zw=-np.cos(Q)*(1.0+pu),np.sin(Q)*(1.0+pu); lift=PH*h*np.clip(np.sin((Q-math.radians(180))/math.radians(102)*np.pi*.5),0,1)**.7*(1-.62*cg); Z=np.minimum(zw+lift,1.2); Yf=yw*(1-.05*h); P1=np.stack([X,Yf,Z],-1); setv(PL,P1.reshape(-1,3)); seta(PL,'crk',np.clip(cg*1.2,0,1).ravel()); e=P1[:,-1]; b=np.stack([xx,-math.cos(qq[-1])*1.0+0*xx,math.sin(qq[-1])*1.0+0*xx],1); setv(CF,np.stack([e,b*A3([1,1.02,1.06])],1).reshape(-1,3)); seta(CF,'crk',np.repeat(cg[:,-1],2)*.8)
        adv=t*1.7 if cl>90 else 1.7*(min(t,cl)+(1-math.exp(-max(0,t-cl)/ (cd*.45)))*cd*.45); x=D['x0']+adv*D['v']; xw=(x+L_)%(2*L_)-L_; gone=(cl<90)&(xw>1.6) if cl<90 else np.zeros(n,bool); z=np.clip(D['z'],-1,1); tp=top(xw); mid=(tp+.95)/2; hf=(.95-tp)/2*.80; zz=mid+z/.80*hf; y=D['y']*.85
        if cl<90: k=sm(t,cl+cd*.35,cl+cd); xw=np.where(gone,xw+k*6,xw); xw=np.where((~gone)&(xw>-1.9)&(k>0),xw-(k)*np.clip(xw+2.4,0,3)*.8,xw)
        R_.set(flow(D,adv)[1],np.stack([xw,y,zz],1))
        if cl<90: u=np.clip((fill*1.08*nc-np.arange(nc))/6,0,1); u=u*u*(3-2*u); st=CP+A3([-2.6,0,.1]); XX=st*(1-u)[:,None]+CP*u[:,None]; XX[:,2]=np.maximum(XX[:,2],top(XX[:,0])+.12); RC.set(rots(CQ[:,:2]*6+(1-u)[:,None]*4)*np.maximum(u,1e-5)[:,None,None],np.where((u>0)[:,None],XX+A3([0,0,.01*math.sin(t*6)]),away)); up=np.zeros(np_); uu=u[pi_]; m_=len(pi_); Xp=np.tile(away,(np_,1)); Xp[:m_]=np.where((uu>0)[:,None],XX[pi_]+A3([.0,-.16,.06]),away); up[:m_]=uu; PT.set(Xp,PQ[:,:2]*6,up*sm(t,cl,cl+.5))
        else: RC.set(rots(CQ[:,:2]),np.tile(away,(nc,1))); PT.set(np.tile(away,(np_,1)),PQ[:,:2],0)
        for i,(o,c) in enumerate(zip(FB,FC)): u=sm(t,cl+cd*(.35+.5*i/26),cl+cd*(.35+.5*i/26)+.4) if cl<90 else 0; o.o.hide_render=u<=0; (o.set(np.stack([np.interp(np.linspace(0,u,22),np.linspace(0,1,22),c[:,j]) for j in range(3)],1),.022) if u>0 else None)
        G_((0,-.5,-.1),1.9,(.30*o_+.25*fill)*(.75+.25*math.sin(t*7)),.8); view(t); return dict(plq=(0,-.6,-.2),crk=(0,-.7,.1),clot=(0,-.7,.45))
if MD=='valve':
    WK=EV.get('weak',0); mats=dict(inn=clay('inn',(.60,.52,.82),.24,.7,.08,3,.05),med=clay('med',(.13,.14,.55),.34,.5,.3,5,.05,stretch=(3,1,1)),adv=clay('adv',(.10,.16,.62),.36,.45)); V=Ves(1.,.17,mats=mats,L=8.,nx=170); keyl((0,0,0),1.15,.92); VX=EV.get('vx',[-4.2,-.6,3.0]); LFm=attrmix(clay('lf',(.98,.80,.56),.24,.8,.10,4,.03,emit=.10),'bad',(.95,.05,.03)); nu,nv=16,22; LF=[]; LN=1.15
    for vx in VX:
        for s_ in(1,-1): LF.append((vx,s_,Grid('lf',nu,nv,LFm) if 'Grid' in globals() else mesh('lf',np.zeros((nu*nv,3)),gridf(nu,nv),LFm)))
    n=EV.get('n',150); D=fx(n,.70,1.,8.); D['v']=1+.0*D['v']; R_=RB(n,clay('rbc',(.62,.010,.03),.22,.7),.25)
    if EV.get('mus'):
        MU=clay('mus','mus',.34,.5,.6,3,.07,stretch=(.35,2.2,2.2),col2=(.76,.16,.12),cs=1.6); MS=[]
        for s_ in(1,-1): a=np.linspace(-6.2,6.2,80); b=np.linspace(0,2*np.pi,49)[:-1]; o=mesh('ms',np.zeros((80*48,3)),[(i*48+j,i*48+(j+1)%48,(i+1)*48+(j+1)%48,(i+1)*48+j) for i in range(79) for j in range(48)],MU); MS.append((s_,o,a,b))
    PU=EV.get('pulse',[.2,1.3,2.4,3.5]); GL=glow((1,.05,.02))
    def pose(t):
        ph=0.; vel=0; sq=0
        for p in PU: ph+=sm(t,p,p+.55)*1.5-sm(t,p+.60,p+.85)*.13; vel=max(vel,math.sin(math.pi*min(1,max(0,(t-p)/.62)))); sq=max(sq,sm(t,p-.05,p+.18)*(1-sm(t,p+.45,p+.85)))
        op=vel; wk=sm(t,EV.get('wk',0),EV.get('wk',0)+.6) if WK else 0; st=EV.get('str',0)*sm(t,EV.get('wk',0)+.6,EV.get('wk',0)+2.2) if WK else 0; fall=max(0,t-EV.get('wk',0)-.15)**1.25*1.15 if WK else 0
        Rf=lambda x,q=0:1-(.34*sq*np.exp(-((x+.6)/2.6)**2) if EV.get('mus') else 0)+st*(.55*np.exp(-((x+3.0)/2.4)**2)+.10*np.sin(x*2.2))+.015*math.sin(t*5); V.set(Rf)
        for vx,s_,o in LF:
            u=np.linspace(0,1,nu)[:,None]; q=np.radians(np.linspace(80,180,nv))[None]; r=Rf(vx+u*LN); yw=-np.cos(q)*r*.995; zw=np.sin(q)*r*.995*s_; bad=wk if (vx<1 or WK>1) else 0; c=(1-.62*op)*(1-.55*bad)+.0; c=c*(1-.06*math.sin(t*9+vx)*bad); f=u**.75; z=zw*(1-c*f)+s_*.012; bul=(1-op)*.16*np.sin(np.pi*u)*(1-bad); x=vx+u*LN-bul*np.abs(np.sin(q)); x=x+LN*.18*(1-np.sin(np.clip((q-np.radians(80))/np.radians(100),0,1)*np.pi))*u*-1; X=np.stack([np.broadcast_to(x,(nu,nv)),np.broadcast_to(yw,(nu,nv)),z],-1); setv(o,X.reshape(-1,3)); seta(o,'bad',np.full(nu*nv,.85*bad*(.8+.2*math.sin(t*8))))
        x=(D['x0']+ph-fall*(.75+.5*D['e'][:,2]/6.28)+8)%16-8; r=Rf(x); z=D['z']*r; y=D['y']*r
        for vx in VX:      # narrow gate between the two flaps
            u=(x-vx)/LN; ins=(u>-.05)&(u<1.25); bad=wk if (vx<1 or WK>1) else 0; c=(1-.62*op)*(1-.55*bad); lim=np.clip(1-c*np.clip(u,0,1)**.75,.10,1)*.80; z=np.where(ins,np.clip(z,-lim*r,lim*r),z)
        big=EV.get('pool',0)*st; R_.set(rots(D['e'][:,:2]+np.stack([ph+fall*0+t*.3,ph*.8+t*.4],1) if False else np.stack([D['e'][:,0]+ph+t*.3-fall,D['e'][:,1]+.8*ph+.4*t],1)),np.stack([x,y+.06,z],1))
        if EV.get('mus'):
            for s_,o,a,b in MS: A_,B_=np.meshgrid(a,b,indexing='ij'); h=1.15*(1+.42*sq*np.exp(-((A_+.6)/2.4)**2))*np.sqrt(np.clip(1-(A_/6.6)**2,.02,1)); off=1.22+1.15-.25*sq*0; cz=s_*(1.24+1.15*np.sqrt(np.clip(1-(A_/6.6)**2,.02,1))-.34*sq*np.exp(-((A_+.6)/2.6)**2)+.0); o_z=cz+h*np.sin(B_)*.98; setv(o,np.stack([A_,.35-1.15*h*np.cos(B_),o_z],-1).reshape(-1,3))
        GL((-.1,-.4,0),1.3,.45*wk*(.7+.3*math.sin(t*7))*EV.get('gk',1),1.0); view(t); return dict(v0=(VX[0]+.8,-.6,0),v1=(VX[1]+.8,-.6,0),v2=(VX[2]+.8,-.6,0),mus=(-.6,-1.,2.4),low=(-3,-.8,0))
run(pose)
