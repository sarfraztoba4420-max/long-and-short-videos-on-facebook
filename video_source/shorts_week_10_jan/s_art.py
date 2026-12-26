# cut-open artery, real proportions: 1 unit = 0.76 mm (3 mm heart artery, 0.36 mm wire, 1 mm folded balloon, 8 mm stent with 0.08 mm struts)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); rnd=random.Random(7); rg=np.random.default_rng(7)
BR=SHOT[0]=='b'; L=26.; NT,NZ=48,180; th=np.linspace(0,np.pi,NT+1); zs=np.linspace(-L/2,L/2,NZ+1); TH,ZZ=np.meshgrid(th,zs); CT,ST=np.cos(TH),np.sin(TH)
nz=lambda f:np.array([[noise.noise(Vector(f(a,b))) for a in th] for b in zs]); N1=nz(lambda t,z:(math.cos(t)*2,math.sin(t)*2,z*.8)); N2=nz(lambda t,z:(t*3,z*1.3,3)); N3=nz(lambda t,z:(math.cos(t)*3+5,math.sin(t)*3,z*.5))
adv=mat('adv',(.42,.03,.03),.38,.5,.55,5,col2=(.62,.20,.12),cs=3); med=mat('med',(.62,.11,.10),.42,.35,.5,9,col2=(.74,.20,.17),cs=9,stretch=(1,1,3)); inti=mat('inti',(.88,.42,.38),.28,.6,.25,9); endo=mat('endo',(.60,.11,.10),.26,.7,.22,7,col2=(.70,.18,.15),cs=2.5); core=mat('core',(.95,.68,.16),.42,.35,.8,9,col2=(.99,.86,.48),cs=4,bd=.12); metal=mat('metal',(.80,.82,.86),.20,.3); P(metal)['Metallic'].default_value=1; metal.cycles.emission_sampling='NONE'; P(metal)['Emission Color'].default_value=(.75,.88,1,1); P(metal)['Emission Strength'].default_value=.10
gold=mat('gold',(1,.76,.25),.22,.4); P(gold)['Metallic'].default_value=.9; wirem=mat('wire',(.70,.75,.84),.22,.5,emit=.10,ec=(.6,.8,1)); P(wirem)['Metallic'].default_value=.75; shaft=mat('shaft',(.05,.26,.72),.25,.7,emit=.10,ec=(.1,.4,1)); ball_=mat('bal',(.60,.84,1),.06,1,emit=.05,ec=(.4,.75,1),alpha=.34); clotm=mat('clot',(.17,.006,.010),.34,.55,.9,5,bd=.12,col2=(.40,.05,.04),cs=3.2); medm=mat('drug',(.10,1,.78),.2,.5,emit=2.6,ec=(.06,1,.70)); pltm=mat('plt',(.95,.80,.62),.4,.4,.4,8,emit=.10,ec=(1,.75,.5))
class Sheet:
    def __init__(s,n,a,b,m,flip=False): s.o=mesh(n,[(0,0,0)]*(a*b),[(q:=(i*b+j,i*b+j+1,(i+1)*b+j+1,(i+1)*b+j)) if not flip else (i*b+j,(i+1)*b+j,(i+1)*b+j+1,i*b+j+1) for i in range(a-1) for j in range(b-1)],m)
    def set(s,X): setv(s.o,X.reshape(-1,3))
class Face:      # the two flat cut faces of one wall layer
    def __init__(s,n,m,bulge): s.f=[Sheet(n,NZ+1,5,m) for _ in(0,1)]; s.b=bulge
    def set(s,r0,r1):
        k=np.arange(5)/4
        for f,j,sg in zip(s.f,(0,-1),(1,-1)): a,b=r0[:,j,None],r1[:,j,None]; r=a+(b-a)*k; f.set(np.stack([sg*r,-s.b*np.sin(np.pi*k)*np.minimum(1,np.abs(b-a)*3),np.repeat(zs[:,None],5,1)],-1))
class Wires:      # n lines of K points as round struts in one mesh
    def __init__(s,n,K,m,q=6): s.n,s.K,s.q=n,K,q; s.o=mesh('w',[(0,0,0)]*(n*K*q),[(b+j*q+i,b+j*q+(i+1)%q,b+(j+1)*q+(i+1)%q,b+(j+1)*q+i) for l in range(n) for b in[l*K*q] for j in range(K-1) for i in range(q)],m)
    def set(s,C,r): d=np.gradient(C,axis=1); d/=np.linalg.norm(d,axis=2)[...,None]+1e-9; out=C*np.array([1,1,0]); out/=np.linalg.norm(out,axis=2)[...,None]+1e-9; u=out-d*(out*d).sum(2)[...,None]; u/=np.linalg.norm(u,axis=2)[...,None]+1e-9; v=np.cross(d,u); a=2*np.pi*np.arange(s.q)/s.q; setv(s.o,(C[:,:,None]+r*(np.cos(a)[None,None,:,None]*u[:,:,None]+np.sin(a)[None,None,:,None]*v[:,:,None])).reshape(-1,3))
