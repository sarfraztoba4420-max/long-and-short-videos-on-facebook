# organs. EV m: belly (slab through the belly: soft fat under the skin, muscle wall, hidden fat round the organs) | glom (kidney filter) | retina | pancreas | kidney
MD=EV['m']; CM=EV['cam']; g=np.random.default_rng(EV.get('seed',4)); N2='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz2/'
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
def part(i): d=np.load(N2+i+'.npz'); return d['V'].astype(float)*100,d['F']
def smooth(V,F,k): 
    e=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0); d=np.zeros(len(V)); np.add.at(d,e[:,0],1); np.add.at(d,e[:,1],1); V=V.copy()
    for _ in range(k): q=np.zeros_like(V); np.add.at(q,e[:,0],V[e[:,1]]); np.add.at(q,e[:,1],V[e[:,0]]); V=.5*V+.5*q/np.maximum(d,1)[:,None]
    return V
if MD=='belly':
    # drawn from an axial cut at the level of the second-third lumbar vertebra. units: 4 cm. the viewer faces the person, so their left is +x. front is -y. the cut face looks up
    na=180; A=np.linspace(0,2*np.pi,na+1)[:-1]; HT=1.15
    def ell(a,b,p=2.3,fy=0): c,s=np.cos(A),np.sin(A); r=(np.abs(c/a)**p+np.abs(s/b)**p)**(-1/p); return np.stack([r*c,r*s+fy],1)
    def rings(hid,soft):      # skin, soft fat, muscle, cavity outlines
        cav=ell(2.95+.42*hid,1.80+.50*hid,2.3,-.12-.16*hid); front=np.clip(-np.sin(A),0,1); nn=cav/np.linalg.norm(cav,axis=1)[:,None]; mw=.24+.10*np.clip(1-np.abs(np.cos(A))*2.2,0,1)*front+.62*np.clip(np.sin(A),0,1)**1.5; mus=cav+nn*mw[:,None]; sf=(.22+.46*soft)*(1+.25*front)*(1-.25*np.clip(np.sin(A),0,1)); fat=mus+nn*sf[:,None]; sk=fat+nn*.10; return cav,mus,fat,sk
    M=dict(sk=skinmat('skn',1.2),fat=lumpy(clay('fat','fat',.32,.55,col2=(.98,.72,.22),cs=3.2),2.4,.7,.12),mus=clay('mus','mus',.34,.5,.5,5,.05,col2=(.76,.16,.12),cs=2.5),cav=clay('cavm',(.80,.24,.19),.4,.4,emit=.22))
    def band(name,m): return mesh(name,np.zeros((na*6,3)),[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(5) for i in range(na)],m)
    TS=band('top_s',M['sk']); TF=band('top_f',M['fat']); TM=band('top_m',M['mus']); SK_=mesh('side',np.zeros((na*8,3)),[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(7) for i in range(na)],M['sk']); IN=mesh('inn',np.zeros((na*2,3)),[(i,(i+1)%na,na+(i+1)%na,na+i) for i in range(na)],M['cav']); FLO=mesh('flo',np.zeros((na+1,3)),[(i,(i+1)%na,na) for i in range(na)],M['cav'])
    WL=[]
    def blob(name,pts,m,h=HT,bev=.10,z=0): pts=spline(A3([(*p,0) for p in pts+pts[:1]]),60)[:-1,:2]; n=len(pts); c=pts.mean(0); V=[];
    def lump(c,r,m,hh=.9,sq=1.,seed=0,rot=0,z=0.):      # soft organ stump with a rounded top
        n=44; a=np.linspace(0,2*np.pi,n+1)[:-1]; no=1+.07*np.sin(a*3+seed)+.04*np.sin(a*5+seed*2); X=np.stack([np.cos(a)*r*no,np.sin(a)*r*sq*no],1)@A3([[math.cos(rot),math.sin(rot)],[-math.sin(rot),math.cos(rot)]]); V=[]
        for k,(f,zz) in enumerate(((1,-hh),(1,-.10),(.965,-.03),(.90,0),(.5,.015),(.001,.02))): V+=[(c[0]+p[0]*f,c[1]+p[1]*f,z+zz) for p in X]
        return mesh('lp',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(5) for i in range(n)],m)
    bow=clay('bow',(.90,.42,.36),.24,.8,.15,5,.04); bin_=clay('bin',(.50,.12,.09),.4,.4); liv=clay('liv',(.33,.045,.03),.2,.8,.2,8,.02); kid=clay('kid',(.50,.07,.05),.24,.8); med=clay('kme',(.74,.24,.18),.3,.6); bo=clay('bone','bone',.45,.3,.4,14,.02); mar=clay('mar',(.80,.52,.36),.6,.1,.7,18,.03); ORG=[]
    def loop(c,r,sq=1.,rot=0,seed=0): o=[lump(c,r,bow,1.,sq,seed,rot),lump(c,r*.62,bin_,.2,sq,seed+1,rot,.012)]; e=empty(o); ORG.append((e,A3(c))); return e
    for c,r,sq,rot in (((-.35,-1.15),.36,.80,.2),((.55,-1.22),.38,.78,-.3),((1.35,-.92),.36,.85,.5),((-.95,-.72),.34,.85,-.4),((.18,-.52),.36,.80,.1),((.98,-.26),.33,.85,.8),((1.72,-.30),.30,.9,.3),((-.38,.02),.30,.85,.5)): loop(c,r,sq,rot,c[0]*3)
    ORG.append((empty([lump((2.28,.20),.36,bow,1.,1.05,2),lump((2.28,.20),.25,bin_,.2,1.05,3,0,.012)]),A3([2.28,.20])))
    lv=lump((-1.98,-.35),.80,liv,1.,1.25,.4,.25); ORG.append((empty([lv]),A3([-1.98,-.35])))
    for s in(1,-1): ORG.append((empty([lump((s*1.42,.86),.42,kid,1.,1.18,1,s*-.5),lump((s*1.36,.84),.25,med,.2,1.2,2,s*-.5,.012)]),None))
    vb=[lump((0,.98),.52,bo,1.,.78,9),lump((0,.98),.43,mar,.2,.76,9,0,.012),lump((0,1.86),.13,bo,1.,2.2,3),*[lump((s*.36,1.52),.15,bo,1.,1.5,4,s*.7) for s in(1,-1)],*[lump((s*.80,1.72),.13,bo,1.,2.2,4,s*-1.35) for s in(1,-1)],lump((0,1.50),.17,clay('cord',(.95,.88,.62),.3,.6),1.,.9,1)]
    ao=[lump((.16,.36),.165,clay('aor','red',.2,.8),1.,1,5),lump((.16,.36),.11,clay('aoi',(.40,.004,.006),.3,.6),.2,1,5,0,.012)]; iv=[lump((-.34,.40),.19,clay('ivc','blue',.2,.8),1.,.8,6),lump((-.34,.40),.135,clay('ivi',(.02,.02,.20),.3,.6),.2,.8,6,0,.012)]
    psm=[lump((s*.80,1.12),.30,M['mus'],1.,1.2,7) for s in(1,-1)]
    # hidden fat: lumps filling every gap
    vf=lumpy(clay('vfat',(1,.30,.015),.24,.7,col2=(1,.40,.04),cs=3),3.2,.7,.09); FP=[]; bl=[(c[0],c[1],r) for c,r in (((-.35,-1.15),.36),((.55,-1.22),.38),((1.35,-.92),.36),((-.95,-.72),.34),((.18,-.52),.36),((.98,-.26),.33),((1.72,-.30),.30),((-.38,.02),.30),((2.28,.20),.36),((-1.98,-.35),.72),((-1.9,.3),.45),((1.42,.86),.42),((-1.42,.86),.42),((0,.98),.52),((.16,.36),.16),((-.34,.40),.19),((.8,1.12),.28),((-.8,1.12),.28))]; k=0
    cav0=rings(1,1)[0]; rc=np.linalg.norm(cav0-A3([0,-.28]),axis=1); an0=np.arctan2(cav0[:,1]+.28,cav0[:,0]); od=np.argsort(an0)
    while len(FP)<230 and k<60000:
        k+=1; p=A3([g.uniform(-3.4,3.4),g.uniform(-2.5,1.9)]); d=np.hypot(p[0],p[1]+.28); lim=np.interp(math.atan2(p[1]+.28,p[0]),an0[od],rc[od]); r=g.uniform(.13,.24)
        if d+r*.7>lim or any(math.hypot(p[0]-a,p[1]-b)<c+r*.45 for a,b,c in bl) or any(math.hypot(p[0]-a,p[1]-b)<(r+c)*.72 for a,b,c in FP): continue
        FP.append((p[0],p[1],r))
    FP=A3(FP); v,f=ball(18,12,1); FB=Batch('vf',A3(v)*(1+.12*A3([noise.noise(Vector((A3(p)*1.8).tolist())) for p in v]))[:,None],f,len(FP),vf); FZ=g.random((len(FP),3)); vs=EV.get('vs',0); LG=[light((x,y,4.2),e,2.2,c,(0,0,0)) for x,y,e,c in((-3,-3.5,230,(1,.97,.92)),(3.6,-2.6,120,(.85,.93,1)),(0,3.4,120,(.8,.92,1)))]; GL=glow((1,.10,.02)); ns=40; SQ=g.random((ns,5)); SB=Balls(ns,clay('sig','btn',.15,.9,emit=.35),1.)
    def pose(t):
        hid=float(smk(t,[(a,b) for a,b in EV.get('hid',[[0,1.]])])); so=float(smk(t,[(a,b) for a,b in EV.get('soft',[[0,1.]])])); br=.012*math.sin(t*2.1); cav,mus,fat,sk=rings(hid+br,so); z=lambda P_,h:np.concatenate([P_,np.full((len(P_),1),h)],1)
        def strip(a,b,o,bul): setv(o,np.concatenate([z(a+(b-a)*u,bul*math.sin(math.pi*u)**.7) for u in np.linspace(0,1,6)]))
        strip(cav,mus,TM,.03); strip(mus,fat,TF,.09); strip(fat,sk,TS,.02); setv(SK_,np.concatenate([z(sk*(1+.03*math.sin(math.pi*u)),-u*2.0) for u in np.linspace(0,1,8)])); setv(IN,np.concatenate([z(cav,0),z(cav,-.55)])); setv(FLO,np.concatenate([z(cav,-.5),[[0,0,-.5]]]))
        kx=(cav[0,0]/cav0[0,0]); ky=(cav[:,1].min()+.0)/(cav0[:,1].min()); 
        for i,(e,c) in enumerate(ORG):
            if c is None: continue
            q=A3([c[0]*kx,c[1]*(ky if c[1]<0 else 1)]); w=.012*math.sin(t*1.8+i*1.3); e.location=(q[0]-c[0]*1,q[1]-c[1]+w,.01*math.sin(t*1.5+i)); 
        rk=.42+.58*hid; h=FP*A3([kx,1,1]); h[:,1]=np.where(FP[:,1]<0,FP[:,1]*ky,FP[:,1]); FB.set(np.eye(3)[None]*(FP[:,2]*rk*(1.12+.05*np.sin(t*2.4+FZ[:,0]*6)))[:,None,None]*A3([[1,1,1]])[:,None,:],np.stack([h[:,0],h[:,1],-.06-.16*(1-hid)+.05*FZ[:,1]],1))
        P(vf)['Emission Strength'].default_value=.0; hl=EV.get('hl',99); q=sm(t,hl,hl+.3); emi(vf,(1,.32,.0),.38*q*(.75+.25*math.sin(t*6))); s2=EV.get('sl',99); q2=sm(t,s2,s2+.3)*(1-sm(t,EV.get('sl1',99),EV.get('sl1',99)+.3)); emi(M['fat'],(1,.5,.0),.35*q2*(.75+.25*math.sin(t*6)))
        sg=EV.get('sig',99); age=(t-sg)*.8-SQ[:,0]*1.6; on=(age>0); u=np.where(age>0,age%1.0,0); fi=(SQ[:,1]*len(FP)).astype(int); a_=np.stack([h[fi,0],h[fi,1],.12+0*u],1); b_=A3([-1.9*kx,-.3*ky,.35]); X=a_*(1-u)[:,None]+b_*u[:,None]; X[:,2]+=.7*np.sin(np.pi*u); SB.set(X,np.where(on,.055*np.clip(np.minimum(u,1-u)*8,0,1),0)); view(t); return dict(soft=(.9*sk[na//4*3,0]+0,float(fat[int(na*.75),1]*.93),.1),hid=(.95*kx,-.75*ky,.1),mus=(float(mus[int(na*.60),0]),float(mus[int(na*.60),1]),.1),liver=(-2.0*kx,-.35*ky,.15),bowel=(.2,-.9*ky,.15),edge=(float(sk[int(na*.93),0]),float(sk[int(na*.93),1]),0))
if MD=='glom':
    # one kidney filter: a ball of tiny vessels in its cup
    va=clay('gv',(.80,.06,.04),.2,.8); attrmix(va,'scar',(.72,.66,.58)); n=900; s=np.linspace(0,1,n); q=2*np.pi*s; k_=7; GC=np.stack([np.sin(q*9)*np.cos(q*16+.6*np.sin(q*5)),np.sin(q*9)*np.sin(q*16+.6*np.sin(q*5)),np.cos(q*9)],1)*(1.22+.24*np.sin(q*31))[:,None]*(1+.09*A3([noise.noise(Vector((c*40,1,2))) for c in s]))[:,None]; GT=Tube('gt',n,va,10); AF=vtube([(-4.5,.3,2.9),(-2.8,.2,2.3),(-1.3,.1,1.75),(-.35,-.1,1.05)],.26,va,60,14); EF=vtube([(4.2,.3,3.4),(2.4,.2,2.55),(1.1,.1,1.75),(.35,-.1,1.05)],.19,va,60,14); [seta(o.o,'scar',np.zeros(60*14)) for o in(AF,EF)]
    v,f=ball(64,44,1); v=A3(v); cup=[tuple(x) for x in f if not all(v[i,1]<-.10 for i in x)]; cm=clay('cup',(.93,.62,.50),.3,.6,alpha=.96); CU=mesh('cup',v*2.12,[x for x in cup if not (v[list(x),2].mean()>.93)],cm); CO=mesh('cup2',v*2.30,[x for x in cup if not (v[list(x),2].mean()>.93)],clay('cu2',(.86,.42,.34),.35,.5)); rim=Tube('rim',90,clay('cu2r',(.90,.50,.40),.3,.6),12); a=np.linspace(0,2*np.pi,90); rim.set(np.stack([2.2*np.sin(a),0*a-.22,2.2*np.cos(a)],1),.115); TUB=vtube([(0,.3,-2.1),(.1,.2,-2.9),(-.6,.2,-3.6),(.5,.2,-4.3),(.2,.2,-5.4)],.42,clay('pct',(.95,.70,.42),.3,.6),70,18)
    nw=110; WQ=g.random((nw,6)); WB=Balls(nw,clay('wat',(1,.80,.12),.08,1.,emit=.2),1.); nc=26; RC=Batch('rb',*disc(16,10,.13),nc,clay('rbc',(.60,.005,.01),.22,.7)); np_=46; PB=Batch('pr',*spiky_(6,.16) if False else ball(14,10,.15),np_,clay('prt','purple',.2,.8,emit=.12)); PQ=g.random((np_,6)); keyl((0,0,0),1.25,.92); nsu=EV.get('ns',0); 
    def pose(t):
        sc_=float(smk(t,[(a,b) for a,b in EV.get('scar',[[0,0.]])])); j=1+.02*math.sin(t*6.5); W=GC*j*(1-.10*sc_); W=W+.03*np.sin(t*2+q*40)[:,None]*(1-sc_); GT.set(W,(.155+.02*np.sin(q*50+t*5))*(1-.12*sc_)); no=np.repeat(np.clip((sc_*1.7-(.5+.5*np.sin(q*13+1)))*3,0,1),10); seta(GT.o,'scar',no)
        age=((t*.5+WQ[:,0])%1.0); u=age; a=WQ[:,1]*2*np.pi; r=1.35+.65*np.minimum(u*2.2,1); X=np.stack([np.sin(a)*r,-.45-.4*WQ[:,2],np.cos(a)*r],1); dn=np.clip(u*2.2-1,0,1.2); tx=A3([0,-.3,-2.1]); X=np.where((dn>0)[:,None],X*(1-np.minimum(dn/.6,1))[:,None]+tx*np.minimum(dn/.6,1)[:,None],X); X[:,2]-=np.clip(dn-.6,0,1)*3.6; WB.set(X,(.05+.04*WQ[:,3])*np.clip(u*8,0,1)*np.clip((1-u)*8,0,1)*(1-.35*sc_))
        pa=np.linspace(0,1,nc); u=(pa+t*.22)%1; i=(u*(n-1)).astype(int); RC.set(rots(np.stack([u*40,u*30],1))*0,np.tile(away,(nc,1)))
        lk=EV.get('leak',99); age=(t-lk)*.55-PQ[:,0]*1.1; on=age>0; u=np.where(on,age%1.0,0); a=PQ[:,1]*2*np.pi; r=1.2+.9*np.minimum(u*2,1); X=np.stack([np.sin(a)*r,-.75-.4*PQ[:,2],np.cos(a)*r],1); dn=np.clip(u*2-1,0,1); X=X*(1-dn)[:,None]+A3([0,-.5,-2.2])*dn[:,None]; X[:,2]-=dn**2*2.0; PB.set(rots(PQ[:,3:5]*6+t*2)*np.where(on,np.clip(u*8,0,1),1e-5)[:,None,None],np.where(on[:,None],X,away)); view(t); return dict(g=(0,-1.3,0),out=(0,-.6,-3.2),inp=(-2.8,0,2.4))
if MD=='retina':
    # the back of the left eye as a doctor sees it: pale disc, dark centre spot, arteries and veins branching from the disc
    R0=3.2; v=[];nr,na=60,140; X=[]; 
    for r in np.linspace(0,1,nr): X+=[(r*R0*math.cos(a),0,r*R0*math.sin(a)) for a in np.linspace(0,2*np.pi,na+1)[:-1]]
    X=A3(X); dome=lambda P_:-.95*(P_[:,0]**2+P_[:,2]**2)/R0**2; X[:,1]=dome(X); rm_=clay('ret',(.86,.20,.055),.30,.6,.25,6,.02,col2=(.92,.29,.09),cs=2.2); D0=A3([-1.05,0,.05]); FV=A3([.75,0,-.08])
    for n_,c_ in(('disc',(1,.78,.42)),('mac',(.40,.05,.015)),('hem',(.40,.004,.01)),('ex',(1,.86,.30))): attrmix(rm_,n_,c_)
    RT=mesh('ret',X,[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(nr-1) for i in range(na)],rm_); d=np.linalg.norm(X[:,[0,2]]-D0[[0,2]],axis=1); seta(RT,'disc',ss(d,.42,.34)); d2=np.linalg.norm(X[:,[0,2]]-FV[[0,2]],axis=1); seta(RT,'mac',.75*np.exp(-(d2/.42)**2)); sclera=lathe([(R0,-.02),(R0+.05,.12),(R0+.32,.14),(R0+.42,-.05),(R0+.42,-.9)],clay('scl',(.92,.90,.86),.2,.8),90,cap=False); sclera.rotation_euler=(math.pi/2,0,0); sclera.location=(0,-.95,0)
    vm=[clay('ra',(.86,.02,.015),.2,.8),clay('rv',(.34,.004,.03),.2,.8)]; VS=[]
    def br(p,a,L,r,m,k,bend):
        P_=[p]; q=A3(p,float); 
        for i in range(7): a+=bend/7+g.uniform(-.13,.13); q=q+A3([math.cos(a),math.sin(a)])*L/7; P_.append(q.copy())
        P_=A3(P_); keep=np.linalg.norm(P_,axis=1)<R0*.985; P_=P_[:max(3,int(keep.sum()))]; C=spline(A3([(x,0,z) for x,z in P_]),60); o=Tube('rv',60,vm[m],9); VS.append((o,C,np.linspace(r,r*.55,60),m))
        if k>0:
            for i,sg in((2,1),(3,-1),(4,1),(5,-1)): 
                if i<len(P_)-1: d_=P_[i+1]-P_[i]; br(P_[i],math.atan2(d_[1],d_[0])+sg*g.uniform(.5,.85),L*.55,r*.55,m,k-1,-sg*.3)
    for m,off in((0,.0),(1,.13)):
        for a,L,b in((1.15+off,3.6,-1.35),(-1.15-off,3.6,1.35),(2.2+off,2.6,.7),(-2.2-off,2.6,-.7)): br(A3([D0[0]+.08*math.cos(a),D0[2]+.08*math.sin(a)]),a,L,(.060 if m==0 else .078),m,2 if abs(a)<1.6 else 1,b)
    print('vessels',len(VS)); nh=EV.get('nh',46); HQ=g.random((nh,5)); al=[(o,C,r) for o,C,r,m in VS if r[0]<.05]; HP=[]
    while len(HP)<nh: o,C,r=al[int(g.integers(len(al)))]; p=C[int(g.uniform(.3,.98)*59)]; (HP.append(p) if np.hypot(p[0]-D0[0],p[2])>.6 else None)
    HP=A3(HP); HB=Balls(nh,clay('ma',(.62,.003,.01),.12,.9),1.,(12,8)); LB_=Balls(nh,clay('leak',(1,.80,.22),.1,1.,emit=.15),1.,(12,8)); keyl((0,-.5,0),1.35,.9); LX=X[:,[0,2]]; dH=np.linalg.norm(LX[:,None]-HP[None][:,:,[0,2]],axis=2)
    def pose(t):
        k=float(smk(t,[(a,b) for a,b in EV.get('bad',[[0,0.]])])); pu=1+.05*math.sin(t*6.5)
        for i,(o,C,r,m) in enumerate(VS): X_=C.copy(); X_[:,1]=dome(C)-.035; bead=1+k*(.55*np.maximum(0,np.sin(np.linspace(0,9,60)+i))**2 if m==1 or r[0]<.05 else 0); o.set(X_,r*(pu if m==0 else 1)*bead)
        a=np.clip(k*1.5-HQ[:,0]*.5,0,1); Y=HP.copy(); Y[:,1]=dome(HP)-.07; HB.set(Y,(.045+.05*HQ[:,1])*a*(1+.12*np.sin(t*5+HQ[:,2]*6))); w=(1.25*a*(.10+.16*HQ[:,3]))[None]; h_=np.where(HQ[:,4]<.55,1,0)[None]; q=np.exp(-(dH/np.maximum(w,1e-3))**2.5); seta(RT,'hem',np.clip((q*h_).max(1),0,1)*.92*(k>0)); seta(RT,'ex',np.clip((q*(1-h_)).max(1),0,1)*.92*(k>0)); u=((t*.6+HQ[:,2])%1.0); LY=Y.copy(); LY[:,1]-=.55*u; LY[:,2]-=.35*u*u; LB_.set(LY,.06*a*np.sin(np.pi*u)*(k>.05)); view(t); return dict(disc=(D0[0],-.1,.45),mac=(.75,-.1,-.08),c=(0,0,0))
if MD in('pancreas','kidney'):
    if MD=='pancreas':
        IDS=[('FMA7198','pan')] if os.path.exists(N2+'FMA7198.npz') else []; bpy.ops.import_scene.gltf(filepath=HRA+'v1.3/models/VH_M_Pancreas.glb'); bpy.context.view_layer.update(); ob_=[o for o in sc.objects if o.type=='MESH' and o.name not in('x',)]; pm=clay('pan',(.93,.62,.30),.26,.7,.5,7,.05,col2=(.97,.72,.42),cs=3); V=[];F=[];k=0
        for o in ob_: W=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',W); mw=A3(o.matrix_world); W=W.reshape(-1,3)@mw[:3,:3].T+mw[:3,3]; V.append(W); F+=[tuple(i+k for i in p.vertices) for p in o.data.polygons]; k+=len(W); print(o.name,len(W),W.min(0),W.max(0))
        [bpy.data.objects.remove(o) for o in ob_]; V=np.concatenate(V).astype(float); c=(V.max(0)+V.min(0))/2; V=(V-c)*(5.6/(V.max(0)-V.min(0)).max()); PO=mesh('pan',V,F,pm); BA=V; nm=vnorm(V,A3([f_[:3] for f_ in F])); na_=EV.get('n',60); Q=g.random((na_,6)); fr=np.where(V[:,1]<np.percentile(V[:,1],40))[0]; sr=fr[(Q[:,0]*len(fr)).astype(int)]
        KM=clay('ky','purple',.18,.85,emit=.12); q=np.linspace(0,2*np.pi,20); 
        def keyB(n):      # many small keys in one object
            V_=[];F_=[]
            def tb(P_,r):
                P_=A3(P_); d=np.gradient(P_,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; b=len(V_); 
                for p,dd in zip(P_,d): u=np.cross(dd,(0,1,0)); u/=np.linalg.norm(u)+1e-9; w_=np.cross(dd,u); V_.extend([p+r*(math.cos(x)*u+math.sin(x)*w_) for x in np.linspace(0,2*np.pi,9)[:-1]])
                F_.extend([(b+i*8+j,b+i*8+(j+1)%8,b+(i+1)*8+(j+1)%8,b+(i+1)*8+j) for i in range(len(P_)-1) for j in range(8)])
            tb(np.stack([-.62+.36*np.cos(q),0*q,.36*np.sin(q)],1),.12); tb([(-.3,0,0),(.3,0,0),(1.1,0,0)],.12); tb([(.92,0,0),(.92,0,-.2),(.92,0,-.38)],.09); tb([(.62,0,0),(.62,0,-.15),(.62,0,-.3)],.09); return Batch('ks',V_,F_,n,KM)
        KB_=keyB(na_); keyl((0,0,0),1.3,.92)
        def pose(t):
            rate=[(a,b) for a,b in EV.get('rate',[[0,1.]])]; ph=np.trapezoid([itp(x,*rate) for x in np.linspace(0,t,30)],np.linspace(0,t,30)) if t>0 else 0; tr=float(smk(t,[(a,b) for a,b in EV.get('tired',[[0,0.]])])); p=1+.030*math.sin(t*5)*(1-tr); setv(PO,BA*p*A3([1,1,1-.10*tr])); base_=tuple(A3(C['fat'])*0+A3([.93,.62,.30])*(1-tr)+A3([.45,.33,.30])*tr); [setattr(r_.color_ramp.elements[i],'color',(*[c_*(1 if i==0 else 1.08) for c_ in base_],1)) for r_ in pm.node_tree.nodes if r_.type=='VALTORGB' for i in(0,1)]
            u=(ph*.35+Q[:,1])%1.0; den=itp(t,*[(a,b) for a,b in EV.get('num',[[0,1.]])]); on=Q[:,2]<den; s0=BA[sr]; d=nm[sr]*A3([1,1,1])+A3([0,-1.2,.35]); d/=np.linalg.norm(d,axis=1)[:,None]; X=s0+d*(u*3.4)[:,None]+np.stack([(Q[:,3]-.5)*3*u,0*u,(Q[:,4]-.3)*3*u],1); KB_.set(rots(np.stack([Q[:,3]*6+t*1.5,Q[:,4]*6+t],1))*np.where(on,.20*np.clip(np.minimum(u*6,(1-u)*5),0,1),1e-5)[:,None,None],X); view(t); return dict(p=(0,-1,.6))
    else:
        km=clay('kid',(.55,.07,.05),.22,.8,.2,6,.03); KD=[]; 
        for i in('FMA7204','FMA7205'): V,F=part(i); V=smooth(V,F,2); KD.append((V,F))
        c=np.concatenate([a for a,_ in KD]); c=(c.max(0)+c.min(0))/2; OBK=[mesh('kd',(V-c)/3.2,F.tolist(),km) for V,F in KD]; ur=[]
        for V,_ in KD: W=(V-c)/3.2; s=np.sign(W[:,0].mean()); m=W.mean(0); hx=s*np.abs(W[:,0]).min(); ur.append(vtube([(hx+s*.25,m[1],m[2]-.05),(hx-s*.10,m[1],m[2]-.35),(hx-s*.12,m[1],m[2]-1.6),(s*.75,m[1],m[2]-3.4),(s*.55,m[1],m[2]-6)],.13,clay('ure',(.95,.70,.40),.3,.6) if 'ure' not in bpy.data.materials else bpy.data.materials['ure'],80,14)); 
        AO=vtube([(.22,.35,4.5),(.22,.35,0),(.22,.35,-4.5)],.34,clay('ao','red',.2,.8)); IV=vtube([(-.62,.35,4.5),(-.62,.35,0),(-.62,.35,-4.5)],.42,clay('iv','blue',.2,.8)); RA=[]
        for (V,_),s in zip(KD,(0,1)): W=(V-c)/3.2; sg=np.sign(W[:,0].mean()); m=W.mean(0); hx=sg*np.abs(W[:,0]).min(); RA.append(vtube([(.22 if sg>0 else .22,.2,m[2]+.55),(hx*.5,.0,m[2]+.45),(hx+sg*.35,m[1]-.02,m[2]+.12)],.15,bpy.data.materials['ao'],50,12)); RA.append(vtube([(-.62,.10,m[2]+.25),(hx*.5,-.15,m[2]+.18),(hx+sg*.35,m[1]-.12,m[2]-.05)],.18,bpy.data.materials['iv'],50,12))
        keyl((0,0,0),1.35,.92); GL=glow((1,.06,.02))
        def pose(t): p=1+.012*math.sin(t*6.5); [setattr(o,'scale',(p,)*3) for o in OBK]; view(t); return dict(k0=tuple(((KD[0][0]-c)/3.2).mean(0)),k1=tuple(((KD[1][0]-c)/3.2).mean(0)))
run(pose)
