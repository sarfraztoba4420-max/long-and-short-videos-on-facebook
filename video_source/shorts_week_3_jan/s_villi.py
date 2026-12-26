# lining of the small intestine: finger-like villi, each with a net of tiny blood vessels and one lymph vessel. Glucose (gold) and fructose (pink) cross into the blood
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(9)
epi=mat('epi',(.92,.46,.40),.34,.55,.55,7,bd=.05,col2=(.86,.36,.32),cs=3,alpha=1); epc=mat('epc',(.93,.50,.44),.30,.6,.4,9,bd=.04,alpha=.30); art=mat('ar',(.80,.03,.04),.3,.6,emit=.35,ec=(1,.05,.04)); vei=mat('ve',(.10,.16,.70),.3,.6,emit=.35,ec=(.1,.25,1)); cap=mat('cap',(.62,.05,.24),.3,.6,emit=.30,ec=(.9,.08,.25)); lac=mat('lac',(.70,.80,.42),.4,.5,emit=.08,ec=(.8,1,.4),alpha=.55); base_=mat('bs',(.80,.33,.30),.4,.5,.7,4,bd=.15); gob=mat('gob',(.98,.86,.70),.3,.7)
gold=mat('gl',(1,.70,.10),.28,.7,emit=.75,ec=(1,.52,.04)); pink=mat('fr',(1,.12,.58),.28,.7,emit=.8,ec=(1,.05,.45)); rcell=mat('rc',(.62,.01,.02),.25,.7)
def villus(x,y,h,r,m,seed,lean=0,q=40,k=46,cut=False):      # a finger with a rounded tip; the cut one is opened at the front
    s=np.concatenate([np.linspace(0,1,k-12),np.linspace(1,1.0,12)]); V=[];F=[]; a=(np.linspace(math.radians(18),math.radians(162),q) if cut else np.linspace(0,2*math.pi,q+1)[:-1])+(0 if not cut else 0); rows=[]
    for i in range(k):
        if i<k-12: z=h*i/(k-13); rr=r*(1+.20*math.exp(-z/(.18*h))-.05*math.sin(z*1.7+seed))
        else: b=math.pi/2*(i-(k-13))/12; z=h+r*math.sin(b)*.95; rr=r*math.cos(b)*(1-.05*math.sin(h*1.7+seed))+1e-3
        cx=x+lean*(z/h)**2+.10*math.sin(z*.9+seed); cy=y+.08*math.cos(z*.8+seed); rows.append((cx,cy,z,rr)); V+=[(cx+rr*math.cos(t),cy+rr*math.sin(t),z) for t in a]
    n=len(a); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n-(1 if cut else 0))]; return mesh('v',V,F,m),rows
HM,RM=6.6,1.18; VIL=[villus(x,y,h,r,epi,i,ln) for i,(x,y,h,r,ln) in enumerate([(-2.95,1.5,6.0,1.05,-.25),(2.95,1.4,6.3,1.05,.25),(-1.55,3.9,6.9,1.05,-.1),(1.6,4.0,6.5,1.05,.15),(-4.9,3.4,6.4,1.1,-.2),(4.9,3.6,6.0,1.1,.2),(0,6.6,7.2,1.1,0),(-3.4,6.4,6.8,1.1,0),(3.4,6.6,7.1,1.1,0),(-6.6,6.0,6.6,1.1,0),(6.6,6.0,6.6,1.1,0),(-3.4,-1.5,2.3,.95,-.2),(3.5,-1.6,2.0,.95,.2)])]
back,RW=villus(0,0,HM,RM,epi,3,0,60,56,True)      # back half of the middle villus: a single layer of tall cells, opened to show the inside
inner=[]; q=60; a=np.linspace(math.radians(18),math.radians(162),q); IV=[(cx+max(.001,rr-.26)*math.cos(t),cy+max(.001,rr-.26)*math.sin(t),min(z,HM+RM*.95-.26)) for cx,cy,z,rr in RW for t in a]; lin=mat('lin',(.80,.34,.36),.4,.4,.4,8,bd=.04); mesh('iv',IV,[(i*q+j+1,i*q+j,(i+1)*q+j,(i+1)*q+j+1) for i in range(len(RW)-1) for j in range(q-1)],lin)
NC_=[]      # the cut edge: single row of tall lining cells with nuclei
cellm=mat('ce',(.95,.60,.52),.35,.5); nuc=mat('nu',(.42,.10,.42),.35,.5); prof=A3([(cx,cy,z,rr) for cx,cy,z,rr in RW]); L_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.stack([prof[:,3],prof[:,2]],-1),axis=0),axis=1))]); ne=30; Vc,Fc=ball(12,8,1); CE=[]; NU=[]
for sd in(1,-1):
    for i in range(ne):
        s=(i+.5)/ne*L_[-1]; cx,cy,z,rr=[np.interp(s,L_,prof[:,c]) for c in range(4)]; s2=min(L_[-1],s+.05); r2,z2=np.interp(s2,L_,prof[:,3]),np.interp(s2,L_,prof[:,2]); t=A3([r2-rr,z2-z]); t/=np.linalg.norm(t)+1e-9; n=A3([t[1],-t[0]]); an=math.radians(18); ex,ey=rr*math.cos(an),rr*math.sin(an); c=A3([cx+sd*(ex-n[0]*.15),cy+ey-.03,z-n[1]*.15]); R=np.stack([A3([sd*n[0],0,n[1]]),A3([0,1,0]),A3([sd*t[0],0,t[1]])],1); CE.append((c,R,A3([.20,.13,L_[-1]/ne*.53]),(i*7+int(sd>0))%6==0)); NU.append((c-R@A3([.05,.10,0]),R))
