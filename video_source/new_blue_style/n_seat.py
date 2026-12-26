# who gets the seat? EV m: co (red cell with seats: oxygen = light blue, carbon monoxide = dark; at 'steal' some seats are taken, at 'back' they are given back) | nap (brain cell: sleepy chemical = blue, caffeine = gold; 'sit' they land, 'caf' caffeine throws them out)
MD=EV['m']; CM=EV['cam']; g=np.random.default_rng(EV.get('seed',4))
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
es=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
if MD=='co':
    v,f=disc(90,40,2.3); D_=mesh('rbc',v,f,clay('rbc',(.72,.012,.012),.20,.8)); VV=A3(v); r=np.linalg.norm(VV[:,:2],axis=1); nn=vnorm(VV,A3(f)); nn*=np.sign((nn*VV*A3([0,0,1])).sum(1).mean()); cand=np.where((VV[:,2]>0)&(r>.30)&(r<2.10))[0]; ix=[]; k=0; ns=EV.get('ns',26)
    while len(ix)<ns and k<9000:
        k+=1; i=int(g.choice(cand))
        if all(np.linalg.norm(VV[i]-VV[j])>.60 for j in ix): ix.append(i)
    ns=len(ix); nc=EV.get('nc',5); front=sorted(range(ns),key=lambda i:abs(np.linalg.norm(VV[ix[i]][:2])-1.1))[:nc*2]; TK=np.zeros(ns,bool); TK[front[::2]]=True; ix=A3(ix).astype(int)
    seat=Batch('st',*lathe_vf() ,ns,clay('seat',(.95,.16,.10),.25,.8)) if False else None; q=np.linspace(0,2*np.pi,20); RG=[Tube('rg',20,clay('sr',(1.,.30,.22),.2,.8),8) for _ in range(ns)]; O2=Balls(ns,clay('o2',(.55,.86,1.),.10,1.,emit=.22),1.,(20,14)); O3=Balls(ns,bpy.data.materials['o2'],1.,(20,14)); C1=Balls(nc,clay('co1',(.035,.035,.045),.18,.9),1.,(20,14)); C2=Balls(nc,clay('co2',(.32,.33,.38),.2,.9),1.,(18,12))
    oth=Batch('rb',*disc(26,14,1.0),7,bpy.data.materials['rbc']); oq=g.random((7,5)); SQ=g.random((ns,7)); keyl((0,0,0),1.2,.92); ts=EV.get('steal',99); tb=EV.get('back',99); it=np.where(TK)[0]; dl=np.zeros(ns); dl[it]=np.arange(nc)*EV.get('dt',.22)
    def pose(t):
        T_=E(math.radians(62)+.05*math.sin(t*1.3),math.radians(12)+.05*math.sin(t*1.1),EV.get('rv',.07)*t+EV.get('r0',0)); setv(D_,VV@T_.T); P0=VV[ix]@T_.T; N0=nn[ix]@T_.T
        for i,R in enumerate(RG):
            a=np.cross(N0[i],[0,0,1.]); a/=np.linalg.norm(a)+1e-9; b=np.cross(N0[i],a); R.set(P0[i]+N0[i]*.035+(np.cos(q)[:,None]*a+np.sin(q)[:,None]*b)*.235,.045)
        far=np.stack([(SQ[:,1]-.5)*8,-3.2-1.5*SQ[:,2],np.sign(SQ[:,3]-.5)*(3.6+SQ[:,3]*2)],1); s_=es((t-ts-dl)/.55); b_=es((t-tb-dl-.15)/.60)
        u=np.where(TK,np.clip(1-s_+b_,0,1),1.); X=far*(1-u)[:,None]+(P0+N0*.15)*u[:,None]; w=.03*np.sin(t*3+SQ[:,4]*6)
        A=N0*0+np.cross(N0,[0,0,1.]); A/=np.linalg.norm(A,axis=1)[:,None]+1e-9; O2.set(X+A*.095,.135*(1+w)); O3.set(X-A*.095,.135*(1+w)); c=(s_*(1-es((t-tb-dl)/.55)))[it]; Y=far[it]*A3([-1,1,1])*(1-c)[:,None]+(P0[it]+N0[it]*.17)*c[:,None]; sz=np.where(c>.001,1.,1e-4); C1.set(Y+A[it]*.10,.16*sz); C2.set(Y-A[it]*.12,.125*sz)
        oth.set(rots(oq[:,:2]*6+t*.5),np.stack([-7+14*((oq[:,2]+t*.03)%1),3.5+3*oq[:,3],-4+8*oq[:,4]],1)); view(t); return dict(c=(0,-1,0),top=(0,-1,2.0),co=tuple(Y[0]),ox=tuple(X[~TK][0]))
