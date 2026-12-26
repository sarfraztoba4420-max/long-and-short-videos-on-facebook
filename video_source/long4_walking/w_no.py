# inside an artery, lying along the picture: faster blood brushes the lining, the lining releases nitric oxide (N+O pairs), the muscle layer relaxes and the artery widens
# EV: fast (flow speeds up), feel (lining lights up), no (gas released), relax (artery widens). base n1 = whole story, n2 = already wide, camera travels with the blood
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); random.seed(4); rnd=random.Random(18)
NT,NZ,L=48,150,26.0; TH=np.linspace(0,np.pi,NT+1); X=np.linspace(-L/2,L/2,NZ+1); ct,st_=np.cos(TH),np.sin(TH)
wob=np.array([[noise.noise(Vector((math.cos(t)*2,math.sin(t)*2,x*.8))) for t in TH] for x in X])
outer=mat('outer',(.42,.025,.03),.38,.5,.55,5); media=mat('media',(.60,.11,.10),.42,.3,.7,3.2,bd=.12,stretch=(.35,2.6,2.6)); endo=mat('endo',(.80,.24,.22),.28,.7,.30,5,bd=.05); intima=mat('int',(.90,.45,.40),.28,.6,.25,9)
grid=[(j*(NT+1)+i,j*(NT+1)+i+1,(j+1)*(NT+1)+i+1,(j+1)*(NT+1)+i) for j in range(NZ) for i in range(NT)]; K=5; cg=[(j*K+k,j*K+k+1,(j+1)*K+k+1,(j+1)*K+k) for j in range(NZ) for k in range(K-1)]; parts={}
# the artery lies along x; the front half (towards the camera, -y) is cut away
shell=lambda R:np.stack([np.repeat(X[:,None],NT+1,1),R*st_,R*ct],-1).reshape(-1,3)
def cut(R0,R1,side,b):
    i=0 if side==0 else NT; a,c=R0[:,i],R1[:,i]; k=np.arange(K)/(K-1); r=a[:,None]+(c-a)[:,None]*k; y=-b*np.sin(np.pi*k)[None]*np.minimum(1,np.abs(c-a)*3)[:,None]; return np.stack([np.repeat(X[:,None],K,1),y,(1 if side==0 else -1)*r],-1).reshape(-1,3)
def setp(n,V,F,m):
    if n not in parts: parts[n]=mesh(n,V,F,m)
    else: setv(parts[n],V)
def wall(ri,tm,ta):
    ri=ri[:,None]+wob*.03; rm=ri+.10+tm[:,None]+wob*.03; ro=rm+ta+wob*.06; setp('o',shell(ro),grid,outer); setp('e',shell(ri),[f[::-1] for f in grid],endo)
    for sd in(0,1): setp(f'a{sd}',cut(rm,ro,sd,.10),cg,outer); setp(f'b{sd}',cut(ri+.10,rm,sd,.14),cg,media); setp(f'c{sd}',cut(ri,ri+.10,sd,.06),cg,intima)
E_=lambda k,d=99.: EV.get(k,d); W1=1.55; HR=1.55
wide=(lambda t:1.0) if SHOT=='n2' else (lambda t:sm(t,E_('relax')-.15,E_('relax')+1.5))
def geom(t):
    k=wide(t); p=wave(t*HR-(X+L/2)*.012); return W1*(1+.27*k)*(1+(.05+.03*k)*p),(.62-.24*k)*np.ones_like(X)
# lining cells: flat hexagon plates that follow the inner wall; they light up as the blood brushes past
CX,CA=np.meshgrid(np.arange(-12.6,12.7,.92),np.linspace(.10,np.pi-.10,9)); CX=CX.copy(); CX[1::2]+=.46; CX=CX.ravel(); CA=CA.ravel(); NCELL=len(CX)
hx=[(.62*math.cos(a),.27*math.sin(a),0) for a in np.linspace(0,2*math.pi,13)[:-1]]; cv=[(x*.97,y*.97,-.012) for x,y,_ in hx]+[(x*.80,y*.80,.032) for x,y,_ in hx]+[(0,0,.045)]; cf=[(i,(i+1)%12,12+(i+1)%12,12+i) for i in range(12)]+[(12+i,12+(i+1)%12,24) for i in range(12)]
cellm=mat('cell',(.88,.34,.30),.30,.7,emit=.02,ec=(.25,.85,1)); CB_=Batch('cells',cv,cf,NCELL,cellm); nucm=mat('nuc',(.45,.10,.22),.4,.4); nv,nf=ball(12,8,1); NBt=Batch('nuc',nv,nf,NCELL,nucm)
# nitric oxide: one nitrogen (blue) and one oxygen (red)
def pairmesh(c): v,f=ball(12,8,1); return A3(v)*(.115 if c<0 else .105)+A3([c,0,0]),f
NM=mat('N',(.06,.32,1),.22,.9,emit=.9,ec=(.05,.35,1)); OM=mat('O',(1,.10,.05),.22,.9,emit=.75,ec=(1,.12,.05)); NO=170; NB=[Batch('no',*pairmesh(-.072),NO,NM),Batch('no2',*pairmesh(.082),NO,OM)]
nq=A3([(rnd.uniform(-11,11),rnd.choice([rnd.uniform(.10,.75),rnd.uniform(np.pi-.75,np.pi-.10),rnd.uniform(.1,np.pi-.1)]),rnd.random(),rnd.random()) for _ in range(NO)]); na=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NO)])
NC=150; rad=np.array([rnd.uniform(.05,1)**.6 for _ in range(NC)]); th=np.array([rnd.uniform(.15,math.pi-.15) if rnd.random()<.78 else rnd.uniform(-1.0,-.25) for _ in range(NC)]); rx=np.array([[rnd.uniform(0,6.3),rnd.uniform(0,6.3)] for _ in range(NC)]); kk=np.array([rnd.uniform(.72,.98) for _ in range(NC)]); z0=np.array([rnd.uniform(0,L) for _ in range(NC)]); BR=Batch('rb',*disc(24,10),NC,rbc)
def travel(t):
    n=int(t*60); f0=E_('fast',0); return sum((1.6+(3.6 if SHOT=='n2' else 3.6*sm(i/60,f0-.2,f0+.8)))*(.55+.9*float(wave(i/60*HR))) for i in range(n))/60
