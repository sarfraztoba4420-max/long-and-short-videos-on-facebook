# left upper arm cut across the middle, seen from the elbow side: front of the arm is up, inner side (toward the chest) is left. units: cm
exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/base3.py').read())
HR=1.15; ART=A3([-3.02,.55]); RL,RW=.27,.40       # artery position, lumen and wall radius (slightly enlarged)
nr=A3([-1.0,.10]); nr=nr/np.linalg.norm(nr); tn=A3([-nr[1],nr[0]])      # squeeze direction runs from the skin toward the bone
def state(t):
    p=float(wave(t*HR))
    if SHOT=='slab1': return 0.0,0.0,.10*p
    if SHOT=='slab2': return sm(t,3.9,T+1.2)*.8,sm(t,4.3,T+2.0)*.55,.10*p
    if SHOT=='slab3': s=EV['shut']; return .55+.45*sm(t,0,s),.30+.70*sm(t,0,s),.06*p*(1-sm(t,.4,s))
    if SHOT=='osc': return .72,.62-.40*p,0.0
ST=[0,0,0]
def D(q):      # moves every tissue point together, so nothing overlaps
    q=np.asarray(q,float); cu,k,pu=ST; r=np.linalg.norm(q,axis=-1,keepdims=True); q=q*(1-.075*cu*(r/5.4)**2)
    a=ART*(1-.075*cu*(np.linalg.norm(ART)/5.4)**2); d=(q-a)@nr; s=(q-a)@tn; ad=np.abs(d); R=RL
    f=np.where(ad<R,ad*(1-k*.965),np.maximum(ad-R*k*.965*np.exp(-(ad-R)/1.6),0)); w=np.exp(-np.abs(s/1.55)**2.4); d2=np.sign(d)*(ad+(f-ad)*w); s2=s*(1+.30*k*np.exp(-(s/.6)**2)*np.exp(-(d/.45)**2))
    if pu: g=pu*np.exp(-((np.hypot(d,s)-R)/.5).clip(0)**2); d2=d2*(1+g); s2=s2*(1+g)
    return a+d2[...,None]*nr+s2[...,None]*tn
EL=[]
def blob(c,rx,ry,rot=0,sq=2.0,n=72,wob=.05,seed=0):
    a=2*np.pi*np.arange(n)/n; x=np.sign(np.cos(a))*np.abs(np.cos(a))**(2/sq)*rx; y=np.sign(np.sin(a))*np.abs(np.sin(a))**(2/sq)*ry; m=1+wob*np.array([noise.noise(Vector((math.cos(q)*1.6+seed*7,math.sin(q)*1.6,seed*3.1))) for q in a])*2; x,y=x*m,y*m; k=math.radians(rot); return np.stack([c[0]+x*math.cos(k)-y*math.sin(k),c[1]+x*math.sin(k)+y*math.cos(k)],-1)
def solid(name,out,m,front=0,dome=.12,depth=6,NR=7,ctr=None):    # filled shape with a softly domed cut face and side walls going back along the arm
    n=len(out); c=out.mean(0) if ctr is None else A3(ctr); fr=np.linspace(1,0,NR+1)[:-1]; P=[out,out]+[c+(out-c)*f for f in fr[1:]]; Y=[np.full(n,depth),np.full(n,front+dome*.9)]+[np.full(n,front+dome*(f**6)) for f in fr[1:]]; Y[1][:]=front+dome
    P=np.concatenate(P+[c[None]]); Y=np.concatenate(Y+[A3([front])]); k=NR+1; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]+[((k-1)*n+i,(k-1)*n+(i+1)%n,k*n) for i in range(n)]
    o=mesh(name,np.stack([P[:,0],Y,P[:,1]],-1),F,m); EL.append([o,P,Y,None]); return o
def ring(name,inn,out,m,front=0,dome=.08,depth=6,K=5,cuff=0):
    n=len(out); f=np.linspace(0,1,K); P=[inn]+[inn+(out-inn)*q for q in f]+[out]; Y=[np.full(n,float(depth))]+[np.full(n,front+dome*abs(2*q-1)**3) for q in f]+[np.full(n,float(depth))]; k=len(P); F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]
    P,Y=np.concatenate(P),np.concatenate(Y); o=mesh(name,np.stack([P[:,0],Y,P[:,1]],-1),F,m); EL.append([o,P,Y,cuff]); return o
def muscle(name,c1,c2,s=5.2):      # bundles of fibers seen end-on, with pale connective tissue between them
    m=mat(name,c1,.42,.5); nt=m.node_tree; p=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); v=nt.nodes.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=s; v2=nt.nodes.new('ShaderNodeTexVoronoi'); v2.feature='DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value=s*3.2; nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; mxv=nt.nodes.new('ShaderNodeMix'); mxv.data_type='VECTOR'; mxv.inputs[0].default_value=.10
    nt.links.new(tc.outputs['Object'],nz.inputs['Vector']); nt.links.new(tc.outputs['Object'],mxv.inputs[4]); nt.links.new(nz.outputs['Color'],mxv.inputs[5]); nt.links.new(mxv.outputs[1],v.inputs['Vector']); nt.links.new(mxv.outputs[1],v2.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*c1,1); r.color_ramp.elements[0].position=.012; r.color_ramp.elements[1].position=.07; nt.links.new(v.outputs['Distance'],r.inputs['Fac']); nt.links.new(r.outputs['Color'],p.inputs['Base Color'])
    ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.35; nt.links.new(v2.outputs['Distance'],ad.inputs[0]); nt.links.new(v.outputs['Distance'],ad.inputs[2]); b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.12; nt.links.new(ad.outputs[0],b.inputs['Height']); nt.links.new(b.outputs['Normal'],p.inputs['Normal']); return m