if MD=='nap':
    DX=EV.get('dx',[-2.5,0.,2.5]); lm1=clay('lh',(.95,.45,.55),.22,.8); lm2=clay('lt',(.98,.82,.62),.35,.5); xs=np.arange(-7.2,7.21,.30); ys=np.arange(0,2.0,.31); P_=A3([(x+(j%2)*.15,y,0) for j,y in enumerate(ys) for x in xs]); keep=np.ones(len(P_),bool)
    for d in DX: keep&=~((np.abs(P_[:,0]-d)<.60)&(P_[:,1]<1.3))
    P_=P_[keep]; HB=Balls(len(P_)*2,lm1,1.,(14,10)); TLs=Batch('tl',[(r*math.cos(a),r*math.sin(a),z) for z,r in((-.19,.045),(.19,.045)) for a in np.linspace(0,2*np.pi,9)[:-1]],[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)],len(P_)*4,lm2)
    pm=clay('rc','purple',.18,.85); CH=[]      # the receptor: a cup in the membrane
    for d in DX: e=empty([lathe([(0,-.95),(.34,-.90),(.50,-.60),(.60,.25),(.66,.50),(.60,.60),(.50,.50),(.42,.16),(.24,.02),(0,-.02)],pm,40)]); e.location=(d,.30,0); CH.append(e)
    bm_=clay('ad',(.03,.16,.95),.12,1.,emit=.12); ye=clay('cf',(1.,.52,.02),.14,1.,emit=.22); wh=clay('ew','white',.15,.8,emit=.2); dk=clay('ey','dark',.1,1.)
    def face(sleepy,p):      # two eyes so you can tell who is who
        a=[]
        for x in(-.16,.16):
            if sleepy: T_=Tube('el',12,dk,6); q=np.linspace(math.radians(200),math.radians(340),12); T_.set(np.stack([x+.09*np.cos(q),0*q-.44,.10+.07*np.sin(q)],1),.022); a.append(T_.o)
            else: v,f=ball(18,12,.10); o=mesh('w',v,f,wh); o.location=(x,-.40,.08); a.append(o); v,f=ball(14,10,.055); o=mesh('p',v,f,dk); o.location=(x,-.48,.08); a.append(o)
        return a
    def blob(m,cube): o=rbox((.74,.70,.70),m,.20,seg=6) if cube else mesh('b',*ball(36,24,.43),m); return o
    AD=[empty([blob(bm_,0),*face(1,0)]) for _ in DX]; CF_=[empty([blob(ye,1),*face(0,0)]) for _ in DX] if 'caf' in EV else []; nb=EV.get('nb',16); BB=Balls(nb,bm_,1.,(18,12)); bq=g.random((nb,5)); BY=Balls(nb,ye,1.,(18,12)) if 'caf' in EV else None; keyl((0,0,.3),1.45,.92); SI=EV.get('sit',-9); CA=EV.get('caf',99); dt=EV.get('dt',.35)
    def pose(t):
        wv=lambda x,y:.06*np.sin(x*1.3+t*1.6)+.05*np.sin(y*2+t); z=wv(P_[:,0],P_[:,1]); X=np.concatenate([P_+np.stack([0*z,0*z,z+.42],1),P_+np.stack([0*z,0*z,z-.42],1)]); HB.set(X,.158); T4=np.concatenate([P_+np.stack([0*z+dx,0*z,z+dz],1) for dx in(-.06,.06) for dz in(.20,-.20)]); TLs.set(np.tile(np.eye(3),(len(T4),1,1)),T4)
        for i,d in enumerate(DX):
            zd=float(wv(d,.3)); CH[i].location=(d,.30,zd+.05); c0=CA+i*dt; k=back(np.clip((t-SI-i*dt+.45)/.45,0,1)) if t<SI+i*dt else 1.; s=es((t-c0+.08)/.55); u=float(es((t-SI-i*dt+.45)/.45)); zz=zd+.62+(1-u)*3.6
            side=-1 if i%2==0 else 1; AD[i].location=(d+side*1.25*float(s)+.10*math.sin(t*1.7+i)*float(s),.10-.7*float(s),zz+1.75*math.sin(math.pi*min(1.,float(s)*.62))+.05*math.sin(t*2+i)); AD[i].rotation_euler=(0,side*2.0*float(s)*(1-.0)+.06*math.sin(t*2.1+i),0); AD[i].scale=(max(1e-3,u),)*3
            if CF_: c=float(es((t-c0+.35)/.40)); CF_[i].location=(d,.08,zd+.66+(1-c)*3.8); CF_[i].rotation_euler=(0,(1-c)*2.5+.05*math.sin(t*6+i),0); q_=1+.12*math.exp(-max(0,t-c0-.05)*6)*math.sin(max(0,t-c0-.05)*22); CF_[i].scale=(max(1e-3,min(1,c*4))*(2-q_),max(1e-3,min(1,c*4)),max(1e-3,min(1,c*4))*q_)
        Y=np.stack([-6+12*((bq[:,0]+t*.02)%1),.3+1.8*bq[:,1],2.3+3.0*bq[:,2]+.12*np.sin(t*1.5+bq[:,3]*6)],1); gr=np.clip((t-EV.get('b0',-9)-bq[:,4]*EV.get('bd',.01))/.4,0,1); BB.set(Y,.23*np.maximum(gr,1e-3))
        if BY: h=np.clip((t-CA+.8-bq[:,4]*1.0)/.4,0,1); BY.set(Y*A3([-1,1,1])+A3([.4,0,.35]),.24*np.maximum(h,1e-3))
        view(t); return dict(seat=(DX[len(DX)//2],-.5,.6),up=(0,0,2.2))
run(pose)
