# the head from the left side: real brain (HuBMAP / Allen atlas), neck and brain arteries, a clot in the middle cerebral artery. shots b1 b7b b8 b9 b11 b12
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); import re; K=10.0; from mathutils.bvhtree import BVHTree
src=open(BPD+'organs.py').read(); exec(src[src.index('def load('):src.index('def weld(')])
V,F=max(load('v1.3/models/VH_M_Skin.glb').values(),key=lambda q:len(q[0])); keep=V[:,2]>.52; F=[f for f in F if all(keep[i] for i in f)]; SKIN=glass('skin',(.10,.50,1),.70,.22,.012); mesh('skin',V*K,F,SKIN)
W_=('gyr','cereb','pons','lobule','cune','pole','operc','medulla'); B=load('v2.0/models/3d-vh-m-allen-brain.glb',lambda n:any(w in n for w in W_)); MCA=re.compile('inferior_frontal|precentral|postcentral|supramarginal|angular|superior_temporal|middle_temporal|insul|operc|middle_frontal|lateral_orbital|transverse_temporal')
VV=[];FF=[];TT=[];k=0
for n,(v,f) in B.items(): VV.append(v*K); FF+=[tuple(i+k for i in g) for g in f]; TT.append(np.full(len(v),1. if (n.endswith('_R') and MCA.search(n)) else 0.)); k+=len(v)
BV=np.concatenate(VV); TW=np.concatenate(TT); TW=np.where((BV[:,2]>8.93)&(BV[:,0]>0),TW*np.clip((9.16-BV[:,2])/.23,0,1),TW); ed=np.array(sorted({(min(a,b),max(a,b)) for g in FF for a,b in zip(g,g[1:]+g[:1])}))
key=np.round(BV*200).astype(int); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); m_=inv.max()+1
for _ in range(14): x=np.bincount(inv,TW,m_)/np.bincount(inv,minlength=m_); TW=x[inv]; s_=np.zeros(len(BV)); d_=np.zeros(len(BV)); np.add.at(s_,ed[:,0],TW[ed[:,1]]); np.add.at(s_,ed[:,1],TW[ed[:,0]]); np.add.at(d_,ed[:,0],1); np.add.at(d_,ed[:,1],1); TW=.5*TW+.5*s_/np.maximum(1,d_)
S0=A3([.42,-.12,8.34]); DS=np.linalg.norm((BV-S0)*A3([.35,1,1]),axis=1)+np.array([.10*noise.noise(Vector(p)*3.1) for p in BV])
bm_=mat('brain',(.86,.50,.46),.34,.6,.10,14,bd=.02); bo=mesh('brain',BV,FF,bm_); AT={n:bo.data.attributes.new(n,'FLOAT','POINT') for n in('dead','risk')}
nt=bm_.node_tree; A_={n:nt.nodes.new('ShaderNodeAttribute') for n in AT}; [setattr(A_[n],'attribute_name',n) for n in AT]; mx1,mx2=nt.nodes.new('ShaderNodeMix'),nt.nodes.new('ShaderNodeMix'); mx1.data_type=mx2.data_type='RGBA'; mx1.inputs['A'].default_value=(.84,.46,.42,1); mx1.inputs['B'].default_value=(.30,.20,.34,1); mx2.inputs['B'].default_value=(.018,.016,.030,1); nt.links.new(A_['risk'].outputs['Fac'],mx1.inputs['Factor']); nt.links.new(A_['dead'].outputs['Fac'],mx2.inputs['Factor']); nt.links.new(mx1.outputs['Result'],mx2.inputs['A']); nt.links.new(mx2.outputs['Result'],P(bm_)['Base Color']); cr_=nt.nodes.new('ShaderNodeMath'); cr_.operation='MULTIPLY'; em_=nt.nodes.new('ShaderNodeValToRGB'); e_=em_.color_ramp; e_.elements[0].position=.30; e_.elements[0].color=(0,0,0,1); e_.elements[1].position=.52; e_.elements[1].color=(1,1,1,1); q_=e_.elements.new(.72); q_.color=(0,0,0,1); nt.links.new(A_['dead'].outputs['Fac'],em_.inputs['Fac']); nt.links.new(em_.outputs['Color'],cr_.inputs[0]); cr_.inputs[1].default_value=1.4; P(bm_)['Emission Color'].default_value=(1,.12,.03,1); nt.links.new(cr_.outputs[0],P(bm_)['Emission Strength'])
def damage(core,risk): AT['dead'].data.foreach_set('value',(np.clip((core-DS)/.10+.5,0,1)*np.clip(TW*1.6,0,1)).astype(np.float32)); AT['risk'].data.foreach_set('value',(risk*np.clip(TW*1.2,0,1)*np.clip((1.0-DS)/.5+.6,0,1)).astype(np.float32)); bo.data.update()
em=mat('eye',(.92,.95,1),.15,.9,emit=.25); irm=mat('iris',(.05,.15,.30),.2,.8,emit=.2); ec=A3([.0365,-.083,.810])*K; mesh('e',A3(ball(20,14,.115)[0])+ec,ball(20,14)[1],em); mesh('ir',A3(ball(16,10,.062)[0])*A3([1,.35,1])+ec+A3([0,-.10,0]),ball(16,10)[1],irm)
# arteries. s = distance along from the clot (negative before it): lit or dark by the flow front
def amat(name,col,glow):
    m=mat(name,col,.28,.6,emit=.1,ec=glow); nt=m.node_tree; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='lit'; g=nt.nodes.new('ShaderNodeMath'); g.operation='MULTIPLY'; g.inputs[1].default_value=.85; g.name='g'; nt.links.new(a.outputs['Fac'],g.inputs[0]); nt.links.new(g.outputs[0],P(m)['Emission Strength']); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs['A'].default_value=(.10,.03,.07,1); mx.inputs['B'].default_value=(*col,1); nt.links.new(a.outputs['Fac'],mx.inputs['Factor']); nt.links.new(mx.outputs['Result'],P(m)['Base Color']); return m
