# deep calf vein opened lengthwise: two-leaflet valves, one-way flow, the calf muscle pump, and a clot starting in a valve pocket
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(11); R0=1.62; ZV=(-4.3,4.1); HV=2.5; L=26.0; NZ,NT=200,40; Z=np.linspace(-L/2,L/2,NZ+1); TH=np.linspace(0,np.pi,NT+1); wob=np.array([[noise.noise(Vector((math.cos(a)*2,math.sin(a)*2,z*.7))) for a in TH] for z in Z])
outer=mat('ou',(.16,.12,.34),.42,.45,.5,5,bd=.10); media=mat('me',(.44,.18,.27),.42,.35,.5,11,bd=.08); endo=mat('en',(.50,.17,.24),.3,.6,.25,8,bd=.05); inti=mat('in',(.80,.46,.50),.3,.6,.2,9); leaf=mat('le',(.90,.66,.62),.32,.55,.25,10,bd=.03,emit=.05,ec=(1,.6,.5),alpha=.93); edge=mat('ed',(.98,.82,.78),.3,.6,emit=.15,ec=(1,.75,.7)); ven=mat('ven',(.27,.004,.014),.24,.7); fib=mat('fib',(.95,.82,.62),.5,.2,emit=.22,ec=(1,.8,.5)); clotm=mat('clot',(.15,.004,.008),.45,.45,.9,3.4,bd=.20,col2=(.25,.012,.012),cs=2.2)
grid=[(j*(NT+1)+i,j*(NT+1)+i+1,(j+1)*(NT+1)+i+1,(j+1)*(NT+1)+i) for j in range(NZ) for i in range(NT)]; K=5; cg=[(j*K+k,j*K+k+1,(j+1)*K+k+1,(j+1)*K+k) for j in range(NZ) for k in range(K-1)]; parts={}
def setp(n,V,F,m):
    if n not in parts: parts[n]=mesh(n,V,F,m)
    else: setv(parts[n],V)
def rad(z): return R0+sum(.24*np.exp(-((z-(zv+.85*HV))/1.05)**2)-.07*np.exp(-((z-zv)/.45)**2) for zv in ZV)      # the wall bulges beside each valve (valve sinus)
SQ=lambda z:np.exp(-((z+.1)/2.5)**2)      # part of the vein the muscle presses on
def wall(kx):      # kx: sideways squeeze per height
    R=rad(Z); X=lambda r:np.stack([r*np.cos(TH)*kx[:,None],r*np.sin(TH)*(1+.10*(1-kx[:,None])),np.repeat(Z[:,None],NT+1,1)],-1).reshape(-1,3); ri=R[:,None]+wob*.03; rm=ri+.20+wob*.02; ro=rm+.17+wob*.05; setp('o',X(ro),grid,outer); setp('e',X(ri),[f[::-1] for f in grid],endo)
    for sd in(0,1):
        i=0 if sd==0 else NT
        for nm,a,c,b,m in(('a',rm,ro,.08,outer),('b',ri+.06,rm,.10,media),('c',ri,ri+.06,.05,inti)):
            a_,c_=a[:,i],c[:,i]; k=np.arange(K)/(K-1); r=(a_[:,None]+(c_-a_)[:,None]*k)*kx[:,None]; y=-b*np.sin(np.pi*k)[None]*np.ones((NZ+1,1)); setp(nm+str(sd),np.stack([(1 if sd==0 else -1)*r,y,np.repeat(Z[:,None],K,1)],-1).reshape(-1,3),cg,m)