# ---- wall
Ri=1.98+.03*N1; Rm=(2.16 if BR else 2.36)+.05*N1; Ro=(2.32 if BR else 2.60)+.10*N3; side=np.exp(-((TH-.35)/1.15)**2); G_=np.exp(-np.abs(ZZ/3.4)**2.6); GROW=0. if BR else 1.
PL0=np.clip(G_*(.95+.93*side)*(1+.16*N2)-.02,0,1.86)*GROW; LUM0=np.maximum(.10,Ri+.05-PL0)
ADV,MED,CAP,COR=Face('adv',adv,.10),Face('med',med,.13),Face('cap',inti,.09),Face('core',core,.13); OUTW=Sheet('out',NZ+1,NT+1,adv); INN=Sheet('inn',NZ+1,NT+1,endo,True); ST_=dict(lum=LUM0)
def cyl(R,c): R=np.broadcast_to(np.asarray(R,float).reshape(-1,1),TH.shape); return c*CT+np.sqrt(np.maximum(1e-4,R**2-(c*ST)**2))      # a round tube of radius R whose centre is c off the artery centre
def wall(Rs=None,c=0.,sten=0.):
    e=sten*G_*(.08+.30*side); lum=LUM0 if Rs is None else np.maximum(LUM0,cyl(Rs+.07,c)); mi=Ri+.09+e; cap=np.minimum(mi,lum+.13); ADV.set(Rm+e,Ro+e*.9); MED.set(mi,Rm+e); CAP.set(np.minimum(lum,cap),cap); COR.set(cap,mi); OUTW.set(np.stack([(Ro+e*.9)*CT,(Ro+e*.9)*ST,ZZ],-1)); INN.set(np.stack([lum*CT,lum*ST,ZZ],-1)); ST_['lum']=lum
def lumr(t,z): i=np.clip((z+L/2)/L*NZ,0,NZ-1e-6); a=i.astype(int); f=i-a; b=np.clip(np.abs(((t+np.pi)%(2*np.pi))-np.pi)/np.pi*NT,0,NT-1e-6); c=b.astype(int); g=b-c; q=ST_['lum']; return (q[a,c]*(1-f)+q[a+1,c]*f)*(1-g)+(q[a,c+1]*(1-f)+q[a+1,c+1]*f)*g
# ---- blood cells, spaced evenly in the open volume so they speed up in a narrow part
NC=230; V_,F_=disc(22,10,.34); CELL=Batch('rbc',V_,F_,NC,rbc); cs,cq=rg.random(NC),rg.random(NC)**.5; ct=np.where(rg.random(NC)<.80,rg.uniform(.10,np.pi-.10,NC),rg.uniform(-1.3,-.15,NC)); ct=np.where((ct<0)&(rg.random(NC)<.5),-np.pi-ct,ct); ce=rg.uniform(0,6.28,(NC,3)); cw=rg.uniform(-1.6,1.6,(NC,3)); csz=rg.uniform(.78,1.05,NC); cr=rg.random(NC)
def rot(e): ca,sa,cb,sb=np.cos(e[:,0]),np.sin(e[:,0]),np.cos(e[:,1]),np.sin(e[:,1]); R=np.zeros((len(e),3,3)); R[:,0,0]=cb; R[:,0,2]=sb; R[:,1,0]=sa*sb; R[:,1,1]=ca; R[:,1,2]=-sa*cb; R[:,2,0]=-ca*sb; R[:,2,1]=sa; R[:,2,2]=ca*cb; return R
def blood(q,t,keep=lambda z:1.,shape=None):      # q = volume moved so far (1 = one full length)
    A=(ST_['lum']**2).mean(1); V=np.concatenate([[0],np.cumsum((A[1:]+A[:-1])/2)]); V/=V[-1]; z=-np.interp((cs+q)%1,V,zs); z=np.interp((1-cs-q)%1,V,zs); lr=np.maximum(0,lumr(ct,z)-.30); r=cq*lr; X=np.stack([r*np.cos(ct),r*np.sin(ct),z],1); k=csz*np.clip((L/2-np.abs(z))/1.2,0,1)*np.asarray(keep(z)); X,k=(X,k) if shape is None else shape(X,k); CELL.set(rot(ce+cw*t)*np.maximum(1e-4,k)[:,None,None],X)
# ---- wire, balloon, stent
CX=lambda z:-.47*np.exp(-np.abs(np.asarray(z,float)/3.4)**2.6)*GROW; WI=Tube('wire',90,wirem,10); WT_=Tube('tip',14,gold,10)
def wire(tip,sh=1.,wob=0.,top=L/2+2):
    if tip>top-.5: WI.set([(0,0,40+i) for i in range(90)],.01); WT_.set([(0,0,40+i) for i in range(14)],.01); return
    z=np.linspace(top,tip,90); s=z-tip; b=np.exp(-s/1.0)*.42; C=np.stack([CX(z)*sh+b*math.cos(wob)+.05*np.sin(z*.9),.18+b*math.sin(wob)*.5,z],1); k=np.linspace(0,76,90); WI.set(np.stack([np.interp(k,np.arange(90),C[:,j]) for j in range(3)],1),.165); WT_.set(C[-14:],np.linspace(.180,.13,14))
