# real-shaped legs and feet (MakeHuman body), in units of 10 cm. left leg = +x. EV m: ring | veins | dvt | water | foot | up
from human import *
MD=EV['m']; B=Body(macro('male','caucasian',old=.35,muscle=.05,weight=.10),teeth=False,skin='middleage_caucasian_male')
a_=B.a; fv=a_['faceVerts'].reshape(-1,4); reg=a_['regions']!=255; X0=toB(B.V)*10; X0[:,2]-=B.floor*10; TOP=EV.get('top',7.2); LV=EV.get('lv',2)
def leg(sides=(1,-1),lv=LV,m=None):
    ok=reg&(X0[:,2]<TOP)&np.isin(np.sign(np.round(X0[:,0],3)),sides)&(np.abs(X0[:,0])<2.6); f=fv[ok[fv].all(1)]; u=np.unique(f); q=-np.ones(len(X0),int); q[u]=np.arange(len(u)); o=mesh('leg',X0[u],q[f].tolist(),m or SKM); md=o.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=lv; ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=ev.to_mesh(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); F=np.array([p.vertices[:] for p in me.polygons]); ev.to_mesh_clear(); bpy.data.objects.remove(o); o=mesh('leg',V,F.tolist(),m or SKM); return o,V,F
SKM=attrmix(attrmix(mat('sk',C['skin'],.42,.22,.12,9,bd=.02,col2=SK_COL2,cs=.8),'red',(.62,.055,.035)),'blu',(.13,.09,.30))
from mathutils.bvhtree import BVHTree
def cen(z,s=1,x=X0):      # middle of the leg at height z
    q=x[reg&(np.abs(x[:,2]-z)<.35)&(x[:,0]*s>0)&(np.abs(x[:,0])<2.6)]; return A3([(q[:,0].max()+q[:,0].min())/2,(q[:,1].max()+q[:,1].min())/2,z])
CZ={s:(np.linspace(.9,TOP-.4,24),np.array([cen(z,s) for z in np.linspace(.9,TOP-.4,24)])) for s in(1,-1)}
def ax(z,s=1): return np.stack([np.interp(z,CZ[s][0],CZ[s][1][:,i]) for i in range(2)]+[np.asarray(z,float)],-1)
class Skin:
    def __init__(k,s=1,**q): k.s=s; k.o,k.V,k.F=leg((s,),**q); k.N=vnorm(k.V,k.F); k.N*=np.sign(((k.V-ax(k.V[:,2],s))*k.N).sum(1).mean()); k.t=BVHTree.FromPolygons(k.V.tolist(),k.F.tolist())
    def at(k,az,z,out=0.):      # point on the skin: az degrees around the leg (0 = front, 90 = outer/right of picture), height z
        c=ax(z,k.s); d=Vector((math.sin(math.radians(az)),-math.cos(math.radians(az)),0)); h=k.t.ray_cast(Vector(c.tolist())+d*3,-d); p=A3(h[0]) if h[0] is not None else c; return p+A3(d)*out
    def path(k,P_,n=120,out=0.): c=spline(P_,n); return A3([k.at(a,z,out) for a,z in c[:,:2]]) if c.shape[1]>=2 else None
