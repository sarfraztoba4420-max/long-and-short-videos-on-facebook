# the way in: a thin tube through the real vessels of the see-through man. shots a3 a4 b3 b4 c3b c5 d3 d4 d11 e5 e7
_s=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_body.py').read().replace('scratchpad/wk2/base.py','scratchpad/wk3/base.py'); _s=_s[:_s.index('CAMS=dict(')]; exec(_s)
def only(**k):
    for o,_,_ in SK_:
        for n,v in k.items():
            if o.name.split('.')[0]==n: o.hide_render=not v
place(0,0,0,0); G0=rig(0,0.); OF=A3([0,OY,-lbs(SOLE[0],SOLE[1],G0)[:,2].min()]); studio(0)
def tk(P_): return (A3(P_,float)+OF)*K      # trunk points
def ar(P_,s): V=A3(P_,float); W=warm(V,s,ss(np.abs(V[:,0]),11,17)); return (lbs(V,[(b,W[:,b][:,None]) for b in range(13)],G0)+OF)*K
def lg_(P_,s): V=A3(P_,float); W=wleg(V,s,(84,74),(47,37.5),(9,4)); return (lbs(V,[(b,W[:,b][:,None]) for b in range(13)],G0)+OF)*K
def still(beat,breath=0.):
    for n in(HI,CI,LI):
        o,V,_=SK_[n]; V=(HC+(V-HC)*(1-.085*beat)) if n!=LI else V*A3([1+.05*breath,1+.05*breath,1])+A3([0,.4*breath,-.6*breath]); setv(o,(V+OF)*K)
mr=lambda q:[(-a,b,c) for a,b,c in q]
AORT=[(.6,-12.4,97.6),(.6,-12.6,102),(1.1,-10.9,107.5),(.8,-9.3,113.2),(1.0,-8.0,118.7),(1.6,-6.1,124.4),(2.2,-6.6,130.1),(2.3,-7.3,131.3),(2.0,-8.6,132.2)]; ARCH=[(1.3,-10.2,132.5),(.7,-11.6,131.9),(.35,-12.6,130.6),(.5,-12.9,128.6),(.7,-12.6,126.3)]
RILI=[(-4.75,-15.4,82.9),(-4.7,-13.9,84.4),(-4.8,-11.4,85.9),(-4.7,-10.7,87.4),(-4.6,-10.7,88.9),(-4.2,-11.2,90.4),(-3.4,-11.5,91.8),(-2.4,-12.05,93.2),(-1.1,-12.3,94.7),(0,-12.25,95.8)]; RFA=[(-6.9,-13.9,71),(-6.4,-15.2,77.5),(-5.6,-15.6,80.6)]
LCC=[(1.85,-9.5,132.7),(1.8,-10.0,133.6),(1.4,-10.1,134.6),(1.5,-10.3,135.5),(1.9,-10.7,136.8),(1.95,-10.9,138.2),(2.2,-10.75,140.3),(2.45,-10.35,142.4),(2.75,-9.75,145),(2.78,-9.35,148),(2.6,-9.35,150.5),(2.3,-9.65,151.5),(1.5,-10.35,152),(1.06,-10.75,152.7),(1.0,-11.35,153.35),(.95,-12.1,153.42),(.95,-12.58,153.85),(1.05,-12.32,154.35),(1.2,-11.65,154.95),(2.0,-11.9,155.05),(2.9,-11.9,155.25),(3.7,-11.6,155.6)]
RVEI=[(-6.9,-12.4,69),(-6.0,-13.8,76),(-4.9,-14.6,81.5),(-4.4,-13.6,85),(-4.1,-12.0,88),(-3.2,-11.0,91.5),(-1.9,-11.4,95),(-1.1,-12.0,97.5),(-1.2,-12.7,100.3),(-1.3,-12.6,104.2),(-1.0,-11.6,108.1),(-1.5,-11.4,112),(-1.5,-11.5,115.8),(-1.6,-11.5,120),(-1.7,-12.0,122.6),(-.6,-13.4,123.2)]
ARM=mr([(25.2,-13.0,86),(23.4,-11.4,96),(20.8,-9.2,104.5),(19.4,-8.6,110),(18.0,-8.4,119),(15.8,-8.6,127.5),(12.5,-9.6,132.5),(8.5,-10.1,134.6)]); RSUB=[(-5.8,-9.95,135.9),(-3.6,-9.95,135.9),(-1.7,-10.6,134.9),(-.5,-11.2,133.4),(.2,-12.1,131.9),(.45,-12.9,129.4),(.75,-12.6,126.8),(1.6,-12.9,125.9),(2.9,-13.9,125.3),(4.0,-14.9,124.2)]
class Path:
    def __init__(s,X,n=700): s.C=spline(X,n); s.l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(s.C,axis=0),axis=1))]); s.L=s.l[-1]
    def at(s,d): return A3([np.interp(np.clip(d,0,s.L),s.l,s.C[:,j]) for j in range(3)]).T
    def near(s,P_): return s.l[np.argmin(np.linalg.norm(s.C-P_,axis=1))]
