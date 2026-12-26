# one heart artery, cut open, at any age (made from wk3/s_art.py; shown lying down with roll 90: right = +z, down = +x). EV mode: age ([[time, age], ...]) | probe (tiny ultrasound probe) | heal (plaque shrinks a little, cap gets thicker); cam keys = [time, tilt, distance, sideways, target, lens]
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); rnd=random.Random(7); rg=np.random.default_rng(7)
BR=False; L=30.; NT,NZ=48,180; th=np.linspace(0,np.pi,NT+1); zs=np.linspace(-L/2,L/2,NZ+1); TH,ZZ=np.meshgrid(th,zs); CT,ST=np.cos(TH),np.sin(TH)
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
KEYL=light((-7,-9,8),1000,4,(1,.95,.90)); FILL=light((8,-6,-3),420,5,(.70,.82,1)); RIM_=light((4,7,4),900,3,(.35,.58,1)); FRO=light((0,-6,0),110,2.4,(1,.85,.76)); LOW=light((-5,-5,-9),260,4,(1,.55,.45))
sc.cycles.max_bounces=3; sc.cycles.transparent_max_bounces=10; BG.inputs['Color'].default_value=(.004,.014,.032,1)
def shot(a0,a1,z0,z1,d0,d1,u,x=0.,roll=0.,l=50): a=math.radians(a0+(a1-a0)*u); d=d0+(d1-d0)*u; z=z0+(z1-z0)*u; aim((x+d*math.sin(a),-d*math.cos(a),z+1.0),(x,.2,z),l); co.rotation_euler.rotate_axis('Z',math.radians(roll))
pulse=lambda t,b=70:wave(t*b/60)
_fl={}
def flow(f):      # volume moved up to time t for a speed function f(t)
    k=id(f)
    if k not in _fl: _fl[k]=np.concatenate([[0],np.cumsum([f(i/240)/240 for i in range(int(T*240)+480)])])
    return lambda t:_fl[k][int(max(0,t)*240)]

exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); MD=EV.get('mode','age'); AGL=[20,30,40,50,60]; ip=lambda A,v:float(np.interp(A,AGL,v))
WF=float(EV.get('width',3.7)); SA=np.exp(-((TH-.22)/.98)**2); SB=np.exp(-((TH-np.pi+.15)/.80)**2)*np.exp(-((ZZ+2.6)/2.5)**2); GZ=np.exp(-np.abs(ZZ/WF)**2.5); LU=1+.17*N2
# colour of the lining: fatty streaks and the yellow shine of plaque, painted per point
def paint(m,name,col,f=1.):
    nt=m.node_tree; I=P(m)['Base Color']; at_=nt.nodes.new('ShaderNodeAttribute'); at_.attribute_name=name; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; l=I.links
    if l: nt.links.new(l[0].from_socket,mx.inputs['A'])
    else: mx.inputs['A'].default_value=I.default_value
    mx.inputs['B'].default_value=(*col,1); nt.links.new(at_.outputs['Fac'],mx.inputs['Factor']); nt.links.new(mx.outputs['Result'],I)