for g,m in((0,cellm),(1,gob)): it=[c for c in CE if c[3]==g]; b=Batch('ce',np.sign(A3(Vc))*np.abs(A3(Vc))**.75,Fc,len(it),m); b.set(A3([R@np.diag(s) for c,R,s,_ in it]),A3([c for c,_,_,_ in it]))
b=Batch('nu',Vc,Fc,len(NU),nuc); b.set(A3([R@np.diag([.07,.05,.055]) for c,R in NU]),A3([c for c,_ in NU]))
# vessels: arteriole up one side, net of capillaries just under the lining, venule down; lymph vessel in the middle
cv=lambda P,r,m,n=60,q=12:(lambda t:(t.set(spline(P,n),r),t)[1])(Tube('ve',n,m,q)); wx=lambda z:np.interp(z,prof[:,2],prof[:,3])
AR=[(-.42,.10,-.6),(-.44,.12,2.0),(-.40,.10,4.2),(-.30,.08,6.0),(-.10,.06,6.75)]; VE=[(.42,.10,-.6),(.46,.12,2.0),(.42,.10,4.2),(.32,.08,6.0),(.12,.06,6.70)]; cv(AR,np.interp(np.linspace(0,1,60),[0,1],[.13,.08]),art); cv(VE,np.interp(np.linspace(0,1,60),[0,1],[.17,.10]),vei); cv([(0,.42,-.6),(.03,.44,2.2),(-.02,.42,4.4),(0,.40,6.1)],np.interp(np.linspace(0,1,60),[0,.9,1],[.20,.17,.03]),lac)
NETS=[]
for i in range(15):
    z=.35+i*.45; 
    for s,P0 in((-1,AR),(1,VE)):
        w_=wx(z)-.40; xo=np.interp(z,[p[2] for p in P0],[p[0] for p in P0]); cv([(xo,.10,z-.10),(s*w_*.80,.02,z+.02),(s*w_*.98,.10,z+.16),(s*w_*.93,.24,z+.42)],.052,cap,14,8); 
    if i%2==0: cv([(-(wx(z)-.42),.28,z),(-.3,.62,z+.2),(.3,.62,z+.05),((wx(z)-.42),.28,z+.25)],.045,cap,24,8)
for s in(1,-1): cv([(s*(wx(z)-.43),.13+.05*math.sin(z*5),z) for z in np.linspace(.2,6.4,18)]+[(s*.35,.10,6.98),(0,.08,7.10)],.055,cap,90,8)
mesh('floor',[(-30,-4,-.1),(30,-4,-.1),(30,30,-.1),(-30,30,-.1)],[(0,1,2,3)],base_,False)
def hexm(k5=False):
    V=[];F=[]; n=5 if k5 else 6; t=np.linspace(0,2*math.pi,n+1)[:-1]; R=.095 if k5 else .105; at=[(R*math.cos(a),R*math.sin(a),0,.050) for a in t]+[(R*1.8*math.cos(a),R*1.8*math.sin(a),0,.034) for a in t[1:]]+([(R*2.6*math.cos(t[1]),R*2.6*math.sin(t[1]),0,.036)] if k5 else [])
    for x,y,z,r in at: v_,f_=ball(8,6,r); k=len(V); V+=[(a+x,b+y,c+z) for a,b,c in v_]; F+=[tuple(q+k for q in g) for g in f_]
    return V,F