NA,NS=26,14; lg=[(j*(NS+1)+i,j*(NS+1)+i+1,(j+1)*(NS+1)+i+1,(j+1)*(NS+1)+i) for j in range(NA) for i in range(NS)]; LF={}; ET={}
def cusp(v,sd,op,kxv,flut=0):      # one leaflet: attached along a U on the wall, free edge meets its partner in the middle
    a=np.linspace(math.radians(-7),math.pi/2,NA+1)[:,None]; s=np.linspace(0,1,NS+1)[None]; z0=ZV[v]; sg=1 if sd==0 else -1; c=np.cos(a); c0=np.maximum(c,0); si=np.sin(a); zA=z0+HV*np.abs(si)**2.2; RA=rad(zA)*1.0; A=np.stack([RA*c,RA*si,zA],-1); zF=z0+HV*(1-.10*c0*(1-op)); Rf=rad(zF)
    F=np.stack([(.02+.80*op*Rf*c0)+flut*.05*np.sin(a*3)*op,Rf*si*(1-.02),zF],-1); P3=A*(1-s[...,None])+F*s[...,None]; b=np.sin(np.pi*s)*c0; P3[...,0]+=-b*(.10*(1-op))+b*.12*op; P3[...,2]-=b*.62*(1-op); P3[...,0]=np.minimum(P3[...,0],rad(P3[...,2])*np.sqrt(np.clip(1-(P3[...,1]/rad(P3[...,2]))**2,0,1))+.02); P3[...,0]*=sg*kxv; V=P3.reshape(-1,3); k=(v,sd)
    if k not in LF: LF[k]=mesh('leaf',V,lg,leaf); ET[k]=Tube('edge',NS+1,edge,8); ET[(k,1)]=Tube('rim',NA+1,edge,6)
    else: setv(LF[k],V)
    ET[k].set(P3[0]+A3([0,-.01,0]),np.linspace(.055,.035,NS+1)); ET[(k,1)].set(P3[:,-1],.028)
# --- the pump cycle: muscle pressure m(t), valve opening, flow below / above the squeezed segment
def cyc(t):      # returns muscle squeeze 0..1, open fraction of lower and upper valve, flow speed below, above
    if SHOT=='t4':
        a=EV['step']-.12; per=1.02; x=(t-a)/per
        if x<0 or x>=2: g=t-(a+2*per); r=math.exp(-max(0,g)*5) if x>=2 else 0; return 0,.75*sm(g,0,.3)*(1-sm(g,.9,1.4)) if x>=2 else .5,0,.55*(r+.15) if x>=2 else .5,-.28*math.exp(-max(0,g)*3.2) if x>=2 else 0
        f=x%1; m=sm(f,.0,.24)*(1-sm(f,.50,.78)); up=sm(f,.05,.16)*(1-sm(f,.42,.54)); lo=sm(f,.56,.68)*(1-sm(f,.93,1)); return m,lo,up,5.4*lo,9.5*up-.8*math.exp(-((f-.53)/.05)**2)
    if SHOT=='t3': f=(t/1.15+.15)%1; up=sm(f,.05,.20)*(1-sm(f,.48,.62)); return 0,up,up,3.4*up,3.4*up-.5*math.exp(-((f-.60)/.05)**2)
    s=1-sm(t,0,1.4); f=(t*1.1)%1; up=.10+.10*math.sin(t*2.2); return 0,up*.8,up,.26+1.2*s,.26+1.2*s
NC=176; q0=np.array([[rnd.uniform(-L/2,L/2),rnd.uniform(.02,1)**.55,rnd.uniform(.05,math.pi-.05) if rnd.random()<.80 else rnd.uniform(-.95,-.10)] for _ in range(NC)]); rx=np.array([[rnd.uniform(0,6.3),rnd.uniform(0,6.3)] for _ in range(NC)]); ks=np.array([rnd.uniform(.82,1.08) for _ in range(NC)]); BR=Batch('cells',*disc(22,10),NC,ven); ST=1/48; SIM=[q0[:,0].copy()]
def simz(t):
    n=int(round(t/ST))
    while len(SIM)<=n:
        z=SIM[-1]; tt=(len(SIM)-1)*ST; m,lo,up,vb,va=cyc(tt); w_=np.clip((z-ZV[0]-HV)/(ZV[1]-ZV[0]),0,1); v=vb*(1-w_)+va*w_; v=v*(1.18-.42*q0[:,1]); SIM.append((z+v*ST+L/2)%L-L/2)
    return SIM[n]
