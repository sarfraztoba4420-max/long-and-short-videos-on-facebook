# artery opened lengthwise, standing upright; blood flows down (arteries) with passengers that change per story
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); random.seed(4); rnd=random.Random(8)
NT,NZ,L=44,170,24.0; TH=np.linspace(0,np.pi,NT+1); Z=np.linspace(-L/2,L/2,NZ+1); ct,st_=np.cos(TH),np.sin(TH)
wob=np.array([[noise.noise(Vector((math.cos(t)*2,math.sin(t)*2,z*.8))) for t in TH] for z in Z])
outer=mat('outer',(.42,.025,.03),.38,.5,.55,5); media=mat('media',(.62,.12,.11),.42,.3,.5,11); endo=mat('endo',(.55,.09,.09),.3,.6,.25,8); intima=mat('int',(.85,.36,.33),.28,.6,.25,9)
grid=[(j*(NT+1)+i,j*(NT+1)+i+1,(j+1)*(NT+1)+i+1,(j+1)*(NT+1)+i) for j in range(NZ) for i in range(NT)]; K=5; cg=[(j*K+k,j*K+k+1,(j+1)*K+k+1,(j+1)*K+k) for j in range(NZ) for k in range(K-1)]; parts={}
shell=lambda R:np.stack([R*ct,R*st_,np.repeat(Z[:,None],NT+1,1)],-1).reshape(-1,3)
def cut(R0,R1,side,b):
    i=0 if side==0 else NT; a,c=R0[:,i],R1[:,i]; k=np.arange(K)/(K-1); r=a[:,None]+(c-a)[:,None]*k; y=-b*np.sin(np.pi*k)[None]*np.minimum(1,np.abs(c-a)*3)[:,None]; return np.stack([(1 if side==0 else -1)*r,y,np.repeat(Z[:,None],K,1)],-1).reshape(-1,3)
def setp(n,V,F,m):
    if n not in parts: parts[n]=mesh(n,V,F,m)
    else: setv(parts[n],V)
def wall(ri,tm,ta):
    ri=ri[:,None]+wob*.03; rm=ri+.09+tm[:,None]+wob*.03; ro=rm+ta+wob*.06; setp('o',shell(ro),grid,outer); setp('e',shell(ri),[f[::-1] for f in grid],endo)
    for sd in(0,1): setp(f'a{sd}',cut(rm,ro,sd,.10),cg,outer); setp(f'b{sd}',cut(ri+.09,rm,sd,.14),cg,media); setp(f'c{sd}',cut(ri,ri+.09,sd,.06),cg,intima)
S0=1.75; HR=dict(s4=1.3,e6=1.15,e3=1.15,e8=1.2,t6=1.1,d5=1.15)[SHOT]; pz=lambda t:wave(t*HR+(Z-L/2)*.012)
def geom(t):
    p=pz(t); o=np.ones_like(Z)
    if SHOT=='s4': k=sm(t,EV['six']-.5,EV['six']+.4); return S0*(1+(.07+.05*k)*p),.45*o
    if SHOT=='e6': k=sm(t,EV['stress']+.1,EV['bp']+.5); return S0*(1-.36*k)*(1+.05*p*(1-.4*k)),(.42+.42*k)*o
    if SHOT=='t6': k=sm(t,EV['three'],EV['worse']+.3); return S0*(1+(.13-.115*k)*p-.10*k),(.42+.10*k)*o      # the lining loses some of its ability to widen the artery
    return S0*(1+.06*p),.42*o
# ---- passengers
def hexring(R,r,bonds,n=0): return None
def mol_caffeine():      # caffeine C8H10N4O2: six-ring fused to five-ring, 3 methyls, 2 oxygens (hydrogens left out)
    s=.10; h=[(math.cos(math.radians(a))*1.40,math.sin(math.radians(a))*1.40) for a in(30,90,150,210,270,330)]; c4,c5=A3(h[0]),A3(h[5]); m=(c4+c5)/2; d=A3([1,0]); f1=c4+d*1.31+A3([0,.43]); f3=c5+d*1.31-A3([0,.43]); f2=m+d*2.15
    at=[('C',h[0]),('N',h[1]),('C',h[2]),('N',h[3]),('C',h[4]),('C',h[5]),('N',tuple(f1)),('C',tuple(f2)),('N',tuple(f3))]; # ring atoms
    ex=[('O',A3(h[2])*1.87),('O',A3(h[4])*1.87),('M',A3(h[3])*2.05),('M',A3(h[1])*2.05),('M',f3+A3([.75,-1.25]))]
    return at+[(a,tuple(p)) for a,p in ex],[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,6),(6,7),(7,8),(8,5),(2,9),(4,10),(3,11),(1,12),(8,13)]
