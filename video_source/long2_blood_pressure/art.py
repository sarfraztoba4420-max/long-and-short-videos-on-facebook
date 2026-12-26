# artery opened lengthwise, lying left to right; blood flows to the right
exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/base3.py').read())
random.seed(4); HR=1.15; L=30.0; NT,NX=44,220; TH=np.linspace(0,np.pi,NT+1); X=np.linspace(-L/2,L/2,NX+1); ct,st_=np.cos(TH),np.sin(TH)
wob=np.array([[noise.noise(Vector((math.cos(t)*2,math.sin(t)*2,x*.8))) for t in TH] for x in X])
outer=mat('outer',(.42,.025,.03),.38,.5,.55,5); media=mat('media',(.62,.12,.11),.42,.3,.5,11); endo=mat('endo',(.55,.09,.09),.3,.6,.25,8); intima=mat('int',(.85,.36,.33),.28,.6,.25,9)
grid=[(j*(NT+1)+i,(j+1)*(NT+1)+i,(j+1)*(NT+1)+i+1,j*(NT+1)+i+1) for j in range(NX) for i in range(NT)]; K=5; cg=[(j*K+k,j*K+k+1,(j+1)*K+k+1,(j+1)*K+k) for j in range(NX) for k in range(K-1)]; parts={}
def xyz(x,r,th): return np.stack([x,r*np.sin(th),r*np.cos(th)],-1)      # the half behind the cut plane y=0, walls at top and bottom
def shell(R): return np.stack([np.repeat(X[:,None],NT+1,1),R*st_,R*ct],-1).reshape(-1,3)
def cut(R0,R1,side,b):
    i=0 if side==0 else NT; a,c=R0[:,i],R1[:,i]; k=np.arange(K)/(K-1); r=a[:,None]+(c-a)[:,None]*k; y=-b*np.sin(np.pi*k)[None]*np.minimum(1,np.abs(c-a)*3)[:,None]; return np.stack([np.repeat(X[:,None],K,1),y,(1 if side==0 else -1)*r],-1).reshape(-1,3)
def setp(n,V,F,m):
    if n not in parts: parts[n]=mesh(n,V,F,m)
    else: setv(parts[n],V)
def wall(ri,tm,ta):    # lumen radius, muscle thickness, outer coat thickness (each per x)
    ri=ri[:,None]+wob*.03; rm=ri+.10+tm[:,None]+wob*.03; ro=rm+ta[:,None]+wob*.06; setp('o',shell(ro),grid,outer); setp('e',shell(ri),[f[::-1] for f in grid],endo)
    for sd in(0,1): setp(f'c1{sd}',cut(rm,ro,sd,.10),cg,outer); setp(f'c2{sd}',cut(ri+.10,rm,sd,.14),cg,media); setp(f'c3{sd}',cut(ri,ri+.10,sd,.06),cg,intima)
    return ro
S0=1.85
def beatp(t): return t*HR
def g_(x,w_): return np.exp(-np.abs(x/w_)**4)
def geom(t):
    p=wave(beatp(t)-(X+L/2)*.012); one=np.ones_like(X); tm,ta=.50*one,.24*one
    if SHOT=='pulse': ri=S0*(1+.13*p)
    elif SHOT=='shut': k=sm(t,-.8,.5); ri=S0*(1+.05*p*(X<-3))*(1-(.985*k)*g_(X,4.4))
    elif SHOT=='burst':
        a=EV['at']; op=sm(t,a-.1,a+.5)*.30+.42*sm(t,a+.8,T); pc=wave(beatp(t)-.18)**.8; c=.985-np.clip(op*(.25+1.1*pc),0,.80)*(t>a-.25); ri=S0*(1+.06*p)*(1-c*g_(X,4.4))
    elif SHOT=='thick': k=sm(t,EV['grow'],EV['end']); ri=S0*(1+.10*p*(1-.75*k))*(1-.42*k); tm=(.50+.86*k)*one; ta=(.24+.10*k)*one
    elif SHOT=='fluid': k=sm(t,EV['more'],EV['press']+.6); ri=S0*(1+(.07+.06*k)*p+.13*k)
    elif SHOT=='relax': k=1-sm(t,EV['at'],EV['at']+1.5); ri=S0*(1+.07*p)*(1-.40*k); tm=(.50+.45*k)*one
    else: ri=S0*one
    return ri,tm,ta