def place(z,lo,up,kf):      # keep the cells inside the wall and between the leaflets
    z=z.copy(); x=q0[:,1]*np.cos(q0[:,2]); y=q0[:,1]*np.sin(q0[:,2])
    for zv,op in((ZV[0],lo),(ZV[1],up)):
        zt=zv+HV; c=1-op; b=(z>zt-2.4)&(z<=zt); z=np.where(b,zt-2.4+(z-(zt-2.4))*(1-.42*c),z); a=(z>zt)&(z<zt+1.8); z=np.where(a,zt+1.8-(zt+1.8-z)*(1-.30*c),z)
    R=rad(z)-.36; X,Y=x*R*np.interp(z,Z,kf),y*R
    for zv,op in((ZV[0],lo),(ZV[1],up)): zt=zv+HV; g=np.clip((z-zv)/HV,0,1); lim=(1-g)*1.0+g*(.10+.74*op); i=(z>zv)&(z<=zt); X=np.where(i,np.clip(X,-lim*(R),lim*(R)),X)
    return np.stack([X,Y,z],-1)
# blood resting in the valve pockets
PK=[]
for v in(0,1):
    for sd in(1,-1):
        for _ in range(7): PK.append((v,sd,rnd.uniform(.62,.93),rnd.uniform(.10,1.2),rnd.uniform(.45,.98),rnd.uniform(0,6.3)))
BP_=Batch('pocket',*disc(22,10),len(PK),ven)
def pockets(t,op):
    Rm=[];Lc=[]
    for i,(v,sd,r,a,h,f) in enumerate(PK): z=ZV[v]+HV*(h+.02*math.sin(t*1.7+f)); R=rad(z)-.28; o=op[v]; Lc.append((sd*R*r*math.cos(a)*(1+.05*o),R*r*math.sin(a),z+.10)); Rm.append(E(f+t*.5,f*2+t*.35,0)*(.86*(1-.75*o)))
    BP_.set(A3(Rm),A3(Lc))
if SHOT=='t4':      # calf muscle on both sides
    musm=mat('muscle',(.50,.045,.04),.40,.5,.8,5,bd=.10,col2=(.60,.10,.075),cs=2.4,stretch=(6,6,.35)); NQ,NH=40,60; mf=[(j*NQ+i,j*NQ+(i+1)%NQ,(j+1)*NQ+(i+1)%NQ,(j+1)*NQ+i) for j in range(NH) for i in range(NQ)]; MU={}
    def muscle(m):
        zz=np.linspace(-L/2,L/2,NH+1)[:,None]; a=np.linspace(0,2*math.pi,NQ,endpoint=False)[None]
        for sd in(1,-1):
            r=2.15+.10*np.cos(zz*.25)+.55*m*np.exp(-(zz/4.2)**2); rip=1+.030*np.cos(a*11)+.012*np.cos(a*23+1); cx=(R0+.62+2.15)-.62*m*SQ(zz); V=np.stack([sd*(cx+r*np.cos(a)*rip),.55+r*1.05*np.sin(a)*rip,np.repeat(zz,NQ,1)],-1).reshape(-1,3)
            if sd not in MU: MU[sd]=mesh('mus',V,mf,musm)
            else: setv(MU[sd],V)