artm=amat('art',(.80,.03,.03),(1,.10,.05)); ART=[]
def art(C,r0,r1,s0,n=60,down=False):
    C=spline(A3(C,float)*K,n); t=Tube('a',n,artm,12); t.set(C,np.linspace(r0,r1,n)); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); at=t.o.data.attributes.new('lit','FLOAT','POINT'); ART.append((t,at,s0+L,down,C)); return s0+L[-1]
BH=BVHTree.FromPolygons(BV.tolist(),FF)
def surf(y,z,lift=.012):      # point on the outer left surface of the brain at (y,z)
    h=BH.ray_cast(Vector((1.2,y*K,z*K)),Vector((-1,0,0)))[0]; return ((h.x if h else .30)+lift)/K
mir=lambda q:[(-a,b,c) for a,b,c in q]
CCA=[(.012,-.016,.545),(.013,-.019,.587),(.020,-.022,.606),(.026,-.025,.624),(.029,-.028,.643),(.030,-.029,.661),(.031,-.030,.683)]; ICA=[(.031,-.030,.683),(.034,-.022,.705),(.034,-.012,.735),(.029,-.007,.765),(.018,-.011,.785),(.010,-.022,.797),(.0095,-.031,.803),(.012,-.024,.812)]; ECA=[(.031,-.030,.683),(.040,-.038,.706),(.050,-.030,.728),(.056,-.024,.742)]
M1=[(.012,-.024,.812),(.020,-.026,.8155),(.028,-.024,.819),(.036,-.021,.823)]; SY=[(.036,-.021,.823),(.041,-.012,.830),(.044,.000,.836),(.047,.012,.842),(.050,.024,.848)]
VA=[(.0225,-.008,.600),(.017,.002,.620),(.018,.008,.660),(.019,.012,.710),(.022,.018,.742),(.013,.018,.752),(.006,-.002,.764),(.0005,-.0125,.780)]; BA_=[(.0005,-.0125,.780),(.0,-.0145,.794),(.0,-.0135,.807)]; PCA=[BA_[-1],(.012,-.009,.812),(.021,.010,.815),(.019,.044,.816),(.012,.070,.828)]; ACA=[(.012,-.024,.812),(.005,-.034,.819),(.0022,-.046,.834),(.0022,-.044,.856),(.0022,-.020,.872),(.0022,.012,.876),(.0022,.036,.866)]
for sd in(0,1):
    q=(lambda x:x) if sd==0 else mir; art(q(CCA),.040,.036,-9); art(q(ICA),.032,.024,-4,90); art(q(ECA),.022,.006,-4); art(q(VA),.020,.018,-6,90); art(q(PCA),.015,.009,-3); art(q(ACA),.016,.009,-3,90)
    if sd: art(mir(M1),.021,.017,-3); art(mir(SY),.015,.010,-2)