def path2(k,P_,n=140,out=0.): q=spline([(a,z,0) for a,z in P_],n); return A3([k.at(a,z,out) for a,z,_ in q])
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in EV['cam']])) for i in range(3)],smk(t,[(a,b[3]) for a,b in EV['cam']]).tolist(),50)
if MD=='ring':
    K=Skin(1,lv=3); z0=EV.get('z0',2.62); d_=K.V[:,2]-z0-.05*np.sin(K.V[:,0]*4); ribs=.5+.5*np.sin(np.arctan2(K.V[:,1]-ax(K.V[:,2])[:,1],K.V[:,0]-ax(K.V[:,2])[:,0])*46); K.o.data.attributes.new('red','FLOAT','POINT'); GR=np.exp(-(d_/.15)**2); PF=ss(z0-K.V[:,2],.0,.5)*ss(K.V[:,2],.35,1.1)+.55*np.exp(-((d_-.42)/.25)**2)
    SOm=clay('sock',(.80,.82,.86),.85,0,.5,26,bd=.03); attrmix(SOm,'st',(.05,.16,.55)); na=110; nz=90; zt=z0+.13; zb=.75; AZ=np.linspace(0,360,na+1)[:-1]; ZT=np.linspace(zb,TOP-.6,46); PT=A3([[K.at(a,z) for a in AZ] for z in ZT]); CT=ax(ZT); RT_=np.linalg.norm(PT[:,:,:2]-CT[:,None,:2],axis=2)
    def rad(z): i=np.clip((z-ZT[0])/(ZT[1]-ZT[0]),0,len(ZT)-1.001); k=i.astype(int); f=(i-k)[:,None]; return RT_[k]*(1-f)+RT_[k+1]*f
    SO=mesh('sock',np.zeros((na*(nz+4),3)),[(r*na+q,r*na+(q+1)%na,(r+1)*na+(q+1)%na,(r+1)*na+q) for r in range(nz+3) for q in range(na)],SOm); st=np.linspace(0,1,nz); keep=K.V[:,2]<zb+.25; sf=K.F[keep[K.F].all(1)]; us=np.unique(sf); q=-np.ones(len(K.V),int); q[us]=np.arange(len(us)); SF=mesh('sockf',K.V[us]+K.N[us]*.05,q[sf].tolist(),SOm); seta(SF,'st',0*K.V[us][:,0]); G=glow((1,.05,.02)); keyl((1,0,2.6),1.0,.95); swf=lambda z:EV.get('sw',.10)*(ss(z0-z,.0,.5)*ss(z,.35,1.1)+.55*np.exp(-((z-z0-.42)/.25)**2)); grf=lambda z:np.exp(-((z-z0)/.15)**2)
    def pose(t):
        p=sm(t,EV['pull'],EV['pull']+EV.get('pd',1.0)); g=GR*(.080+.028*ribs); setv(K.o,K.V+K.N*(EV.get('sw',.10)*PF-g)[:,None]); seta(K.o,'red',np.clip(GR*(.55+.35*ribs)+.10*PF,0,.9)); seta(K.o,'blu',0*GR)
        zc=zt-(zt-zb-.62)*p; z=zb+(zc-zb)*st; f=p*ss(st,.12,.5); w_=.045+f*(.10+.075*np.sin(st*44+.6*np.sin(st*9))); az=np.radians(AZ); rb=.010*np.sin(az*36)[None]*ss(st,.80,.88)[:,None]; wob=.03*f[:,None]*np.sin(az*3+st[:,None]*9)[...]; R=rad(z)+(swf(z)-.08*grf(z))[:,None]+w_[:,None]+rb+wob; c=ax(z); X=np.stack([c[:,None,0]+R*np.sin(az),c[:,None,1]-R*np.cos(az),np.repeat(z[:,None],na,1)+.05*f[:,None]*np.sin(az*2+1)],-1)
        e=X[-1]; ce=e.mean(0); lip=[e*1+(e-ce)*A3([-.012,-.012,0])+A3([0,0,.022]),e+(e-ce)*A3([-.035,-.035,0])+A3([0,0,.018]),e+(e-ce)*A3([-.045,-.045,0])-A3([0,0,.03]),e+(e-ce)*A3([-.045,-.045,0])-A3([0,0,.25])]; setv(SO,np.concatenate([X.reshape(-1,3)]+lip)); sv=st[:,None]*0+1; seta(SO,'st',np.concatenate([np.repeat(((np.abs(st-.74)<.020)|(np.abs(st-.66)<.020)).astype(float),na),np.zeros(4*na)]))
        G(K.at(0,z0,.5),1.5,.30*p*(1-sm(t,EV['pull']+2,EV['pull']+2.6)) if EV.get('gl') else 0); view(t); return dict(ring=K.at(0,z0),shin=K.at(0,z0+1))
