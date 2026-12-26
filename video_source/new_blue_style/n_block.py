# cut-open block of skin. EV m: press (thumb leaves a dent, water moves) | harmless (two marks: one fades, one stays) | paper (paper slices finger skin) | pinch (two fingers lift the soft fat) | heal (wound that stays open) | layers (skin, fat, muscle and what hides behind)
MD=EV['m']; CM=EV['cam']
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
WM=lambda n='wat',e=.25: clay(n,'water',.08,1.,emit=e)
def vess(Bk,z,r=.13,ph=0,amp=.10,mm=None,x1=3.6):
    pts=[(x,-.10,z+amp*math.sin(x*1.1+ph)) for x in np.linspace(-x1,x1,12)]; o=Tube('v',110,mm,14); return [spline(pts,110),r,o]
if MD in('press','fade'):
    N_=2 if MD=='fade' else 1; B_=Block(3.4,3.4); VE=[vess(B_,-1.78,.145,0,.08,clay('ra','red',.25,.7)),vess(B_,-2.12,.165,.6,.08,clay('bv','blue',.25,.7))]; TH=thumb(); TH.scale=(1.05,)*3; SX=[0.] if N_==1 else [-1.35,1.35]
    n=EV.get('nw',210); g=np.random.default_rng(5); HX=np.stack([g.uniform(-3.2,3.2,n),g.uniform(-.16,-.05,n),g.uniform(-1.42,-.26,n)],1); HR=g.uniform(.035,.085,n)*EV.get('wr',1.); WB=Balls(n,WM(),1.,(14,10)); keyl((0,0,-.6),1.,.92); GL=[glow((1,.04,.02)) for _ in SX]
    for x_ in SX: pass
    def dent(X,D): return sum(d*np.exp(-((X-x0)/s)**2) for (x0,d,s) in D)
    def pose(t):
        if MD=='press': a,b=EV['press'],EV['lift']; p=sm(t,a,a+.55)*(1-sm(t,b,b+.35)); k=sm(t,a+.05,a+.55); d=.62*k*(1-.12*sm(t,b,b+.5)); D=[(0.,d,.62)]; tz=-d+.58+2.6*(1-sm(t,a-.45,a+.1))+3.2*sm(t,b+.05,b+.6)
        else: f=sm(t,EV['fade'],EV['fade']+.9); D=[(SX[0],.42*(1-f),.40),(SX[1],.60,.50)]; tz=9.
        dy=lambda Y:np.exp(-((Y-.42)/1.15)**2)
        def f_(V): dp=ss(V[:,2],-1.9,0.); return V-np.stack([0*dp,0*dp,dent(V[:,0],D)*dy(V[:,1])*dp],1)+np.stack([0*dp,0*dp,.06*dent(V[:,0],[(x0-1.05*s*1.6,q,s*.8) for x0,q,s in D]+[(x0+1.05*s*1.6,q,s*.8) for x0,q,s in D])*dp],1)
        B_.warp(f_); [o.set(c-np.stack([0*c[:,0],0*c[:,0],.35*dent(c[:,0],D)],1),r) for c,r,o in VE]
        TH.location=(-.62,.42,tz); TH.rotation_euler=(0,-.52,.10); X=HX.copy(); X[:,0]+=.05*np.sin(t*1.7+HX[:,2]*9); X[:,2]+=.03*np.sin(t*2.1+HX[:,0]*7)
        for x0,q,s in D: u=X[:,0]-x0; X[:,0]+=np.sign(u)*1.15*q*np.exp(-(u/(s*1.25))**2)
        X[:,2]-=dent(X[:,0],D)*ss(X[:,2],-1.9,0)*.95; w0,w1=EV.get('wat',[-1,-.5]); gr=np.clip((sm(t,w0,w1)*1.4-np.linspace(0,.4,n)),0,1); WB.set(X,HR*gr*(1+.10*np.sin(t*4+HX[:,0]*5))); 
        for i,gl in enumerate(GL): q=D[i]; gl((q[0],-.05,-q[1]*.55),1.15,EV.get('gk',0)*(1 if (MD=='press' or i==1) else 0)*(.55+.2*math.sin(t*7))*sm(t,EV.get('gt',0),EV.get('gt',0)+.3),1.6)
        view(t); return dict(dent=(D[-1][0],0,-D[-1][1]),water=(1.9,0,-.8),d0=(D[0][0],0,.1),d1=(D[-1][0],0,.1))