mus=muscle('m1',(.50,.055,.055),(.80,.42,.36)); mus2=muscle('m2',(.42,.045,.05),(.76,.38,.33),6); mus3=muscle('m3',(.46,.05,.052),(.78,.40,.34),4.8)
skin=mat('skin',(.74,.42,.29),.5,.15,.25,14); fat=mat('fat',(.95,.66,.22),.4,.5,1.0,4.5,bd=.3); fas=mat('fascia',(.80,.60,.50),.4,.5,.2,8); cort=mat('cort',(.80,.66,.44),.55,.15,.8,30,bd=.05); mar=mat('marrow',(.72,.26,.06),.35,.5,1.0,13,bd=.12,col2=(.62,.07,.03),cs=7); wallm=mat('awall',(.85,.30,.27),.33,.6,.25,16); blood=mat('blood',(.52,.004,.008),.18,.9,.7,7,bd=.12); vein=mat('vein',(.16,.24,.55),.35,.6); vbl=mat('vblood',(.20,.004,.02),.2,.9,.4,8,bd=.1); nerve=muscle('nerve',(.90,.62,.10),(.98,.88,.55),17); cuf=mat('cuff',(.03,.085,.25),.75,.1,.5,22,bd=.05); air=mat('air',(.13,.33,.66),.3,.5,emit=.05)
n=120; a=2*np.pi*np.arange(n)/n; out=np.stack([5.35*np.cos(a),5.15*np.sin(a)],-1); fatin=np.stack([(4.72+.10*np.sin(3*a+.5))*np.cos(a),(4.55+.12*np.cos(2*a))*np.sin(a)],-1); inn=out*.965
solid('fas',fatin,fas,front=.10,dome=.02); ring('fat',fatin,inn,fat,front=-.02,dome=.12,K=7); ring('skin',inn,out,skin,front=-.05,dome=.05,K=3)
hc=(.75,-.22)
MU=dict(biceps_s=((-1.35,2.75),1.75,1.35,mus),biceps_l=((1.55,2.95),1.70,1.20,mus),brachialis=((1.25,.95),2.75,1.25,mus2),tri_med=((.65,-1.65),1.75,.95,mus2),tri_long=((-1.75,-2.55),2.25,1.75,mus3),tri_lat=((2.55,-2.30),1.85,1.65,mus))
def cells(p):       # which muscle owns a point, and how clearly
    d=np.stack([np.linalg.norm((p-A3(c))/A3([rx,ry]),axis=-1)*min(rx,ry)**.5 for c,rx,ry,_ in MU.values()],-1); o=np.argmin(d,-1); q=np.sort(d,-1); return o,q[...,1]-q[...,0]
def inside(p):      # room for muscle: inside the fascia, outside the bundle of vessels and nerves on the inner side
    a=np.arctan2(p[...,1]/4.55,p[...,0]/4.72); R=np.hypot((4.72+.10*np.sin(3*a+.5))*np.cos(a),(4.55+.12*np.cos(2*a))*np.sin(a)); b=np.linalg.norm((p-A3([-3.45,.38]))/A3([1.12,1.28]),axis=-1)>1; e=np.linalg.norm((p-A3([2.95,-.42]))/A3([.62,.36]),axis=-1)>1; return (np.hypot(p[...,0],p[...,1])<R-.13)&b&e
for i_,(nme,(c,rx,ry,m_)) in enumerate(MU.items()):
    an=2*np.pi*np.arange(120)/120; rr=np.linspace(.05,5.2,420); p=A3(c)+rr[None,:,None]*np.stack([np.cos(an),np.sin(an)],-1)[:,None]; o,g_=cells(p); ok=(o==i_)&(g_>.075)&inside(p); R=np.array([rr[np.argmin(k)-1] if not k.all() else rr[-1] for k in ok]); 
    for _ in range(5): R=np.minimum(R,.25*np.roll(R,1)+.5*R+.25*np.roll(R,-1))*.55+.45*(.25*np.roll(R,1)+.5*R+.25*np.roll(R,-1))
    solid(nme,A3(c)+R[:,None]*np.stack([np.cos(an),np.sin(an)],-1),m_,dome=.10,ctr=c)