if MD in('veins','up','dvt'):
    K=Skin(1,lv=3 if MD!='dvt' else 2); K2=Skin(-1) if MD!='veins' or EV.get('two') else None; bm=clay('vb',(.10,.085,.34),.30,.6); keyl((1,0,4),1.35,.95); VS=[]
    TR=[([(35,6.6),(20,6.0),(48,5.5),(12,5.05),(42,4.65),(8,4.25),(38,3.85),(6,3.4),(30,3.0),(12,2.5),(22,2.0),(18,1.5)],.115),([(12,5.05),(-16,4.85),(-2,4.45),(-26,4.1),(-8,3.7)],.075),([(42,4.65),(64,4.35),(50,3.95),(74,3.6),(58,3.2)],.075),([(8,3.4),(-14,3.1),(-4,2.7),(-20,2.35)],.06),([(30,3.0),(50,2.75),(36,2.3)],.055)]
    if MD in('veins','up'):
        for P_,r in TR:
            t0=[(a*.45+8,z) for a,z in P_]; VS.append((path2(K,P_),path2(K,t0),r)); IX=[]; 
    from scipy.spatial import cKDTree
    un=np.linspace(0,1,140); near=np.where((K.V[:,2]>1.2)&(K.V[:,2]<6.9)&(((K.V-ax(K.V[:,2]))@A3([.5,-.86,0]))>-.35))[0]; NV=K.V[near]
    def veins(g,pu):
        h=np.zeros(len(NV)); bl=np.zeros(len(NV))
        for C1,C0,r in VS:
            c=C0*(1-g)+C1*g; d,i=cKDTree(c).query(NV,distance_upper_bound=.40); ok=d<.39; i=np.minimum(i,139); u=un[i]; ta=np.clip(np.minimum(u,1-u)*14,.0,1); rr=r*(.30+.70*g)*(1+.28*np.sin(u*46)*g)*pu*(.35+.65*ta); q=np.where(ok,d/rr,9); hh=rr*(.12+.88*g)*np.where(q<.8,np.sqrt(np.clip(1-q*q*.72,0,1)),np.sqrt(1-.64*.72)*np.exp(-(q-.8)*2.6)); h=np.maximum(h,hh*ta); bl=np.maximum(bl,np.where(ok,np.exp(-(q/1.15)**4),0)*ta*(.30+.45*g))
        X=K.V.copy(); X[near]+=K.N[near]*h[:,None]; setv(K.o,X); b=np.zeros(len(K.V)); b[near]=bl; seta(K.o,'blu',b)
    IT=K2 and (K2.o,K2.V); GL=glow((1,.04,.02)); PV=ss(K.V[:,2],1.0,2.0)*(1-.25*ss(K.V[:,2],5.6,TOP))
    def pose(t):
        g=1.; tilt=0
        if MD=='veins':
            a,b=EV.get('grow',[0,.8]); g0,g1=EV.get('g',[0,1]); g=g0+(g1-g0)*sm(t,a,b); pu=1+.06*math.sin(t*5.2)
        if MD=='up': g=1-.75*sm(t,EV['rise'],EV['rise']+1.6); pu=1
        if VS: veins(g,pu)
        if MD=='dvt':
            w=EV.get('w',.0); q=sm(t,w,w+1.0); setv(K.o,K.V+K.N*(.27*q*PV*(1+.03*math.sin(t*6)))[:,None]); seta(K.o,'red',PV*q*(.58+.14*math.sin(t*6))); seta(K.o,'blu',0*PV); [seta(K2.o,k,0*K2.V[:,0]) for k in('red','blu')]
        else: [seta(K_.o,k,0*K_.V[:,0]) for K_,ks in((K,('red',)),(K2,('red','blu'))) if K_ for k in ks]
        view(t); return dict(vein=K.at(20,4.4),calf=K.at(60,4.6),knee=K.at(0,5.2))