def build(at,bd,s):
    G={'C':[[],[]],'N':[[],[]],'O':[[],[]],'M':[[],[]]}; v,f=ball(10,7,1); v=A3(v)
    for a,(x,y) in at: g=G[a]; k=sum(len(q) for q in g[0]); g[1]+=[tuple(i+k for i in q) for q in f]; g[0].append(v*(.62 if a!='M' else .68)*s+A3([x*s,y*s,0]))
    g=G['C']
    for i,j in bd:
        a,b=A3([*at[i][1],0])*s,A3([*at[j][1],0])*s; d=b-a; n=np.cross(d,(0,0,1)); n/=np.linalg.norm(n); q=[]; 
        for e in(a,b):
            for w in range(6): an=w*math.pi/3; q.append(e+.24*s*(n*math.cos(an)+A3([0,0,1])*math.sin(an)))
        k=sum(len(z) for z in g[0]); g[0].append(A3(q)); g[1]+=[(k+w,k+(w+1)%6,k+6+(w+1)%6,k+6+w) for w in range(6)]
    return {a:(np.concatenate(g[0]),g[1]) for a,g in G.items() if g[0]}
glowm=lambda n,c,e,r=.25:mat(n,c,r,.6,emit=e)
def passengers(kind,N,s=.105):
    if kind=='caf': M=dict(C=glowm('cC',(.62,.95,.10),.55),N=glowm('cN',(.10,.35,1),.5),O=glowm('cO',(1,.12,.05),.5),M=glowm('cM',(.85,1,.55),.55)); parts_=build(*mol_caffeine(),s); return [Batch('p'+k,v,f,N,M[k]) for k,(v,f) in parts_.items()]
    if kind=='glu':        # glucose drawn as a little six-sided ring
        t=np.linspace(0,2*math.pi,7)[:-1]; at=[('O' if i==0 else 'C',(1.4*math.cos(a),1.4*math.sin(a))) for i,a in enumerate(t)]+[('M',(2.6*math.cos(a),2.6*math.sin(a))) for a in t[1:]]; bd=[(i,(i+1)%6) for i in range(6)]+[(i,i+5) for i in range(1,6)]; M=dict(C=glowm('gC',(1,.80,.30),.55),O=glowm('gO',(1,.30,.05),.5),M=glowm('gM',(1,.95,.75),.6)); return [Batch('p'+k,v,f,N,M[k]) for k,(v,f) in build(at,bd,s).items()]
    if kind=='nor': return [Batch('n',*ball(12,8,.10),N,glowm('nor',(1,.35,.02),1.1))]