solid('cortex',blob(hc,1.12,1.04,0,2.1,seed=7),cort,front=-.10,dome=.10); solid('marrow',blob(hc,.70,.64,0,2.1,seed=8),mar,front=-.13,dome=.04)
def vessel(name,c,r,w,mw,mb,f=-.12): solid(name+'w',blob(c,r+w,r+w,wob=.03,seed=9),mw,front=f,dome=.05,NR=4); solid(name+'b',blob(c,r,r,wob=.02,seed=9),mb,front=f-.05,dome=.05,NR=5)
vessel('vc1',(-2.78,1.13),.15,.045,vein,vbl); vessel('vc2',(-3.14,-.05),.15,.045,vein,vbl); vessel('basilic',(-3.86,.02),.21,.05,vein,vbl); vessel('cephalic',(3.10,3.72),.17,.045,vein,vbl); vessel('prof',(2.62,-.62),.12,.05,wallm,blood)
solid('median',blob((-3.48,1.08),.23,.19,20,seed=11),nerve,front=-.12,dome=.06,NR=5); solid('ulnar',blob((-3.32,-.52),.19,.16,seed=12),nerve,front=-.12,dome=.06,NR=5); solid('radial',blob((2.95,-.30),.22,.17,30,seed=13),nerve,front=-.12,dome=.06,NR=5); solid('mcn',blob((-.10,2.0),.14,.11,seed=14),nerve,front=-.12,dome=.05,NR=4)
AW=solid('artw',blob(ART,RW,RW,n=96,wob=.01,seed=15),wallm,front=-.16,dome=.06,NR=5); AB=solid('artb',blob(ART,RL,RL,n=96,wob=.0),blood,front=-.215,dome=.05,NR=8)
c0,c1,c2,c3=out*1.004,out*1.035,out*1.16,out*1.195; ring('cf1',c0,c1,cuf,front=-.4,dome=.05,K=3,depth=5,cuff=(0,.1)); ring('cair',c1,c2,air,front=-.34,dome=.12,K=9,depth=5,cuff=(.1,.9)); ring('cf2',c2,c3,cuf,front=-.4,dome=.05,K=3,depth=5,cuff=(.9,1))
def pose(t):
    ST[:]=state(t); cu=ST[0]
    for o,P,Y,cf in EL:
        if o.name[:2] in('vc','ba','ce'): c=P.mean(0); v=P-c; h=c/np.linalg.norm(c); k2=sm(cu,.08,.6); P=c+v-np.outer(v@h,h)*.86*k2+np.outer(v@A3([-h[1],h[0]]),A3([-h[1],h[0]]))*.35*k2
        if cf:       # cuff: inner side stays on the skin, outer side swells as it fills
            r=np.linalg.norm(P/out.max(0),axis=1); q=np.clip((r-1.004)/.191,0,1); b=P/(1.004+q*.191)[:,None]; bi=D(b)*1.004; bo=b*(1.195+.10*cu); X=bi+(bo-bi)*q[:,None]; Y2=Y-(.30*cu*np.sin(np.pi*q) if o.name=='cair' else 0)
        else: X=D(P); Y2=Y
        setv(o,np.stack([X[:,0],Y2,X[:,1]],-1))
    u=min(1,t/T); g=lambda c:(lambda v:(float(v[0]),-.2,float(v[1])))(D(A3([c]))[0]); ar=A3(g(ART))
    if SHOT=='slab1': q=sm(t,.15,T+.9); a0=(A3([-7.0,-19.5,5.6]),A3([-.2,1.2,0]),46); a1=(ar+A3([-.6,-4.6,1.0]),ar+A3([.25,0,.05]),46)
    if SHOT=='slab2': q=sm(t,0,3.6); a0=(ar+A3([-.8,-5.4,1.1]),ar+A3([0,0,0]),46); a1=(A3([4.6-2.4*u,-19.5+1.2*u,4.6]),A3([0,1.0,0]),46)
    if SHOT=='slab3': q=u; a0=(ar+A3([-2.2,-6.8,1.8]),ar+A3([.1,0,0]),46); a1=(ar+A3([-.5,-4.3,.8]),ar+A3([.1,0,0]),46)
    if SHOT=='osc': q=u; a0=(ar+A3([-1.6,-6.6,1.5]),ar+A3([.9,0,.1]),46); a1=(ar+A3([1.2,-8.8,2.2]),ar+A3([1.7,0,.2]),46)
    aim(a0[0]+(a1[0]-a0[0])*q,a0[1]+(a1[1]-a0[1])*q,46)
    return dict(artery=g(ART),bone=g(hc),biceps=g((-.2,3.1)),triceps=g((0,-2.6)),brachialis=g((2.3,1.1)),vein=g((-2.78,1.13)),nerve=g((-3.48,1.08)),cuffT=(0,-.4,5.15*1.1),cuffL=(-5.35*1.1,-.4,.4),skinL=(-5.3,0,0))
light((-9,-12,10),1700,5,(1,.96,.92),(0,0,0)); light((10,-9,-3),600,6,(.7,.82,1)); light((2,6,10),500,4,(.5,.7,1)); light((-10,-4,-6),400,4,(1,.8,.7)); BG.inputs['Color'].default_value=(.004,.014,.034,1)
cam.dof.use_dof=False
run(pose)