# ---- cells follow the flow; the narrow part is empty when shut
N=dict(fluid=150,shut=110,burst=110).get(SHOT,120); rad=np.array([random.uniform(.05,1)**.6 for _ in range(N)]); th=np.array([random.uniform(.12,math.pi-.12) if random.random()<.8 else random.uniform(-1.1,-.3) for _ in range(N)]); rx=np.array([[random.uniform(0,6.3),random.uniform(0,6.3)] for _ in range(N)]); kk=np.array([random.uniform(.8,1.1) for _ in range(N)]); x0=np.array([random.uniform(-L/2,L/2) for _ in range(N)])
if SHOT in('shut','burst'): x0=np.where(np.abs(x0)<5.6,np.sign(x0-.6)*5.6-np.array([random.uniform(0,8) for _ in range(N)])*np.where(x0<.6,1,-1),x0)
appear=np.array([random.random() for _ in range(N)])
BR=Batch('cells',*disc(),N,rbc); DT=1/48; hist=[x0.copy()]; T0=0.0
def step(x,t):
    ri=geom(t)[0]; r=np.interp(x,X,ri); p=wave(beatp(t)-.05); v=(1.1+4.2*p)
    if SHOT=='shut': v=np.where(x<0,np.where(x>-5.2-1.8*rad,0,.35*(p-.25)),.25+.1*p); v=v*np.where(x<0,sm(T-t,-3,0) if False else 1,1)
    elif SHOT=='burst': o=ri[NX//2]/S0; q=max(0,(o-.05))*17; v=np.where(np.abs(x)<5.4,q*(S0/np.maximum(r,.25))**1.1,q*1.2+.12*(p-.3))
    elif SHOT=='thick': k=sm(t,EV['grow'],EV['end']); v=v*(1+.15*k)
    else: v=v*(S0/r)**.5
    x=x+v*DT*(1.25-.5*rad); return np.where(x>L/2,x-L,x)
if FR!='meta':
    x=x0.copy()
    for i in range(int((T+.3)/DT)+2): x=step(x,i*DT); hist.append(x.copy())
if SHOT=='fluid':       # salt ions and the water that follows them
    wm=mat('water',(.18,.55,1),.12,.8,emit=.35); na=mat('na',(.95,.93,.85),.3,.5,emit=.5); NW=260; wx=np.array([random.uniform(-L/2,L/2) for _ in range(NW)]); wr=np.array([random.uniform(.05,1)**.5 for _ in range(NW)]); wt=np.array([random.uniform(.05,math.pi-.05) for _ in range(NW)]); wa=np.array([random.random() for _ in range(NW)]); V,F=ball(10,7,.12); V2,F2=ball(8,6,.07); n0=len(V)
    wV=list(V)+[(a+.11,b,c+.09) for a,b,c in V2]+[(a-.11,b,c+.09) for a,b,c in V2]; wF=F+[tuple(i+n0 for i in f) for f in F2]+[tuple(i+n0+len(V2) for i in f) for f in F2]; BW=Batch('w',wV,wF,NW,wm)
    c=.085; cV=[(a*c,b*c,d*c) for a in(-1,1) for b in(-1,1) for d in(-1,1)]; cF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; NS=70; BS=Batch('s',cV,cF,NS,na); sx=np.array([random.uniform(-L/2,L/2) for _ in range(NS)]); sr=np.array([random.uniform(.05,1)**.5 for _ in range(NS)]); stt=np.array([random.uniform(.05,math.pi-.05) for _ in range(NS)])
if SHOT in('shut','burst'):      # the cuff pressing on the outside, cut the same way
    cufm=mat('cuff',(.03,.08,.22),.7,.1,.4,30); airm=mat('air',(.10,.24,.50),.45,.3); CU=[]
    for sd in(1,-1):
        for r0,r1,m_ in((0,.28,cufm),(.28,1.5,airm),(1.5,1.85,cufm)): CU.append((sd,r0,r1,mesh('cu',[(0,0,0)]*(61*2*9),[(j*18+k*2,(j+1)*18+k*2,(j+1)*18+k*2+1,j*18+k*2+1) for j in range(60) for k in range(9)]+[(j*18+k*2+e,(j+1)*18+k*2+e,(j+1)*18+(k+1)*2+e,j*18+(k+1)*2+e) for j in range(60) for k in range(8) for e in(0,1)],m_)))
    def cuffs(ro,t):
        xs=np.linspace(-5.6,5.6,61); r=np.interp(xs,X,ro[:,0]); 
        for sd,r0,r1,o in CU:
            edge=np.clip((5.6-np.abs(xs))/.8,0,1)**.5; y=np.linspace(-.06,3.0,9); V=np.zeros((61,9,2,3)); V[...,0]=xs[:,None,None]; V[...,1]=y[None,:,None]
            top=5.0; f=lambda q:(r+.05+(q/1.85)*(top-r-.05)*(.55+.45*edge)); V[...,0,2]=sd*f(r0)[:,None]; V[...,1,2]=sd*f(r1)[:,None]; setv(o,V)
light((-7,-9,7),1000,4,(1,.95,.9)); light((8,-7,-2),420,5,(.75,.85,1)); light((3,5,7),600,3,(.4,.6,1)); light((-10,-3,0),300,4,(1,.8,.7)); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.4
CAMS=dict(pulse=lambda u,t:((-3.2+5.0*u,-13.6-1.2*math.sin(u*3.1),2.4-1.6*u),(-.6+1.6*u,0,0)),shut=lambda u,t:((-1.4+2.2*u,-13.6+1.4*u,1.6),(-.3,0,0)),burst=lambda u,t:((.8+.8*u,-12.2+.5*u,1.6-.4*u),(.2+.6*u,0,0)),thick=lambda u,t:((-2.4+3.8*u,-12.6+1.2*u,1.8-1.0*u),(-.4+.6*u,0,0)),fluid=lambda u,t:((2.4-4.4*u,-12.4-.4*u,1.4),(.3-.6*u,0,0)),relax=lambda u,t:((-1.5+2.5*u,-12.4,1.5-.8*u),(0,0,0)))
def pose(t):
    u=min(1,t/T); ri,tm,ta=geom(t); ro=wall(ri,tm,ta)
    if SHOT in('shut','burst'): cuffs(ro,t)
    if FR!='meta':
        i=t/DT; a=hist[int(i)]; b=hist[min(len(hist)-1,int(i)+1)]; x=np.where(np.abs(b-a)<5,a+(b-a)*(i-int(i)),b); r=rad*np.maximum(0,np.interp(x,X,ri)-.33); 
        k=kk*(np.clip((sm(t,EV['more'],EV['press']+.6)*1.02-(appear-.75)*4*1)/.15,0,1)*(appear>.75)+(appear<=.75) if SHOT=='fluid' else 1); k=np.maximum(k*np.clip((np.interp(x,X,ri)-.30)/.15,0,1),1e-4)
        RR=np.array([E(rx[j,0]+x[j]*.35+t*.4,rx[j,1]+t*.5,0)*k[j] for j in range(N)]); BR.set(RR,xyz(x,r,th))
        if SHOT=='fluid':
            q=sm(t,EV['more'],EV['press']+.6); sk=np.clip((sm(t,.0,.9)*1.1-np.arange(NS)/NS)/.1,0,1); fl=sum((1.1+4.2*wave(beatp(z/48)-.05))/48 for z in range(int(t*48)))
            xw=(wx+fl*1.05+L/2)%L-L/2; rr=wr*(np.interp(xw,X,ri)-.16); kw=np.maximum(np.clip((q*1.25-wa)/.15,0,1)*1.15,1e-4); BW.set(np.array([E(wa[j]*9+t*1.3,wa[j]*7+t,0)*kw[j] for j in range(NW)]),xyz(xw,rr,wt)); xs=(sx+fl*1.05+L/2)%L-L/2; BS.set(np.array([E(j+t,j*2+t*.8,0)*max(sk[j],1e-4)*1.25 for j in range(NS)]),xyz(xs,sr*(np.interp(xs,X,ri)-.16),stt))
    aim(*CAMS[SHOT](u,t),lens=44); i0=NX//2; f=lambda x,r:(x,0,float(np.interp(x,X,r)))
    return dict(wall=f(3.2,ro[:,0]-.35),lumen=(-2.2,.3,0),top=f(0,ro[:,0]),bot=(0,0,-float(ro[i0,0])),lt=f(-3,ri),lb=(-3,0,-f(-3,ri)[2]),lt2=f(3,ri),lb2=(3,0,-f(3,ri)[2]),cuff=(-3.4,0,4.1),media=f(-4.2,(ri+.1+tm*.5)),mid=(0,.2,0),mo=f(-4.2,(ri+.1+tm)),mi=f(-4.2,ri))
run(pose)
