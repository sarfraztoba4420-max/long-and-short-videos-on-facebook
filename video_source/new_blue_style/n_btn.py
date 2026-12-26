# last picture: something from the story pushes the big FOLLOW button. EV: who = thumb | rbc | plate | rbcv | heart | water | oil | sugar; hit = when it is pressed
CM=EV['cam']; W0=EV['who']
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
BT=Button(); CF=Confetti(150); keyl((0,-1,0),1.0,.90); H_=EV['hit']; OB=None; PA=None
def face(o,z=0.,s=1.,y=-1.): m=clay('ey','dark',.1,1.); w_=clay('ew','white',.15,.8,emit=.15); a=[]; [a.extend((mk_s(.20*s,w_,(x*s,y,z+.12*s)),mk_s(.11*s,m,(x*s,y-.13*s,z+.12*s)))) for x in(-.24,.24)]; t_=Tube('sm',24,m,8); q=np.linspace(math.radians(215),math.radians(325),24); t_.set(np.stack([.26*s*np.cos(q),0*q+y-.03*s,z-.12*s+.24*s*np.sin(q)],1),.035*s); a.append(t_.o); return a
def mk_s(r,m,l): v,f=ball(24,16,r); o=mesh('s',v,f,m); o.location=l; return o
if W0=='thumb': OB=thumb(L=4.2); OB.scale=(1.0,)*3
if W0 in('rbc','rbcv'): v,f=disc(60,30,.95); o=mesh('rb',v,f,clay('rbc',(.74,.01,.01) if W0=='rbc' else (.06,.05,.55),.2,.8)); o.rotation_euler=(math.radians(90),0,0); OB=empty([o])
if W0=='plate':
    v,f=ball(60,40,.62); v=A3(v); h=np.random.default_rng(5); d=h.normal(size=(11,3)); d/=np.linalg.norm(d,axis=1)[:,None]; d=d[d[:,1]>-.75]; c=(v/np.linalg.norm(v,axis=1)[:,None])@d.T; o=mesh('pl',v*(1+.85*np.clip((c-.92)/.08,0,1).max(1)**1.4)[:,None],f,clay('plt','purple',.2,.85,emit=.1)); OB=empty([o])
if W0=='heart':
    import heart2 as H; keep=set(o.name for o in sc.objects); mm=[o for o in sc.objects if o.type=='MESH']; TMP=[]; 
    _o=H.bpy.context.scene.objects
    bpy.ops.import_scene.gltf(filepath=H.P); new=[o for o in sc.objects if o.name not in keep and o.type=='MESH']; bpy.context.view_layer.update(); pts=A3([list(o.matrix_world@Vector(c)) for o in new for c in o.bound_box]); lo,hi=pts.min(0),pts.max(0); k=2.1/(hi-lo).max(); cc=(lo+hi)/2; cols=dict(mus=clay('hm',(.62,.055,.045),.28,.8),art=clay('ha',(.80,.02,.02),.25,.8),vein=clay('hv',(.02,.06,.50),.25,.8),cor=clay('hc',(.95,.12,.04),.25,.8))
    for o in new:
        n=o.name; w_=o.matrix_world.copy(); o.parent=None; o.data.transform(w_); o.matrix_world.identity(); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=(V.reshape(-1,3)-cc)*k; setv(o,V); [setattr(p,'use_smooth',True) for p in o.data.polygons]; o.data.materials.clear(); o.data.materials.append(cols['cor' if ('coronary' in n or 'branch' in n or 'marginal' in n or 'descending' in n or 'circumflex' in n) else 'vein' if ('vena' in n or 'vein' in n and not n.startswith('pulmonary') or n.startswith('pulmonary_artery') or 'trunk' in n) else 'art' if ('aort' in n or 'carotid' in n or 'subcl' in n or 'brachio' in n or n.startswith('pulmonary_vein')) else 'mus'])
    [bpy.data.objects.remove(o) for o in list(sc.objects) if o.name not in keep and o.type!='MESH']; OB=empty(new)