catm=mat('cath',(.55,.95,1),.25,.6,emit=2.4,ec=(.35,.90,1)); tipm=mat('tipm',(1,1,1),.2,.5,emit=6,ec=(.85,1,1)); haloM=glass('halo',(.35,.90,1),1.3,.55,.02); CT_=Tube('cath',150,catm,10); TB=mesh('tipb',*ball(16,12,1),tipm); HAL=mesh('halo',*ball(20,14,1),haloM); BVs=A3(ball(16,12,1)[0]); HVs=A3(ball(20,14,1)[0]); ring_=[Tube('ring',49,mat(f'ring{i}',(1,.9,.3),.4,0,emit=3,ec=(1,.80,.15),alpha=.9),6) for i in(0,1)]
def tube_(P_,d,r=.0024,d0=0.,tip=1.): CT_.set(P_.at(np.linspace(d0,max(d0+.002,d),150)),r); X=P_.at(d); setv(TB.data and TB,BVs*r*1.7*tip+X); setv(HAL,HVs*r*5.0*tip+X); return X
def mark(X,t,on,no=(0,-1,0),r0=.016):      # two rings that pulse outwards at the way in
    q=np.array(Vector(no).to_track_quat('Z','Y').to_matrix()); a=np.linspace(0,2*np.pi,49)
    for i,g in enumerate(ring_): f=(t*1.1+i*.5)%1; r=r0*(.35+1.1*f); C=np.stack([r*np.cos(a),r*np.sin(a),0*a],1)@q.T+X; g.set(C if on>0 else C+A3([0,0,50]),max(1e-5,.0011*(1-f)*on))