if MD in('paper','heal'):
    B_=Block(3.4,3.4,cut=True,dm=1.1,ft=1.35); rm=clay('ra','red',.25,.7); RB=Batch('rb',*disc(18,10,.085),EV.get('nb',150),clay('rbc',(.72,.012,.012),.25,.6)); V1=[vess(B_,-.95,.15,0,.06,rm),vess(B_,-1.62,.20,.8,.07,clay('bv','blue',.25,.7))]; keyl((0,0,-.6),1.,.92); g=np.random.default_rng(8); nb=RB.n; Q=g.random((nb,6)); GL=glow((1,.04,.02))
    if MD=='paper': PM=clay('pap',(.92,.92,.90),.6,0); PA=rbox((2.6,3.6,.018),PM,.006,seg=1); LNm=clay('lin',(.12,.35,.80),.7,0); LS=[rbox((.012,3.4,.004),LNm,.001,seg=1) for _ in range(9)]; HL=empty((PA,*LS)); [setattr(o,'location',(-1.1+i*.27,0,.011)) for i,o in enumerate(LS)]
    def pose(t):
        if MD=='paper': c0=EV['cut']; op=sm(t,c0,c0+.35)*(.17+.03*math.sin(t*3)); dep=1.12*sm(t,c0,c0+.18)
        else: op=.30+.015*math.sin(t*2.2)-EV.get('close',0)*sm(t,.3,T)*.18; dep=1.05
        def f_(V): s_=np.sign(V[:,0]+1e-9*(1 if True else 0)); q=ss(V[:,2],-dep,.05)*np.exp(-np.abs(V[:,0])/1.1); lift=.22*op/.17*np.exp(-((np.abs(V[:,0])-.25)/.42)**2)*ss(V[:,2],-1.2,0); return V+np.stack([s_*op*q,0*q,lift*.45],1)
        for i,(o,V) in enumerate(B_.p): W=V.copy(); W[:,0]=np.where(np.abs(W[:,0])<1e-6,(1e-6 if i>=len(B_.p)//2 else -1e-6),W[:,0]); setv(o,f_(W))
        for i,(c,r,o) in enumerate(V1): br=np.exp(-((c[:,0])/.10)**2)*(1 if i==0 else 0)*min(1,op/.1); o.set(c,r*(1-.55*br))
        if MD=='paper':
            x=t-c0; k=sm(t,c0-.55,c0+.12); u=sm(t,c0+.1,c0+.75); HL.location=(0+.0*k,-3.2+4.2*sm(t,c0-.5,c0+.25)-.0,1.72-1.25*k*1+3.4*u); HL.rotation_euler=(.15,math.radians(90),0)
        t0=(EV['cut']+.12 if MD=='paper' else -4); tt=t-t0; age=(tt*(.55 if MD=='paper' else .30)-Q[:,0]*1.0); a=np.where(age>0,age%1.0 if MD=='heal' else np.minimum(age,1.6),-1); y=-.12-.10*Q[:,1]; up=np.clip(a/.45,0,1); x=(Q[:,2]-.5)*.26*op/.17*(.5+up)+np.where(a>.45,np.sign(Q[:,3]-.5)*(a-.45)*1.5*(.4+Q[:,4]),0); z=-.95+up*1.12-np.where(a>.45,np.clip(a-.45,0,2)**2*.9,0)+.05*Q[:,5]; x=np.where(a>.45,x,x); on=a>0; L=np.stack([x,y-np.where(a>.45,.12,0),z],1); RB.set(rots(Q[:,:2]*6+t*3)*np.where(on,EV.get('bs',1.),0)[:,None,None],np.where(on[:,None],L,away))
        GL((0,-.3,-.35),1.15,EV.get('gk',.5)*(.6+.25*math.sin(t*7))*(sm(t,EV.get('cut',0),EV.get('cut',0)+.3))); view(t); return dict(cut=(0,0,.15))
if MD=='pinch':
    B_=Block(3.6,3.2,ep=.12,dm=.42,ft=1.75); keyl((0,0,-.4),1.05,.92); MU=clay('mus','mus',.35,.4,.5,4,.06,stretch=(.5,1,5),col2=(.72,.14,.11),cs=2); x=np.linspace(-3.6,3.6,90); yb=np.linspace(-.02,3.2,8); top=lambda x:B_.zl(x,3)-.02
    X,Zu=np.meshgrid(x,np.linspace(0,1,14),indexing='ij'); mf=mesh('mf',np.stack([X,0*X-.05*np.sin(np.pi*Zu),top(X)-Zu*.62],-1).reshape(-1,3),gridf(90,14),MU); F1=thumb(L=3.2); F2=thumb(m=bpy.data.materials.get('thm') ,L=3.4)
    def pose(t):
        p=sm(t,EV['pin'],EV['pin']+.5); w=.05*math.sin(t*5)*p; h=1.05*p+w
        def f_(V): d=ss(V[:,2],-2.3,0.); dy=np.exp(-((V[:,1]-.5)/1.5)**2); g_=np.exp(-(np.abs(V[:,0])/.80)**3.2); n_=np.exp(-((np.abs(V[:,0])-1.25)/.45)**2); return V+np.stack([-V[:,0]*.36*p*np.exp(-(V[:,0]/1.5)**2)*d,0*d,(h*g_-.30*p*n_)*d*dy],1)
        B_.warp(f_); s=1-sm(t,EV['pin']-.4,EV['pin']+.35)
        F1.location=(-.66-1.8*s,-.02,.42+1.5*s); F1.rotation_euler=(0,math.radians(180-38),0); F1.rotation_euler=(math.radians(0),math.radians(-142),0); F1.scale=(.95,)*3; F2.location=(.66+1.8*s,-.02,.42+1.5*s); F2.rotation_euler=(0,math.radians(-40),0); F2.scale=(.95,)*3
        view(t); return dict(fat=(1.6,0,-1.3),top=(0,0,1.1))
run(pose)