NC=135; rad=np.array([rnd.uniform(.05,1)**.6 for _ in range(NC)]); th=np.array([rnd.uniform(.12,math.pi-.12) if rnd.random()<.8 else rnd.uniform(-1.15,-.3) for _ in range(NC)]); rx=np.array([[rnd.uniform(0,6.3),rnd.uniform(0,6.3)] for _ in range(NC)]); kk=np.array([rnd.uniform(.8,1.1) for _ in range(NC)]); z0=np.array([rnd.uniform(0,L) for _ in range(NC)]); BR=Batch('cells',*disc(24,10),NC,rbc)
KIND=dict(e3='caf',e8='caf',e6='nor',d5='glu').get(SHOT); NP=dict(e3=90,e8=190,e6=150,d5=230).get(SHOT,0); PB=passengers(KIND,NP) if KIND else []
pr=np.array([rnd.uniform(.05,1)**.5 for _ in range(NP)]); pt=np.array([rnd.uniform(.1,math.pi-.1) if rnd.random()<.72 else rnd.uniform(-1.25,-.2) for _ in range(NP)]); pz0=np.array([rnd.uniform(0,L) for _ in range(NP)]); pa=np.array([rnd.random() for _ in range(NP)]); pq=np.array([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NP)])
def travel(t): n=int(t*96); return sum(1.5+3.4*float(wave(i/96*HR)) for i in range(n))/96
light((-6,-8,6),900,4,(1,.95,.9)); light((7,-5,-2),350,5,(.75,.85,1)); light((0,-4,-9),420,4,(1,.9,.8),(0,0,-5)); light((4,6,3),700,3,(.4,.6,1)); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.4
def frac(t):      # share of the passengers present
    return dict(e3=lambda:.08+.92*sm(t,.4,T),e8=lambda:.45+.55*sm(t,.1,EV['all']+.5) if SHOT=='e8' else 0,e6=lambda:sm(t,EV['stress']-.2,EV['stress']+1.6) if SHOT=='e6' else 0,d5=lambda:.12+.88*sm(t,.1,EV['peak']+.3) if SHOT=='d5' else 0)[SHOT]()
def pose(t):
    u=t/T; ri,tm=geom(t); wall(ri,tm,.22); D=travel(t); R_=lambda z:np.interp(z,Z,ri)
    slow=1-.35*(sm(t,EV['three'],EV['worse']) if SHOT=='t6' else 0); z=((z0-D*(1.25-.5*rad)*slow)%L)-L/2; r=rad*np.maximum(0,R_(z)-.34); BR.set(np.array([E(rx[j,0]+D*.35,rx[j,1]+t*.5,0)*kk[j] for j in range(NC)]),np.stack([r*np.cos(th),r*np.sin(th),z],-1))
    if PB:
        f=frac(t); k=np.clip((f*1.1-pa)/.1,0,1); zz=((pz0-D*(1.2-.4*pr))%L)-L/2; rr=pr*np.maximum(0,R_(zz)-.25)
        if SHOT=='e3': e=1-np.clip((f*1.1-pa)/.16,0,1); rr=rr+e*2.6         # caffeine seeps in through the wall
        if SHOT=='e6': g=sm(t,EV['stress'],EV['bp']); rr=np.where(pa<.55,rr*(1-g)+(R_(zz)-.08)*g,rr)
        RR=np.array([E(pq[j,0]+t*.7,pq[j,1]+t*.5,pq[j,2])*max(k[j],1e-4) for j in range(NP)]); LL=np.stack([rr*np.cos(pt),rr*np.sin(pt)-(0),zz],-1); [b.set(RR,LL) for b in PB]
    if SHOT=='s4': aim((-1.8+3.4*u,-12.6+1.4*u,2.4-2.0*u),(0,0,.2),44)
    elif SHOT=='e3': e=sm(t,0,1.1); aim((2.4-2.6*u,-5.2-6.6*e,5.0-3.0*e),(0,0,2.8-2.6*e),44)
    elif SHOT=='e6': aim((-1.6+3.0*u,-13.4+2.2*u,3.4-2.6*u),(0,0,.6),44)
    elif SHOT=='e8': aim((1.6-3.6*u,-8.6-2.8*math.sin(u*1.57),-2.6+4.0*u),(0,0,-.5+.8*u),44)
    elif SHOT=='t6': aim((-1.4+3.2*u,-14.2+2.6*u,1.4+.8*u),(0,0,0),44)
    else: e=sm(t,0,.9); aim((-1.8+3.2*u,-7.0-5.2*e,-1.5+2.6*u),(0,0,.1),44)
    f=lambda z_,r_:(r_,0,z_); q=lambda z_:float(np.interp(z_,Z,ri)); return dict(l=(-q(0),0,0),r=(q(0),0,0),wall=(q(-1.6)+.3,0,-1.6),lum=(0,.3,0),lo=(-q(0)-.09-float(tm[0])-.22,0,0),ro=(q(0)+.09+float(tm[0])+.22,0,0))
if __name__=='__main__': run(pose)