def nomark(): [g.set(np.zeros((49,3))+A3([0,0,50])+np.linspace(0,1,49)[:,None],1e-5) for g in ring_]
def notube(): CT_.set(np.zeros((150,3))+A3([0,0,60])+np.linspace(0,1,150)[:,None],1e-5); setv(TB,BVs*1e-5+A3([0,0,60])); setv(HAL,HVs*1e-5+A3([0,0,60]))
only(muscles=False,tendon=False,gut=False,liver=False,hippocampus=False); P(art)['Alpha'].default_value=.42; P(vein)['Alpha'].default_value=.42; P(shm)['Alpha'].default_value=.66; P(hem)['Alpha'].default_value=.5; P(shm)['Base Color'].default_value=(.02,.10,.26,1); P(shm)['Emission Color'].default_value=(.03,.16,.42,1); P(shm)['Emission Strength'].default_value=.35; [setattr(o,'hide_render',True) for o in sc.collection.objects if o.name.split('.')[0] in('floor','bars','rail')]; BG.inputs['Color'].default_value=(.004,.016,.040,1); nomark(); notube(); MB=lambda t,b=72:wave(t*b/60); sc.cycles.transparent_max_bounces=16
lerp=lambda a,b,u:A3(a,float)*(1-u)+A3(b,float)*u; keyf=lambda t,ks,vs:A3([np.interp(t,ks,[A3(v,float).ravel()[j] for v in vs]) for j in range(len(A3(vs[0],float).ravel()))])
def cam_(az,r,dz,tg,l=50): q=math.radians(az); aim((tg[0]+r*math.sin(q),tg[1]-r*math.cos(q),tg[2]+dz),tg,l)
def smooth(f,t,w=.22): return sum(f(max(0,min(T,t+k*w/3)))*g for k,g in zip((-3,-2,-1,0,1,2,3),(1,2,3,4,3,2,1)))/16
TK=lambda **k:{a:tuple(tk(v)) for a,v in k.items()}
heartP=tk((1.6,-15.6,123.6))
if SHOT in('a3','a4'): only(shorts=False,hem=False) if SHOT=='a3' else None; P(heartm)['Alpha'].default_value=.50; PA=Path(np.vstack([ar([(-33.0,-27.0,76.0),(-28.6,-19.0,80.6)]+ARM,1),tk(RSUB)])); WR=PA.near(ar([(-25.2,-13.0,86)],1)[0])
if SHOT in('b3','b4','d4'): P(heartm)['Alpha'].default_value=.6; PA=Path(np.vstack([lg_(RFA,1),tk(RILI+AORT+(LCC if SHOT!='d4' else ARCH))]))
if SHOT in('c5','e7'): PA=Path(np.vstack([lg_(RVEI[:2],1),tk(RVEI[2:])])); P(vein)['Emission Color'].default_value=(.15,.45,1,1)
if SHOT=='d4':      # the folded valve rides near the tip
    vm=mat('vf',(.92,.94,1),.25,.4,emit=1.0,ec=(.9,.95,1)); VR=[Tube('vf',25,vm,6) for _ in range(6)]
if SHOT=='e7': cm=mat('caps',(.90,.93,1),.2,.6,emit=.8,ec=(.8,.9,1)); CAPS=Tube('cap',12,cm,14)
if SHOT=='e10b':      # heart check: recording pads on the chest at the usual places (V1 to V6), wires, a scan line over the beating heart
    only(brain=False,lungs=False); P(thor)['Alpha'].default_value=.30; P(heartm)['Alpha'].default_value=.95; from mathutils.bvhtree import BVHTree; sk_=[q for q in SK_ if q[0].name.split('.')[0]=='skin'][0]; BT=BVHTree.FromPolygons(sk_[1].tolist(),[tuple(f.vertices) for f in sk_[0].data.polygons])
    def onskin(a,z):      # first point of the chest wall seen from outside, a = degrees from straight ahead towards the left side
        d=Vector((math.sin(math.radians(a)),-math.cos(math.radians(a)),0)); o_=Vector((0,-8.5,z)); h=BT.ray_cast(o_+d*40,-d); return A3(h[0]),A3(h[1])
    PADS=[onskin(a,z) for a,z in((-13,121.6),(13,121.6),(27,119.6),(40,117.6),(58,117.4),(78,117.2))]; print('pads',[tuple(q[0].round(1)) for q in PADS]); pm_=mat('pad',(.93,.95,.98),.45,.3,emit=.25); sm_=mat('snap',(.85,.87,.90),.2,.6); P(sm_)['Metallic'].default_value=1.; wc=[mat(f'wc{i}',c,.4,.5,emit=.35) for i,c in enumerate(((.9,.12,.10),(.95,.78,.10),(.15,.75,.25),(.12,.35,.95),(.95,.45,.08),(.60,.20,.80)))]; PO=[]
    for i,(c,n) in enumerate(PADS):
        n=n if n@(c-A3([0,-8.5,c[2]]))>0 else -n; e1=np.cross((0,0,1),n); e1/=np.linalg.norm(e1); R_=np.stack([e1,np.cross(n,e1),n],1); q=np.linspace(0,2*np.pi,33)[:-1]; dv=np.concatenate([np.stack([r*np.cos(q),r*np.sin(q),0*q+h],1) for r,h in((.02,.34),(1.05,.34),(1.18,.26),(1.2,0))]); df=[(j*32+k_,j*32+(k_+1)%32,(j+1)*32+(k_+1)%32,(j+1)*32+k_) for j in range(3) for k_ in range(32)]; b_,f_=ball(14,8,.42); wt=Tube('wr',46,wc[i],8); PO.append((mesh('pd',dv,df,pm_),A3(dv),mesh('sn',b_,f_,sm_),A3(b_)*A3([1,1,.7])+A3([0,0,.45]),R_,c+n*.10,wt,spline([c+n*.75,c+n*2.2+A3([.8,0,-.8]),c+n*3.2+A3([2.2+.2*i,-1.0,-5.0]),A3([8.5+.35*i,-24.5+.3*i,105.]),A3([12.5+.5*i,-27.,92.]),A3([15.+.6*i,-28.,78.])],46)))
    scm=mat('scan',(.4,1,.75),.4,0,emit=4.0,ec=(.25,1,.62),alpha=.9); SCN=Tube('scan',121,scm,7)