NR,CR=10,7; K=CR*8+1; za=np.arange(K)/(K-1); sg_=np.where(np.arange(NR)%2,-1,1); zr=(np.arange(NR)-(NR-1)/2)*1.10; RT_=np.repeat(2*np.pi*za[None],NR,0); RZ=zr[:,None]+.44*sg_[:,None]*np.cos(CR*RT_); RINGS=Wires(NR,K,metal); LK=[(i,j) for i in range(NR-1) for j in(0,2,5)]; LINKS=Wires(len(LK),4,metal); SHL=NR*1.1/2
def stent(ez,c,dz=0,r=.052,free=False):      # ez(z) = opening 0..1 along the stent
    def pos(T,Z): e=ez(Z); R=.60+(1.93-.60)*e; x=np.stack([R*np.cos(T),R*np.sin(T),Z+dz],-1); x[...,0]+=(CX(Z+dz) if not free else 0)*(1-e)*c; x[...,1]+=.18*(1-e); return x
    RINGS.set(pos(RT_,RZ),r); lt=np.array([[2*np.pi/CR*(j+i+(0 if i%2==0 else .5))]*4 for i,j in LK]); lz=np.array([np.linspace(zr[i]+.43,zr[i+1]-.43,4) for i,j in LK]); LINKS.set(pos(lt,lz),r*.95); return pos
BA=Sheet('bal',61,41,ball_); SH=Tube('sh',70,shaft,14); MK=[Tube('mk',4,gold,14) for _ in(0,1)]
def balloon(ez,c,dz,on=1.,tip=-7.3):
    z=np.linspace(-6.9,6.9,61); e=ez(z); tp=np.clip((6.9-np.abs(z))/1.35,0,1); tp=np.sin(tp*np.pi/2)**.8; R=(.38+(1.93-.12-.38)*e)*tp+.02; a=np.linspace(0,2*np.pi,41); fold=1+(.13*np.sin(3*a+1.0)[None])*(1-e)[:,None]*tp[:,None]; X=np.stack([R[:,None]*fold*np.cos(a)[None]+(CX(z+dz)*(1-e)*c)[:,None],R[:,None]*fold*np.sin(a)[None]+.18*(1-e)[:,None],np.repeat((z+dz)[:,None],41,1)],-1); BA.set(X if on>0 else X*0+A3([0,0,60]))
    zc=np.linspace(max(L/2+2,dz+8),tip+dz,70); ec=ez(zc-dz)*(np.abs(zc-dz)<7); C=np.stack([CX(zc)*c*(1-ec),.18*np.ones(70)*(1-ec),zc],1); SH.set(C,np.interp(zc-dz,[tip,tip+1.4,tip+1.6,40],[.19,.26,.27,.27])); [m.set([(float(CX(q+dz))*c*(1-float(ez(A3([q]))[0])),.18*(1-float(ez(A3([q]))[0])),q+dz+o) for o in(-.22,-.07,.07,.22)],.31) for m,q in zip(MK,(-5.3,5.3))]
def hide(*o):
    for x in o:
        for y in(x if isinstance(x,(list,tuple)) else [x]): (y.o if hasattr(y,'o') else y).hide_render=True
KEYL=light((-7,-9,8),1000,4,(1,.95,.90)); FILL=light((8,-6,-3),420,5,(.70,.82,1)); RIM_=light((4,7,4),900,3,(.35,.58,1)); FRO=light((0,-6,0),110,2.4,(1,.85,.76)); LOW=light((-5,-5,-9),260,4,(1,.55,.45))
sc.cycles.max_bounces=3; sc.cycles.transparent_max_bounces=10; BG.inputs['Color'].default_value=(.004,.014,.032,1)
def shot(a0,a1,z0,z1,d0,d1,u,x=0.,roll=0.,l=50): a=math.radians(a0+(a1-a0)*u); d=d0+(d1-d0)*u; z=z0+(z1-z0)*u; aim((x+d*math.sin(a),-d*math.cos(a),z+1.0),(x,.2,z),l); co.rotation_euler.rotate_axis('Z',math.radians(roll))
pulse=lambda t,b=70:wave(t*b/60)
_fl={}
def flow(f):      # volume moved up to time t for a speed function f(t)
    k=id(f)
    if k not in _fl: _fl[k]=np.concatenate([[0],np.cumsum([f(i/240)/240 for i in range(int(T*240)+480)])])
    return lambda t:_fl[k][int(max(0,t)*240)]
exec(open(HERE+('p_clot.py' if BR else 'p_stent.py')).read())
run(pose)