NG=74; G1=Batch('g',*hexm(),NG,gold); G2=Batch('f',*hexm(True),NG,pink); NR=60; RB=Batch('r',*disc(14,8,.085),NR,rcell)
def path(j,typ,rn):      # start in the gut space, touch the lining, cross one cell, slip into the capillary, ride down the vein
    s=1 if rn[0]<.5 else -1; z=.8+rn[1]*5.6; w_=wx(z); st_=A3([s*(1.6+2.0*rn[2]),-1.6+2.0*rn[3],z+3.6+3.0*rn[4]]); near=A3([s*(w_+.22),-.12,z+.35]); inn=A3([s*(w_-.14),-.13,z]); capi=A3([s*(w_-.42),-.10,z-.05]); vx=np.interp(z,[p[2] for p in VE],[p[0] for p in VE]); v1=A3([vx*(1 if s>0 else .9),-.12,z-.35]); v0=A3([.42,-.10,-.8]); return spline([st_,near,inn,capi,v1,v0],80),[0,.40,.52,.62,.78,1]
PTH=[[path(j,k,[rnd.random() for _ in range(5)]) for j in range(NG)] for k in range(2)]; Q=[[rnd.random() for j in range(NG)] for k in range(2)]; RT=[[A3([rnd.uniform(0,6.3) for _ in range(3)]) for j in range(NG)] for k in range(2)]
light((-6,-9,11),1000,4,(1,.95,.9),(0,0,4)); light((7,-6,3),420,4,(1,.75,.65),(0,0,3)); light((0,10,13),1500,6,(.55,.75,1),(0,2,6)); light((0,-6,8),180,3,(1,.9,.85),(0,0,5)); BG.inputs['Color'].default_value=(.030,.008,.012,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=.9
def pose(t):
    u=t/T
    for k,B in enumerate((G1,G2)):
        X=[];S=[]; go=(EV['glu'] if k==0 else EV['fru'])-.35
        for j in range(NG):
            C,kk=PTH[k][j]; f=.05+.33*min(1,(t+.8)/2.6)*(.55+.45*Q[k][j])+max(0,(t-go+.6*(Q[k][j]<.35)*1.2)*.62-.55*Q[k][j]*.6); f=max(0,min(1,f)); g=np.interp(f,[0,.40,.52,.62,.78,1],[0,.2,.4,.6,.8,1]); i=g*79; a=int(i); p=C[a]*(1-(i-a))+C[min(79,a+1)]*(i-a); w_=(1-min(1,f/.42)); p=p+A3([.16*math.sin(t*1.7+j),.14*math.cos(t*1.5+j*2),.18*math.sin(t*1.3+j*3)])*w_; X.append(p); S.append((1.0 if f<.5 else .80) if f<.985 else 1e-4)
        B.set(A3([E(*(RT[k][j]+t*.8))*S[j] for j in range(NG)]),A3(X))
    P(gold)['Emission Strength'].default_value=.6+.9*sm(t,EV['glu']-.1,EV['glu']+.1)*(1-sm(t,EV['fru']-.1,EV['fru']+.15)); P(pink)['Emission Strength'].default_value=.6+1.1*sm(t,EV['fru']-.1,EV['fru']+.1); P(cap)['Emission Strength'].default_value=.25+.5*sm(t,EV['glu']-.2,T)
    f=(np.arange(NR)/NR+t*.42)%1; up=np.arange(NR)%2==0; CA,CV=spline(AR,60),spline(VE,60)[::-1]; RB.set(np.repeat(np.eye(3)[None],NR,0)*0+np.stack([E(j*1.3,j*.7+t,0) for j in range(NR)]),A3([(CA if up[j] else CV)[int(f[j]*59)]+A3([0,-.135,0]) for j in range(NR)]))
    e=sm(u,.0,.8); a=math.radians(-20+30*u); r=17.5-7.4*e; aim((r*math.sin(a),-r*math.cos(a),7.4-1.6*e),(0,.2,4.0+.95*e)); return dict(tip=(0,-.2,7.6),cap=(-(wx(4.5)-.4),-.1,4.5),vein=(.42,-.1,3.4),glu=(-1.75,-.4,6.0),fru=(1.75,-.4,5.2),lac=(0,.3,3.0))
run(pose)