if SHOT=='e5':
    only(brain=False); P(heartm)['Alpha'].default_value=.34; boxm=mat('box',(.80,.84,.90),.22,.6,emit=.18,ec=(.7,.85,1)); P(boxm)['Metallic'].default_value=.8; hdr=mat('hdr',(.35,.65,1),.1,.9,emit=.35,ec=(.3,.7,1),alpha=.75); a=np.linspace(0,2*np.pi,40,endpoint=False); sq_=lambda e:np.sign(e)*np.abs(e)**.62
    ol=np.stack([2.45*sq_(np.cos(a)),0*a,2.25*sq_(np.sin(a))],1); th_=[(-.55,.80),(-.42,.95),(-.2,1),(.2,1),(.42,.95),(.55,.80)]; BXV=np.concatenate([ol*A3([k,0,k])+A3([0,y,0]) for y,k in th_]+[A3([[0,-.55,0],[0,.55,0]])]); n=40; m=len(th_); BXF=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[(m*n,(j+1)%n,j) for j in range(n)]+[(m*n+1,(m-1)*n+j,(m-1)*n+(j+1)%n) for j in range(n)]
    BC=A3([9.4,-15.9,128.2]); BX=mesh('box',(BXV*A3([1,.75,1])+BC+OF)*K,BXF,boxm); HD=mesh('hdr',(BXV*A3([.80,.62,.30])+BC+A3([-.1,0,2.35])+OF)*K,BXF,hdr); lm=mat('lead',(1,.86,.35),.25,.6,emit=1.5,ec=(1,.75,.20)); base_=[(8.0,-15.7,130.8),(7.2,-14.6,133.2),(5.6,-12.2,134.6),(2.8,-12.1,134.0),(.2,-12.3,132.8),(-1.35,-11.8,131.0),(-1.75,-11.3,128.8)]; L1=Path(tk(base_+[(-1.9,-12.2,126.0),(-.9,-13.6,123.4),(1.0,-15.0,121.0),(3.0,-15.8,119.9)])); L2=Path(tk([(8.4,-15.7,130.9),(7.5,-14.5,133.5),(5.7,-12.0,134.9),(2.9,-11.9,134.3),(.2,-12.1,133.1),(-1.55,-11.6,131.1),(-2.0,-11.4,128.6),(-2.1,-12.6,126.6),(-1.2,-13.9,126.6)])); LT=[Tube('l',90,lm,10) for _ in(0,1)]; LE=[mesh('le',*ball(14,10,1),mat('le',(1,1,.8),.2,.5,emit=5,ec=(1,.85,.4))) for _ in(0,1)]; EV14=A3(ball(14,10,1)[0])
if SHOT=='d3':
    only(brain=False,lungs=False); P(thor)['Alpha'].default_value=.80; cutm=mat('cut',(1,.15,.05),.4,0,emit=5,ec=(1,.12,.03)); CUTL=[Tube('cut',40,cutm,8) for _ in(0,1)]; gapm=mat('gap',(.42,.01,.01),.35,.3,emit=.55,ec=(1,.06,.03)); GAP=mesh('gap',np.zeros((120,3)),[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(39) for j in(0,1)],gapm); TI=[n for n,q in enumerate(SK_) if q[0].name.split('.')[0]=='ribs'][0]
    o_,V,W_=SK_[TI]; F_=[tuple(p.vertices) for p in o_.data.polygons]; keep=[f for f in F_ if not(min(V[i,0] for i in f)<0<=max(V[i,0] for i in f) and V[f[0],1]<-9)]; print('breastbone faces removed',len(F_)-len(keep)); n_=mesh('ribs2',(V+OF)*K,keep,o_.data.materials[0]); RB0,RB1=o_,n_; SK_[TI]=(n_,V,W_)