paint(endo,'f',(.97,.68,.20)); paint(inti,'f',(.98,.80,.52))
at=INN.o.data.attributes.new('f','FLOAT','POINT'); STRK=np.clip((np.array([[noise.noise(Vector((a*5.2,b*.42,9.)))+.45*noise.noise(Vector((a*11.,b*.9,4.))) for a in th] for b in zs])-.02)/.20,0,1)
cam_=mat('calc',(.97,.95,.90),.5,.25,.6,9,bd=.05,emit=.10,ec=(1,.97,.9)); cv,cf=ball(12,8,1); cv=A3([A3(v)*(1+.42*noise.noise(Vector(v)*1.7)) for v in cv]); NK=44; CA=Batch('calc',cv,cf,NK,cam_); r3=np.random.default_rng(3); cz=r3.normal(0,1.75,NK); cz=np.clip(cz,-3.3,3.3); cfr=r3.uniform(.22,.80,NK); cs_=r3.uniform(.10,.27,NK); ce_=r3.uniform(0,6.28,(NK,3)); cor=np.argsort(np.argsort(r3.random(NK)))/NK; cey=np.where(r3.random(NK)<.72,-.02,.30)
def ageing(A,pul=0.,shr=1.,capx=0.,scare=0.):      # draws the wall at age A; pul 0..1 = pulse wave now; shr = share of the plaque that is left; capx = extra cap
    p=ip(A,[.05,.36,.90,1.36,1.92])*shr; rem=ip(A,[0,.27,.66,.74,.76]); cp=ip(A,[.07,.075,.13,.15,.15])+capx; k=1+pul*ip(A,[.060,.052,.040,.026,.014]); pl=GZ*(SA*p+SB*p*.42)*LU; out=GZ*(SA*rem+SB*rem*.36); lum=np.maximum(.16,Ri+.05+out-pl); mi=Ri+.09+out; th_=ip(A,[0,.01,.03,.06,.09]); c_=np.minimum(mi,lum+cp); rm=Rm+out+th_; ro=Ro+out*.95+th_
    ADV.set(rm*k,ro*k); MED.set(mi*k,rm*k); CAP.set(np.minimum(lum,c_)*k,c_*k); COR.set(c_*k,mi*k); OUTW.set(np.stack([ro*k*CT,ro*k*ST,ZZ],-1)); INN.set(np.stack([lum*k*CT,lum*k*ST,ZZ],-1)); ST_['lum']=lum*k; f=np.clip(STRK*np.clip(GZ*SA*1.5,0,1)*ip(A,[.62,.85,.55,.35,.30])+np.clip(pl*.62,0,.62),0,.92); at.data.foreach_set('value',f.ravel().astype(np.float32)); INN.o.data.update_tag()
    i=np.clip(((cz+L/2)/L*NZ).round().astype(int),0,NZ); a_,b_=c_[i,0]*k,mi[i,0]*k; g=ip(A,[0,0,.10,.55,1.]); s_=cs_*np.clip((g-cor)/.12,0,1)*np.clip((b_-a_)/.45,0,1)*shr; r=a_+(b_-a_)*cfr; CA.set(rot(ce_)*np.maximum(1e-4,s_)[:,None,None],np.stack([r,cey*.3-.05,cz],1)); return dict(cap=(float(c_[NZ//2,0]*k-cp*.5),-.12,0),core=(float((c_[NZ//2,0]+mi[NZ//2,0])/2*k),-.12,0),lum=(0,0,0),wallo=(float(ro[NZ//2,0]*k),-.1,0),top=(-float(ro[NZ//2,-1]*k),-.1,0),plq=(float(lum[NZ//2,0]*k),-.1,0),ca=(float(r[int(np.argmin(cor))]),-.1,float(cz[int(np.argmin(cor))])))
def ageat(t):
    K=EV['ages']; A=K[0][1]
    for a,v in K[1:]: A+=(v-A)*sm(t,a-.10,a+.32)
    return A
for l_ in(KEYL,FILL,RIM_,FRO,LOW): l_.data.energy*=1.05
if MD=='probe':
    shf=mat('shf',(.03,.10,.26),.22,.8,emit=.06,ec=(.1,.4,1)); hd=mat('hd',(.80,.84,.90),.2,.6,emit=.25,ec=(.4,.8,1)); PS=Tube('ps',60,shf,18); PH=Tube('ph',12,hd,18); PT=Tube('pt',12,shf,18); FAN=[]
    for j in range(9): m=mat('fan%d'%j,(.3,.85,1),1,0,emit=(2.6 if j==0 else 1.25)*(1-j/9.5)**1.4,ec=(.25,.80,1),alpha=(.85 if j==0 else .50)*(1-j/9.5)**1.0); m.cycles.emission_sampling='NONE'; FAN.append(mesh('fan',[(0,0,0)]*18,[(i,i+1,i+10,i+9) for i in range(8)],m,False))
    LIN=[Tube('lin%d'%j,40,mat('lin%d'%j,(.4,.95,1),.5,0,emit=3.2*(1-j/3.),ec=(.3,.9,1),alpha=.8-.25*j),6) for j in range(3)]; PX,PY=.05,.55
QF=flow(lambda t:EV.get('spd',.075)*(.5+1.0*pulse(t,EV.get('bpm',72))))
if MD=='heal': capg=inti
def pose(t):
    A=ageat(t); r=ageing(A,pulse(t,EV.get('bpm',72)),1-.17*sm(t,EV.get('shrink',99)-.1,EV.get('shrink',99)+1.5),.17*sm(t,EV.get('cap',99)-.1,EV.get('cap',99)+1.5))
    if MD=='heal': g=sm(t,EV['cap']-.1,EV['cap']+.4)*(1-.55*sm(t,EV['cap']+1.6,EV['cap']+2.6)); emi(inti,(.25,1,.62),.55*g*(1+.15*math.sin(t*5)))
    keep=(lambda z:1.) if MD!='probe' else (lambda z:(cr<.34)*1.); blood(-QF(t),t,keep)
    if MD=='probe':
        zp=float(np.interp(t,EV['zt'],EV['zv'])); z=np.linspace(-L/2-2,zp-.55,60); w_=lambda q:np.stack([PX+.05*np.sin(q*.6),PY+.04*np.cos(q*.5),q],1); PS.set(w_(z),.50); PH.set(w_(np.linspace(zp-.55,zp+.55,12)),.47); PT.set(w_(np.linspace(zp+.55,zp+2.0,12)),np.linspace(.46,.10,12)); an=t*2*math.pi*EV.get('rps',1.5)
        for j,o in enumerate(FAN):
            a0=an-j*.16; a_=np.linspace(a0-.17,a0,9); vis=np.clip(np.sin(a_)*4+.4,0,1); R=lumr(a_,np.full(9,zp))+.42; X=np.stack([R*np.cos(a_),R*np.sin(a_),np.full(9,zp)],1); C=np.repeat(A3([[PX,PY,zp]]),9,0); X=C+(X-C)*vis[:,None]; setv(o,np.concatenate([C,X]))
        for j,o in enumerate(LIN): a_=np.linspace(.02,np.pi-.02,40); off=.10+.10*j; R=lumr(a_,np.full(40,zp))-.02; o.set(np.stack([R*np.cos(a_),R*np.sin(a_)-.02,np.full(40,zp-off)],1),.030)
        r|=dict(probe=(PX,PY-.5,zp),hit=(float(lumr(A3([0.]),A3([zp]))[0]),-.1,zp))
    keys([(a,b_,c_,d,tuple(g_),h) for a,b_,c_,d,g_,h in EV['cam']],t); return r
run(pose)