if W0 in('water','oil'): o=lathe([(max(0,p[0]),p[1]) for p in spline(A3([(0,-.9,0),(.35,-.82,0),(.60,-.55,0),(.66,-.22,0),(.52,.18,0),(.26,.62,0),(.08,.95,0),(0,1.08,0)]),60)[:,:2].tolist()],clay('dr','water' if W0=='water' else (1,.58,.03),.05,1.,emit=.2)); OB=empty([o])
if W0=='sugar': o=rbox((1.25,)*3,clay('cb','white',.35,.5,.3,30,.03,emit=.1),.14,seg=5); OB=empty([o])
if W0=='key': m=clay('ky','purple',.18,.85,emit=.12); q=np.linspace(0,2*np.pi,50); r_=Tube('kr',50,m,14); r_.set(np.stack([-.62+.36*np.cos(q),0*q,.36*np.sin(q)],1),.115); sh=lathe([(0,-.30),(.11,-.30),(.11,1.05),(.08,1.10),(0,1.10)],m,20); sh.data.transform(Matrix.Rotation(math.radians(90),4,'Y')); OB=empty((r_.o,sh,rbox((.16,.16,.34),m,.03,(.92,0,-.20)),rbox((.16,.16,.26),m,.03,(.62,0,-.17))))
if W0=='lpa': exec(open(WD_+'lpakit.py').read()); a_,b_,c_=ldl(True); L_=[mesh('H',*a_,LMAT['h']),mesh('B',*b_,LMAT['b']),mesh('T',*c_,LMAT['t'])]; [o.data.transform(Matrix.Translation((.45,0,0))@Matrix.Rotation(math.radians(180),4,'Z')@Matrix.Rotation(math.radians(-24),4,'Y')@Matrix.Scale(.50,4)) for o in L_]; OB=empty(L_)
if W0 in('can','shoe','moon','cube','tube_','phone','pace','plug'):
    AN={}; _o=open(WD_+'n_objs.py').read(); exec(_o[_o.index('G_='):_o.index('OB=[]')]); OB=empty(globals()['O_'+W0]('btn0',EV.get('oo',{})))
def pose(t):
    p=sm(t,H_-.10,H_)*(1-sm(t,H_+.12,H_+.34)); on=t>=H_; e=back(t/.45) if EV.get('pop',1) else 1; w=1-sm(t,.0,.4); BT.press(p,on); hp=back((t-H_)/.35) if on else 1; q=1+.05*math.sin(t*7)*(t<H_-.3)+(.10*math.sin(math.pi*min(1,(t-H_)/.35)) if on else 0); BT.e.scale=(max(1e-3,min(1.1,e))*q,)*3; BT.e.rotation_euler=(math.radians(-4),0,math.radians(3*math.sin(t*1.3))); BT.e.location=(0,0,.05*math.sin(t*1.8)); CF.set(t-H_,(0,1.5,.2),4.6)
    ap=sm(t,H_-.75,H_); bk=sm(t,H_+.12,H_+.6); wig=math.sin(t*5)
    if W0=='thumb': d=(1-ap)*2.6+bk*1.6; OB.location=(.35+.5*d,-.62-.55*d,-.10-1.05*d+.0); OB.rotation_euler=(math.radians(-90)+0,0,0); OB.rotation_euler=Euler((math.radians(-68),math.radians(0),math.radians(0))); R=Matrix.Rotation(math.radians(-58),4,'Z')@Matrix.Rotation(math.radians(48),4,'Y')@Matrix.Rotation(math.radians(0),4,'X'); OB.matrix_world=Matrix.Translation((.30+.35*d,-.70-.55*d,-.12-.50*d))@Matrix.Rotation(math.radians(0),4,'Y')@Matrix(((.50,.86,.10,0),(-.62,.44,-.65,0),(-.60,.26,.75,0),(0,0,0,1))).to_quaternion().to_matrix().to_4x4()
    else: s=EV.get('os',1.); x=-3.6*(1-ap)+.0; z=1.9*(1-ap)**1.5*0+1.25*math.sin(math.pi*ap)*.8-(0)+bk*1.95; y=-1.45-.55*(1-ap)-.25*bk+(.24*p); OB.location=(x+bk*0,y,z); OB.scale=(s*(1+.05*math.sin(t*9))*(1+.10*p),s,s*(1-.12*p+.05*math.sin(t*9+1))); OB.rotation_euler=(0,math.radians(-14*(1-ap)+8*wig*bk),math.radians(14*math.sin(t*2.2)))
    view(t); return dict(btn=(0,-.4,0),above=(0,-.4,1.9))
run(pose)