if SHOT=='d11':
    only(brain=False); P(thor)['Alpha'].default_value=.30; stm=mat('st',(.78,.80,.84),.18,.6); P(stm)['Metallic'].default_value=1; dia=mat('dia',(.12,.13,.16),.35,.5); tubm=mat('tub',(.05,.20,.42),.35,.6); prof=[(0,-1.05),(.55,-1.05),(.6,-.85),(.5,-.55),(1.3,-.45),(2.0,-.38),(2.15,-.2),(2.1,0),(1.7,.05),(0,.06)]; n=48; aa=2*np.pi*np.arange(n)/n; STV=A3([(r*math.cos(a),y,r*math.sin(a)) for r,y in prof for a in aa]); STF=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; STO=mesh('st',STV,STF,stm); RB=Tube('rub',60,tubm,12); wvm=[mat(f'w{i}',(1,.35,.25),.4,0,emit=2.5,ec=(1,.25,.12),alpha=.6) for i in range(3)]; WV=[Tube('wv',49,m,6) for m in wvm]
if SHOT=='c3b':
    only(brain=False,ribs=False); P(lungm)['Alpha'].default_value=.30; g=np.random.default_rng(4); LV=(LUV+0); PT=[(1.7,-15.2,125.8),(1.9,-14.4,128.4),(2.1,-12.2,129.9)]; RT=[]
    for sd,hil in((1,[(4.2,-10.3,130.2),(6.0,-9.6,129.2)]),(-1,[(-1.6,-10.2,129.4),(-5.2,-9.4,128.4)])):
        Lz=LV[LV[:,0]*sd>3.0]
        for k_ in range(15): e=Lz[g.integers(len(Lz))]; h=A3(hil[-1]); e=h+(e-h)*g.uniform(.62,.90); m1=h+(e-h)*.45+g.normal(0,.7,3); RT.append(Path(tk(PT+hil+[tuple(m1),tuple(e)]),160))
    cellm=mat('lc',(.95,.05,.04),.25,.6,emit=1.2,ec=(1,.12,.06)); NB=520; LB_=Batch('lc',*disc(12,6,.0062),NB,cellm); bi=g.integers(0,len(RT),NB); bp=g.random(NB); be=g.uniform(0,6.28,(NB,3)); bj=g.normal(0,.0035,(NB,3)); bR=np.linalg.qr(g.normal(size=(NB,3,3)))[0]; vesm=mat('pvs',(.75,.10,.16),.3,.5,emit=.5,ec=(1,.15,.12),alpha=.55); PVT=[Tube('pvt',50,vesm,8) for _ in RT]; [p_.set(R_.at(np.linspace(R_.L*.32,R_.L,50)),np.linspace(.0052,.0016,50)) for p_,R_ in zip(PVT,RT)]