if MD=='foot':
    # nerves of the foot seen through the skin: they fade from the toes upward. nail = a steel nail comes up at the sole
    K=Skin(1,lv=2); K.o.data.materials.clear(); K.o.data.materials.append(clay('gsk',C['skin'],.35,.35,alpha=EV.get('al',.50))); V=K.V; low=V[V[:,2]<.9]; y0=low[:,1].min(); toes=[]; fr=low[low[:,1]<y0+1.0]; xs=np.linspace(fr[:,0].min()+.06,fr[:,0].max()-.05,60); tip=np.array([fr[np.abs(fr[:,0]-x)<.035][:,1].min() if (np.abs(fr[:,0]-x)<.035).any() else 0 for x in xs])
    big=xs.min(); W_=xs.max()-xs.min(); cx=[big+W_*q for q in(.13,.37,.55,.71,.87)]; toes=[(x,float(np.interp(x,xs,tip))) for x in cx]; print('toes',toes)
    def top(x,y):     # height of the skin above a point of the foot
        h=K.t.ray_cast(Vector((x,y,3.0)),Vector((0,0,-1))); return h[0][2] if h[0] is not None else .3
    NV=attrmix(clay('nv',(1,.66,.04),.25,.6,emit=.75),'dead',(.16,.16,.20)); _n=NV.node_tree; _a=_n.nodes.new('ShaderNodeAttribute'); _a.attribute_name='dead'; _m=_n.nodes.new('ShaderNodeMath'); _m.operation='SUBTRACT'; _m.inputs[0].default_value=1; _n.links.new(_a.outputs['Fac'],_m.inputs[1]); _k=_n.nodes.new('ShaderNodeMath'); _k.operation='MULTIPLY'; _k.inputs[1].default_value=.75; _n.links.new(_m.outputs[0],_k.inputs[0]); _n.links.new(_k.outputs[0],P(NV)['Emission Strength']); L=[]; root=ax(TOP-.5)+A3([.12,-.10,0]); ank=ax(1.25)+A3([0,-.30,0]); split=A3([ank[0],ank[1]-.55,top(ank[0],ank[1]-.55)-.14])
    def add(P_,r,n=90): P_=spline(A3(P_),n); T_=Tube('nv',n,NV,9); T_.set(P_,np.linspace(r,r*.62,n)); L.append((T_,P_,n))
    add([root,ax(3.2)+A3([.14,-.12,0]),ax(2.1)+A3([.06,-.20,0]),ank,split],.085,140)
    for i,(x,y) in enumerate(toes):
        m=A3([(split[0]*.45+x*.55),split[1]*.45+(y+.9)*.55,0]); q=[split,[m[0],m[1],top(m[0],m[1])-.12],[x,y+.85,top(x,y+.85)-.11],[x,y+.42,top(x,y+.42)-.10],[x,y+.10,top(x,y+.16)-.13]]; add(q,.055)
        for s_ in(-1,1): add([[x,y+.80,top(x,y+.80)-.11],[x+s_*.05,y+.5,top(x,y+.5)-.13],[x+s_*.075,y+.18,top(x,y+.2)-.17]],.026,40); 
    for x,sg in((big+.10,-1),(big+W_-.05,1)): add([ank,[(ank[0]+x)/2,ank[1]-.35,top((ank[0]+x)/2,ank[1]-.35)-.16],[x,split[1]-.35,max(.2,top(x-sg*.08,split[1]-.35)-.2)],[x,y0+1.35,max(.2,top(x-sg*.08,y0+1.35)-.18)]],.036)
    yt=min(y for _,y in toes); dist=lambda P_:(P_[:,1]-yt)+1.0*np.maximum(0,P_[:,2]-1.0); SPK=Balls(26,clay('spk',(1,.95,.45),.2,.5,emit=2.2),1.,(12,8)); SQ_=np.random.default_rng(3).random((26,3)); bone=None
    keyl((1.4,-.6,1.),1.0,1.0); GR_=glow((1,.25,.02)); nl=None
    if 'nail' in EV: nl=lathe([(0,0),(.035,.20),(.045,.24),(.045,1.7),(.13,1.72),(.14,1.80),(0,1.84)],chrome(),24); nl.rotation_euler=(math.pi,0,0)
    def pose(t):
        d=float(smk(t,[(a,b) for a,b in EV.get('dead',[[0,0.]])]))*6.2-.3; fl=EV.get('flick',0)
        for T_,P_,n in L: a=ss(dist(P_),d+.35,d-.35); a=np.clip(a+fl*.55*(math.sin(t*23)*math.sin(t*9.1)>.3)*ss(dist(P_),d+1.2,d-.2),0,1); seta(T_.o,'dead',np.repeat(a,9))
        X=[];r=[]
        for i,(a,b,c) in enumerate(SQ_): T_,P_,n=L[0] if i%3==0 else L[1+int(a*5)*3 if 1+int(a*5)*3<len(L) else 1]; u=(b+t*.55)%1; p=P_[int((1-u)*(n-1))]; X.append(p); r.append(.075*(dist(p[None])[0]>d+.2)*(.7+.3*math.sin(t*20+i)))
        SPK.set(A3(X),A3(r)); GR_((toes[1][0],toes[1][1]+.3,.3),1.2,EV.get('burn',0)*(.35+.15*math.sin(t*9)))
        if nl: k=sm(t,EV['nail'],EV['nail']+.45); nl.location=(toes[0][0]+.12,toes[0][1]+1.05,-1.2+1.32*k)
        view(t); return dict(toes=(toes[2][0],toes[2][1],.35),ank=tuple(ank),nail=(toes[0][0]+.12,toes[0][1]+1.05,-.4))
run(pose)