if SHOT=='t7':      # clot: fibrin threads and trapped cells growing out of the right-hand pocket of the upper valve
    ZC=ZV[1]+HV*.72; NCc=92; cp=[]
    for i in range(NCc): f=(i/NCc)**.75; h=-.95+f*3.3; w_=.62*(1-.50*max(0,f-.45)/.55)*math.sqrt(rnd.random()); a=rnd.uniform(0,6.28); cp.append((max(.16,.98-.10*f+w_*math.cos(a)*.85),.42+w_*math.sin(a)*.9,ZC+h,f,rnd.uniform(0,6.3),rnd.uniform(0,6.3)))
    cp=A3(cp); BC=Batch('trap',*disc(20,8),NCc,ven); FT=[]
    for i in range(44): a=cp[rnd.randrange(NCc)]; b=cp[min(NCc-1,max(0,int(a[3]**1.333*NCc)+rnd.randrange(-24,24)))]; j=[rnd.uniform(-.30,.30) for _ in range(3)]; tb=Tube('fib',9,fib,6); FT.append((tb,a,b,j,max(a[3],b[3])))
    Vb,Fb=ball(44,26,1); Vb=A3(Vb); nb=A3([noise.noise(Vector((q*1.7).tolist())) for q in Vb]); nc=A3([noise.noise(Vector((q*4.4+3).tolist())) for q in Vb]); MASS=mesh('mass',Vb,Fb,clotm)
    def clot(g):
        k=np.clip((g*1.12-cp[:,3])/.12,0,1); BC.set(A3([E(c[4],c[5],0)*max(1e-4,q)*.88 for c,q in zip(cp,k)]),cp[:,:3]); r=.05+.95*g; setv(MASS,A3([.98-.06*g,.52,ZC-.75+1.20*g])+Vb*(1+.34*nb+.13*nc)[:,None]*A3([.60*r**.6,.56*r**.6,.34+1.34*g])*(g>.01))
        for tb,a,b,j,f in FT: q=min(1,max(0,(g*1.15-f)/.15)); s=np.linspace(0,1,9)[:,None]; C=a[:3]*(1-s)+b[:3]*s+A3(j)*np.sin(np.pi*s)+A3([-.14,-.22,0]); tb.set(a[:3]+(C-a[:3])*max(.02,q),.020*(q>0)+1e-4)
light((-6,-9,7),950,4,(1,.95,.92)); light((7,-7,-3),420,5,(.70,.80,1)); light((0,-5,-10),380,4,(1,.8,.8),(0,0,-5)); light((4,7,3),700,3,(.4,.55,1)); BG.inputs['Color'].default_value=(.006,.010,.030,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.6; sc.cycles.transparent_max_bounces=6
ADH=np.array([rnd.random() for _ in range(NC)])
def pose(t):
    u=t/T; m,lo,up,vb,va=cyc(t); kx=1-.60*m*SQ(Z); wall(kx)
    for v,op in((0,lo),(1,up)):
        for sd in(0,1): cusp(v,sd,op,1.0,math.sin(t*21+sd*2)*(op>.3))
    z=simz(t); X=place(z,lo,up,kx); BR.set(A3([E(rx[j,0]+z[j]*.35,rx[j,1]+t*.4,0)*ks[j] for j in range(NC)]),X); pockets(t,(lo,up)); zu=ZV[1]+HV
    if SHOT=='t3': e=sm(u,.05,.95); P(leaf)['Emission Strength'].default_value=.05+.50*sm(t,EV['valves']-.15,EV['valves']+.15)*(1-.5*sm(t,EV['valves']+.4,T)); a=math.radians(-20+26*u); r=20.5-9.5*e; aim((r*math.sin(a),-r*math.cos(a),1.0+5.2*e),(0,.3,.2+5.2*e))
    if SHOT=='t4': muscle(m); s=sm(t,EV['stop']-.35,EV['stop']+.45); P(leaf)['Emission Strength'].default_value=.05+.55*s*(.8+.2*math.sin(t*9)); P(musm)['Coat Weight'].default_value=.5+.2*m; a=math.radians(-15+28*u); r=22.0-10.5*s; aim((r*math.sin(a),-r*math.cos(a),1.4+5.6*s),(0,.3,.3+5.7*s))
    if SHOT=='t7': g=sm(t,EV['four']+.1,T-.1)**.8; clot(g); a=math.radians(20-36*u); r=15.5-5.2*sm(u); P(clotm)['Emission Color'].default_value=(1,.05,.02,1); P(clotm)['Emission Strength'].default_value=.22*sm(t,EV['clot']-.4,EV['clot']+.2); aim((r*math.sin(a),-r*math.cos(a),4.6+2.0*u),(.25,.3,5.4+.7*u))
    return dict(vL=(-R0*.4,0,zu),vR=(R0*.4,0,zu),low=(0,0,ZV[0]+HV),musL=(-3.6,-1.6,0),musR=(3.6,-1.6,0),wall=(R0+.2,0,.5),clot=(.95,.0,ZV[1]+HV*.72+.6),mid=(0,0,0))
run(pose)