EY=[q for q in SK_ if q[0].name.split('.')[0] in('eye','eyes','iris','pupil')]; [setattr(q[0],'hide_render',True) for q in EY]; print('parts',sorted({q[0].name.split('.')[0] for q in SK_}))
def pose(t):
    u=t/T; b=MB(t); still(b,.5-.5*math.cos(2*math.pi*t/3)); setph(art,t*1.05); setph(vein,t*.8); P(heartm)['Emission Strength'].default_value=.45+.7*b; LB=dict(heart=heartP)
    if SHOT=='a3':
        w=EV['wrist']; d=float(np.interp(t,[0,w-.15,w+.10,T],[WR*.10,WR*.62,WR*.97,WR+.060])); X=tube_(PA,d,.0022); W=PA.at(WR*.95); mark(W,t,sm(t,w-.5,w-.2),(-.25,-1,0)); s=sm(t,0,w+.15); tg=lerp(PA.at(WR+.30)+A3([.06,0,0]),PA.at(WR+.06),s); cam_(lerp([-6],[EV.get('azw',-30)],s)[0],lerp([1.25],[EV.get('rw',.62)],s)[0]-.08*u,.02,tg); LB.update(wrist=W,tip=X)
    if SHOT=='a4':
        h=EV['heart']; f=lambda q:float(np.interp(q,[0,h*.35,h*.75,h+.05,T],[WR+.05,WR+.05+.27*(PA.L-WR),WR+.72*(PA.L-WR),PA.L*.955,PA.L])); d=smooth(f,t,.15); X=tube_(PA,d,.0026); tg=smooth(lambda q:PA.at(f(q)-.02),t,.45); s=sm(t,h-1.0,T); tg=lerp(tg,heartP+A3([0,0,.012]),.75*s); cam_(-24+22*sm(u),.80+.16*math.sin(math.pi*u)-.24*s,.03,tg); LB.update(tip=X)
    if SHOT=='b3':
        l,w=EV['leg'],EV['wrist']; Lg=PA.at(PA.near(tk([(-5.0,-15.4,82.0)])[0])); Wr=ar([(-25.0,-13.2,87.0)],1)[0]; s=sm(t,w-.55,w-.05); mark(lerp(Lg,Wr,1 if t>w-.32 else 0),t,min(1,sm(t,l-.7,l-.3)+.0)*(1-sm(t,w-.45,w-.34) if t<=w-.32 else sm(t,w-.30,w-.1)),(0,-1,0),.020); k=sm(t,0,l); tg=lerp(lerp((0,.06,1.02),Lg+A3([.03,0,.02]),k),Wr+A3([.05,0,.03]),s); cam_(12-30*sm(u),lerp([2.5],[1.05],k)[0]-.30*s,.05,tg); LB.update(leg=Lg,wrist=Wr)
    if SHOT=='b4':
        h,n,br=EV['heart'],EV['neck'],EV['brain']; dh,dn,db=PA.near(tk([(2.3,-7.3,131.3)])[0]),PA.near(tk([(2.2,-10.75,140.3)])[0]),PA.L; f=lambda q:float(np.interp(q,[0,h-.55,h,n,br+.05,T],[.06,PA.near(tk([(1.0,-8.0,118.7)])[0])*.86,dh,dn,db*.985,db])); d=smooth(f,t,.12); X=tube_(PA,d,.0024); tg=smooth(lambda q:PA.at(f(q)+.01),t,.40); s=sm(t,n-.2,T-.15); r=float(np.interp(t,[0,h,n,T],[1.25,1.0,.74,.52])); cam_(float(np.interp(t,[0,h,n,T],[-22,-4,22,46])),r,.03+.02*s,tg); LB.update(tip=X,heart=heartP,neck=tk((2.2,-11,140)),brain=tk((4,-13,158)))
    if SHOT=='d4':
        m,n,l=EV['many'],EV['new'],EV['leg']; Lg=PA.at(PA.near(tk([(-5.0,-15.4,82.0)])[0])); f=lambda q:float(np.interp(q,[0,l-.35,T],[.0,.05,.34])); d=smooth(f,t,.1); X=tube_(PA,d,.0026,0.,1. if t>l-.5 else .01); C=PA.at(np.linspace(d-.034,d-.010,6)); D=PA.at(d)-PA.at(d-.03); D/=np.linalg.norm(D)+1e-9; q=np.array(Vector(D).to_track_quat('Z','Y').to_matrix()); a=np.linspace(0,2*np.pi,25)
        for i,v in enumerate(VR): v.set((np.stack([.0052*np.cos(a),.0052*np.sin(a),.0012*np.sin(a*6+i*math.pi)],1))@q.T+C[i]+(0 if t>l-.5 else A3([0,0,50])),.00075)
        mark(Lg,t,sm(t,l-.6,l-.25)*(1-sm(t,T-.4,T)),(0,-1,0),.020); s=sm(t,.15,l-.25); tg=lerp(heartP,Lg+A3([.045,0,.09]),s); cam_(-30+26*sm(u),lerp([.95],[1.10],s)[0]+.25*math.sin(math.pi*s)-.12*sm(t,l,T),.04,tg); LB.update(leg=Lg,tip=X)
    if SHOT=='c5': f=lambda q:float(np.interp(q,[0,T],[.03,.30])); d=smooth(f,t,.1); X=tube_(PA,d,.0026); cam_(-16+14*u,1.06-.06*u,.03,smooth(lambda q:PA.at(f(q)),t,.5)+A3([.03,0,.02])); LB.update(leg=PA.at(.12),tip=X)
    if SHOT=='e7':
        f=lambda q:float(np.interp(q,[0,T],[.05,PA.L*.99])); d=smooth(f,t,.1); X=tube_(PA,d,.0024); C=PA.at(np.linspace(d-.024,d+.002,12)); CAPS.set(C,.0050*np.sqrt(np.clip(1-np.linspace(-1,1,12)**6,.02,1))); cam_(34-22*sm(u),1.10-.35*sm(u),.02,smooth(lambda q:PA.at(f(q)),t,.4)+A3([.02,0,.015])); LB.update(tip=X)
    if SHOT=='e5':
        x,w=EV['box'],EV['wires']; k=sm(t,.1,x+.05); e=1+1.3*(1-k); [setv(o,((V0_-BC)*k*(1+.12*math.sin(min(1,max(0,(t-x+.1)/.25))*math.pi))+BC+A3([0,-6*(1-k),0])+OF)*K) for o,V0_ in((BX,BXV*A3([1,.75,1])+BC),(HD,BXV*A3([.80,.62,.30])+BC+A3([-.1,0,2.35])))]
        for i,(T_,P_,E_) in enumerate(zip(LT,(L1,L2),LE)): g_=sm(t,x+.15+.15*i,w+.45); T_.set(P_.at(np.linspace(0,max(.004,P_.L*g_),90)),.0017); pu=.5+.5*math.sin(t*10); setv(E_,EV14*(.0036+.0012*pu)*(1 if g_>.02 else 1e-3)+P_.at(P_.L*g_))
        s=sm(t,x,T); cam_(-14+30*sm(u),lerp([.86],[.66],s)[0],.03,lerp(tk((6.0,-14,128.5)),tk((3.2,-14,126.5)),s)); LB.update(box=tk(BC-A3([0,.6,0])),lead=L1.at(L1.L),vein=L1.at(L1.L*.42))
    if SHOT=='e10b':
        g_,h_,c_=EV['get'],EV['heart'],EV['chk']
        for i,(o1,V1,o2,V2,R_,c,wt,wp) in enumerate(PO):
            t0=g_-.62+i*.11; k=min(1,max(0,(t-t0)/.20)); k=k*(1+.35*math.sin(math.pi*min(1,k))) if k<1 else 1.; k=max(k,1e-3); on=t>=t0; off_=0 if on else 900; [setv(o_,((V_*k)@R_.T+c+OF+off_)*K) for o_,V_ in((o1,V1),(o2,V2))]; q=sm(t,t0+.10,t0+.55); n_=max(2,int(46*q)); W=wp[np.minimum(np.arange(46),n_-1)]+np.arange(46)[:,None]*1e-4; wt.set((W+OF+(0 if q>.02 else 900))*K,.0014)
        z_=128.5-13.*(.5-.5*math.cos(2*math.pi*(t-h_+.35)/1.9)); a=np.radians(np.linspace(-100,100,121)); hit=[BT.ray_cast(Vector((0,-8.5,z_))+Vector((math.sin(x),-math.cos(x),0))*40,-Vector((math.sin(x),-math.cos(x),0)))[0] for x in a]; X=A3([tuple(h) if h is not None else (0,-19,z_) for h in hit]); X=X+(X-A3([0,-8.5,0])*A3([1,1,1])-A3([0,0,z_]))*.02; on=sm(t,h_-.40,h_-.10); SCN.set((X+OF+(0 if on>.02 else 900))*K,.0011*max(on,.01)); LB.update(heart=heartP,pad=tk(PO[3][5]))
        P(heartm)['Emission Strength'].default_value=.55+.9*b; cam_(-22+40*sm(u),lerp([1.02],[.74],sm(u))[0],.03,tk(lerp((2.6,-13,120.5),(3.4,-13,120.5),u)))
    if SHOT=='d3':
        o=EV['open']; g_=sm(t,.25,o+.05); s=sm(t,o-.05,o+.65); z=np.linspace(136.4,136.4-18.4*max(.02,g_),40); y=np.interp(z,[118,122,127,132,136.4],[-17.9,-18.3,-17.9,-16.2,-14.2]); w_=.12+2.9*s*np.sin(np.pi*np.clip((136.4-z)/18.4,0,1))**.6; setv(GAP,tk(np.stack([np.stack([-w_*1.15-.2,0*w_,w_*1.15+.2],1),np.stack([y+1.0,y+1.6,y+1.0],1),np.stack([z,z,z],1)],-1).reshape(-1,3)))
        for c_,sg in zip(CUTL,(1,-1)): c_.set(tk(np.stack([sg*w_,y-.35,z],1)),.0030)
        RB0.hide_render=s>.004; RB1.hide_render=s<=.004; o_,V,_=SK_[TI]; fr=np.clip((-9-V[:,1])/7,0,1); V2=V+np.stack([np.sign(V[:,0]+1e-9)*3.1*s*fr*np.clip(1-np.abs(V[:,0])/16,0,1)**.5*np.sin(np.pi*np.clip((137.5-V[:,2])/21,0.02,.98))**.5,-.5*s*fr,0*fr],1); setv(o_,(V2+OF)*K); cam_(-20+30*sm(u),1.0-.18*sm(u),.02,tk((.8,-12,126.5))); LB.update(cut=tk((0,-18,128)))
    if SHOT=='d11':
        l=EV['lis']; k=sm(t,.0,l+.05); C=lerp((9.5,-30,117),(4.6,-19.15,121.2),k); tl=np.array(Matrix.Rotation(math.radians(20*k),3,'Z')@Matrix.Rotation(math.radians(-8),3,'X')); setv(STO,((STV*1.05)@tl.T+C+OF)*K); st_=C+tl@A3([0,-1.0,0]); RB.set(spline((A3([st_,st_+tl@A3([.2,-1.4,-.8]),st_+A3([2.2,-3.0,-4.5]),st_+A3([6,-5.0,-10]),st_+A3([11,-8,-19])])+OF)*K,60),.0040); q=np.linspace(0,2*np.pi,49)
        for i,W in enumerate(WV): f=(t*1.2+i/3)%1; r=(1.2+5.4*f); X=np.stack([r*np.cos(q),0*q,r*np.sin(q)],1)@tl.T+A3([2.9,-15.2,122.6])+(C-A3([2.9,-15.2,122.6]))*f; W.set((X+OF+(A3([0,0,900]) if t<l-.05 else 0))*K,.0011*(1-f)+1e-5)
        cam_(-34+44*sm(u),.92-.16*sm(u),.03,tk((2.0,-14,124.5))); LB.update(st=tk(C),heart=heartP)
    if SHOT=='c3b':
        g_=.35+.65*sm(t,0,1.1); f=(bp+t*(.42+.25*g_))%1; X=np.zeros((NB,3))
        for i,R_ in enumerate(RT): m=bi==i; X[m]=R_.at(f[m]*R_.L)
        k=np.where(bp*7%1<g_,1,1e-3)*np.clip(np.minimum(f,1-f)/.06,0,1)+1e-4; LB_.set(bR*k[:,None,None],X+bj); P(lungm)['Alpha'].default_value=.24+.20*g_; P(lungm)['Emission Color'].default_value=(1,.10,.06,1); P(lungm)['Emission Strength'].default_value=.05+.38*g_*(.8+.2*b); cam_(16-26*sm(u),.92-.12*sm(u),.03,tk((.6,-11,126.5))); LB.update(lung=tk((8,-14,127)),lungR=tk((-8,-14,127)))
    return LB
run(pose)