light((-7,-9,7),950,4,(1,.95,.9)); light((8,-6,-3),340,5,(.75,.85,1)); light((0,-5,9),420,4,(1,.9,.8),(0,0,1)); light((3,7,5),700,3,(.4,.6,1)); BG.inputs['Color'].default_value=(.022,.004,.010,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.5
def pose(t):
    u=t/T; ri,tm=geom(t); wall(ri,tm,.22); D=travel(t); R_=lambda x:np.interp(x,X,ri)
    x=((z0+D*(1.25-.5*rad))%L)-L/2; r=rad*np.maximum(0,R_(x)-.40); BR.set(np.array([E(rx[j,0]+D*.35,rx[j,1]+t*.5,0)*kk[j] for j in range(NC)]),np.stack([x,r*np.sin(th),r*np.cos(th)],-1))
    f=sm(t,E_('feel')-.1,E_('feel')+.5) if SHOT!='n2' else .6; P(cellm)['Emission Strength'].default_value=.02+.30*f*(.75+.25*math.sin(t*9)); q=R_(CX)-.02; Rm=[];Ln=[];Rn=[]
    for c,a,rr in zip(CX,CA,q): e=A3([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,-math.sin(a),-math.cos(a)]]).T; rk=math.sin(t*7+c*1.3)*.05*f; M_=e@E(0,rk,0); Rm.append(M_); Ln.append((c,rr*math.sin(a),rr*math.cos(a))); Rn.append(M_@np.diag([.17,.10,.05]))
    Ln=A3(Ln); CB_.set(A3(Rm),Ln); NBt.set(A3(Rn),Ln+np.einsum('nij,j->ni',A3(Rm),A3([0,0,.035])))
    g=E_('no') if SHOT!='n2' else -3.; age=t-g-nq[:,2]*2.6; per=2.7; ag=np.where(age>0,age%per,0); s=np.clip(ag/per,0,1); on=(age>0)*np.clip(ag/.18,0,1)*np.clip((per-ag)/.35,0,1); rr=R_(nq[:,0])+.02+s*(.10+np.interp(nq[:,0],X,tm)+.05); sgn=np.where(np.cos(nq[:,1])>0,1,-1); yy=np.where(nq[:,3]<.62,-.20-.12*np.sin(ag*3+nq[:,3]*9),0)      # most drift through the cut face of the wall so they can be seen
    a_=np.where(nq[:,3]<.62,np.where(sgn>0,0.02,np.pi-.02),nq[:,1]); L_=np.stack([nq[:,0]+.25*np.sin(ag*2+nq[:,3]*20),rr*np.sin(a_)+yy,rr*np.cos(a_)],-1); M=A3([E(*(na[i]+t*1.2))*max(1e-4,on[i])*1.0 for i in range(NO)]); [b.set(M,L_) for b in NB]
    if SHOT=='n2': aim((-7.4+3.2*u,-8.6+.6*u,1.9-1.2*u),(1.2+1.6*u,.35,0),40)
    else: e=sm(t,E_('feel')-.6,E_('feel')+.8); z=sm(t,E_('relax')-.6,E_('relax')+1.2); aim((-3.4+2.2*u+1.1*e,-12.4+4.2*e-4.2*z,2.2+.5*e-1.6*z),(-1.2+1.6*u+.5*e,.2,.0+1.05*e*(1-z)),46)
    q0=float(np.interp(1.2,X,ri)); mol={f'm{j}':tuple(float(v) for v in L_[j]) for j in range(NO) if .30<nq[j,2]<.46 and nq[j,3]<.62 and np.cos(nq[j,1])>0 and -1.5<nq[j,0]<4.5} if SHOT=='n3' else {}
    return dict(**mol,lining=(0.6,.25,q0),wall=(1.6,-.1,q0+.12+float(tm[0])*.5),wall2=(1.6,-.1,-q0-.12-float(tm[0])*.5),top=(0,0,q0),bot=(0,0,-q0),lum=(0,0,0))
if __name__=='__main__': run(pose)