art(BA_,.022,.021,-4,30); CL=.55; C1=spline(A3(M1)*K,60); L1=np.linalg.norm(np.diff(C1,axis=0),axis=1).sum(); art(M1,.024,.021,-L1*CL)
e1=L1*(1-CL); art(SY[:3],.018,.015,e1,40); e2=e1+np.linalg.norm(np.diff(spline(A3(SY[:3])*K,40),axis=0),axis=1).sum(); art(SY[2:],.015,.012,e2,40)
BR_=[(.10,[(-.021,.823),(-.034,.833),(-.046,.842),(-.056,.850)]),(.12,[(-.021,.823),(-.032,.842),(-.040,.858),(-.044,.873)]),(.25,[(-.012,.830),(-.020,.846),(-.024,.862),(-.020,.878),(-.014,.889)]),(.45,[(.000,.836),(-.003,.852),(.002,.868),(.008,.882),(.014,.893)]),(.60,[(.012,.842),(.012,.858),(.018,.872),(.026,.886)]),(.80,[(.024,.848),(.032,.860),(.040,.871),(.048,.878)]),(.80,[(.024,.848),(.038,.850),(.050,.852),(.062,.852)]),(.70,[(.018,.844),(.030,.838),(.044,.832),(.058,.830)]),(.35,[(-.004,.833),(.008,.823),(.022,.817),(.038,.812)]),(.10,[(-.021,.823),(-.014,.812),(.000,.806),(.014,.803)]),(.08,[(-.022,.821),(-.028,.812),(-.026,.803)])]
tot=np.linalg.norm(np.diff(spline(A3(SY)*K,80),axis=0),axis=1).sum()
for f,p in BR_:
    P0=spline(A3(p),26); X=A3([(surf(y,z),y,z) for y,z in P0]); x0=np.interp(f,[0,.25,.5,.75,1],[a[0] for a in SY]); w=np.clip(np.arange(26)/6,0,1); X[:,0]=x0*(1-w)+X[:,0]*w
    for _ in range(3): X[1:-1,0]=(X[:-2,0]+2*X[1:-1,0]+X[2:,0])/4
    e=art(X,.0135,.0070,e1+f*tot,70)
    for a,sg in((.45,1),(.70,-1)):      # smaller side branches
        i=int(a*25); d=P0[min(25,i+1)]-P0[i-1]; d/=np.linalg.norm(d); n_=A3([-d[1],d[0]])*sg; Q=A3([P0[i]+(d*.8+n_*.7)*k_*.0048 for k_ in range(4)]); Y=A3([(surf(y,z,.010),y,z) for y,z in Q]); art(Y,.0085,.0045,e1+f*tot+a*1.2,30)
def flowf(front,gain=1.,t=0.,bpm=72):      # front = how far past the clot the blood has got
    for T_,at,s,down,_ in ART:
        l=np.clip((front-s)/.18,0,1); pu=.55+.45*np.maximum(0,np.sin(2*np.pi*(s*.55-t*bpm/60*1.0)))**2; at.data.foreach_set('value',np.repeat(l*pu*gain,12).astype(np.float32)); T_.o.data.update()
clm=mat('clot',(.13,.004,.010),.3,.6,.8,30,bd=.01,emit=.0,ec=(1,.25,.05)); cv,cf=ball(20,14,1); cv=A3([A3(v)*(1+.22*noise.noise(Vector(v)*2.4)) for v in cv]); i0=int(CL*59); PC=C1[i0]; dC=C1[i0+2]-C1[i0-2]; dC/=np.linalg.norm(dC); RQ=np.array(Vector(dC).to_track_quat('Z','Y').to_matrix()); CLO=mesh('clot',(cv*A3([.030,.030,.075]))@RQ.T+PC,cf,clm); GLO=mesh('glow',(A3(cv)*A3([.055,.055,.10]))@RQ.T+PC,cf,glass('gl',(1,.25,.04),1.6,.5,.08))
KEYL=light((9,-7,13),1050,4,(1,.95,.90),(0,0,8.2)); FILL=light((8,6,6),260,5,(.55,.75,1),(0,0,8.2)); RIM_=light((-6,2,12),900,4,(.35,.60,1),(0,0,8.4)); BG.inputs['Color'].default_value=(.003,.012,.030,1); sc.cycles.transparent_max_bounces=12
def view(az,r,z,tg,l=50): a=math.radians(az); aim((tg[0]+r*math.sin(a),tg[1]-r*math.cos(a),z),tg,l)      # azimuth 90 = straight at his left side
mix=lambda a,b,u:a+(b-a)*u
def pose(t):
    u=t/T; s=sm(u); LB=dict(clot=PC,face=(0,-1.0,8.1),lobe=(.62,.1,8.75),neck=(.31,-.30,6.7),edge=(.5,.55,8.5))
    if SHOT=='b1':
        k=sm(t,.0,.9); core=.10+.34*(t/T); flowf(-.02,1.,t); damage(core,min(1,t/1.2)); P(clm)['Emission Strength'].default_value=.5+.5*math.sin(t*9); view(mix(58,82,s),mix(5.6,4.1,k)-.5*u,8.52,(0,mix(-.12,-.02,s),mix(8.22,8.42,k)))
    if SHOT=='b7b':
        g=sm(t,EV['flood']-.45,T-.25); CLO.hide_render=GLO.hide_render=True; flowf(-.05+3.6*g,1.+.5*g,t,90); damage(.30,1-sm(t,EV['flood']-.05,T-.15)); view(mix(96,76,s),mix(4.3,4.9,s),8.55,(0,.0,8.42))
    if SHOT=='b8':
        k=EV['h24']; core=.20+.20*sm(t,.3,T); flowf(-.02,1.,t); damage(core,.85+.15*math.sin(t*2.2)); P(clm)['Emission Strength'].default_value=.4; view(mix(74,100,s),mix(4.7,4.2,s),8.58,(0,.0,8.40)); LB['risk']=(.60,.42,8.55); LB['dead']=(.52,-.05,8.40)
    if SHOT=='b9':
        core=.34+.62*(t/T)**1.1; flowf(-.02,.9,t); damage(core,1.); P(clm)['Emission Strength'].default_value=.6; view(mix(80,92,s),mix(4.5,3.8,s),8.52,(0,.02,8.42))
    if SHOT in('b11','b12'):
        CLO.hide_render=GLO.hide_render=True; flowf(9,1.15,t,84); damage(0,0); view(mix(60,84,s) if SHOT=='b11' else mix(100,62,s),mix(5.4,4.7,s) if SHOT=='b11' else mix(4.8,5.5,s),8.50,(0,-.05,8.32))
    return LB
run(pose)
