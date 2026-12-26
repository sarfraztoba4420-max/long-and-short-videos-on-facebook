# python3 -I pshots.py SHOT a:b:step [WxH] [spp] | SHOT meta
exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/person.py').read())
SHOT,FR=sys.argv[1],sys.argv[2]; TL=json.load(open(HERE+'timeline.json')); D={x['name']:x['dur'] for x in TL['shots']}; D.update(th1=3.0,th2=3.0); E=TL['ev'].get(SHOT,{}); T=D[SHOT]
RX,RY=(int(v) for v in (sys.argv[3] if len(sys.argv)>3 else '960x540').split('x')); sc.render.resolution_x,sc.render.resolution_y=RX,RY; sc.cycles.samples=int(sys.argv[4]) if len(sys.argv)>4 else 5
OK=dict(sleeve=0,legs=1,back=1,arm=1,phone=1,talk=0); BAD=dict(sleeve=1,legs=0,back=0,arm=0,phone=0,talk=1); H=E.get
A3=np.array; ez=lambda u:u*u*(3-2*u)
def orb(az,r,z,tg,lens=42): a=math.radians(az); tg=A3(tg,float); return tg*A3([1,1,0])+A3([r*math.sin(a),-r*math.cos(a),z]),tg,lens
def mix(a,b,u): return tuple(lerp(x,y,u) if k<2 else float(lerp(x,y,u)) for k,(x,y) in enumerate(zip(a,b)))
CUF=[A3([.2,0,.85])]
state=dict(x=0,full=1,face={})
def plan(t):    # -> body settings, camera
    u=ez(min(1,t/T)); v=t/T
    if SHOT=='h1': c0=(MON+A3([-.05,-.30,.235]),MON+A3([-.005,.02,.065]),50); c1=(MON+A3([-.34,-.86,.52]),MON+A3([-.12,.16,.14]),46); return BAD,mix(c0,c1,sm(t,1.4,T)*.92+.08*v),.35+.3*math.sin(t*3)
    if SHOT=='h2': c0=(A3([.10,-1.55,1.35]),A3([.32,-.25,.88]),44); c1=orb(-33,3.15,1.22,(.16,-.12,.74)); q=sm(t,0,2.2); c=mix(c0,c1,q); c2=orb(-33+15*(t-2.2)/(T-2.2),3.15,1.22,(.16,-.12,.74)); return BAD,(c if t<2.2 else c2),.3
    if SHOT=='h4': return BAD,orb(-18+4*v,3.15-.42*v,1.22-.04*v,(.16,-.12,.74)),.3
    if SHOT=='h5': return BAD,mix(orb(-14,2.73,1.18,(.16,-.12,.74)),(A3([-.30,-1.30,.86]),A3([.03,-.05,.60]),46),ez(v)),.3
    if SHOT=='h6': return BAD,orb(26-20*v,2.15-.15*v,1.35,(.20,-.15,.93)),.3
    if SHOT=='th1': return BAD,(MON+A3([.30,-.98,.42]),MON+A3([-.27,.24,.215]),42),.15
    if SHOT=='th2': return BAD,(A3([.62,-1.62,1.20]),A3([.20,-.05,.93]),46),.15
    if SHOT=='h8': return OK,(MON+A3([.16-.10*v,-.36+.05*v,.30-.03*v]),MON+A3([0,.02,.06]),50),.35
    if SHOT=='w1': q=(t/T)**1.7; c0=(A3([1.05,-2.0,1.12]),A3([.18,-.1,.85]),44); c=CUF[0]; c1=(c+A3([.10,-.24,.03]),c,44); return BAD,mix(c0,c1,q),.4
    if SHOT=='c6': return BAD,orb(30-14*v,2.3-.2*v,1.28,(.16,-.12,.92)),.5+.5*math.sin(t*2.5)
    if SHOT=='f0': return BAD,orb(-34+8*v,3.3-.2*v,1.25,(.16,-.12,.74)),.3
    if SHOT=='f1': c=CUF[0]; q=v; b=H('bare'); return {**BAD,'sleeve':int(t<b)},(c+A3([.42-.16*q,-1.12+.20*q,.25]),c+A3([0,0,.03]),50),.25+.75*sm(t,b+.2,b+.8)*.5
    if SHOT=='f2': m=sm(t,H('move'),H('move')+1.15); return {**BAD,'sleeve':0,'arm':m},orb(4+18*v,2.55-.25*v,1.30,(.24,-.14,.86+.02*m)),.3
    if SHOT=='f3': m=sm(t,H('move'),H('move')+1.0); return {**BAD,'sleeve':0,'arm':1,'legs':m},(A3([-1.05+.5*v,-2.35,.62]),A3([.08,-.34,.44]),44),.3
    if SHOT=='f4': m=sm(t,H('move'),H('move')+.95); return {**OK,'phone':0,'talk':1,'back':m},(A3([-2.55+.2*v,-1.0+.3*v,1.08]),A3([.06,-.06,.86]),42),.3
    if SHOT=='f5': m=sm(t,H('move'),H('move')+1.0); return {**OK,'phone':m,'talk':1-sm(t,H('move')-.1,H('move')+.25)},mix((A3([-.82,-1.30,1.30]),A3([-.04,-.10,1.13]),48),(A3([-.72,-1.62,1.22]),A3([.02,-.12,1.0]),46),sm(t,H('move'),T)),.3
    if SHOT=='f6': x=sm(t,H('xray'),H('xray')+.6); state['x']=x; state['full']=1-sm(t,H('empty'),H('empty')+.55); return OK,mix(orb(-10,2.2,1.10,(.05,-.1,.80)),(A3([.30,-1.10,1.16]),A3([.0,-.07,.60]),48),sm(t,.2,1.9)*.93+.07*v),.3
    if SHOT=='f7': return OK,orb(-36+26*v,3.15,1.24,(.16,-.12,.74)),.3
    if SHOT=='f8': return OK,orb(-8+12*v,3.05-.3*v,1.20,(-.16,-.12,.80)),.3+.4*sm(t,5.5,7)
    if SHOT=='f9': q=sm(t,.0,T); return OK,mix((MON+A3([-.12,-.80,.44]),MON+A3([-.10,.10,.12]),48),(MON+A3([-.04,-.31,.24]),MON+A3([-.004,.02,.064]),50),q),.35
    if SHOT=='n1': return OK,(MON+A3([-.04,-.31,.24])+A3([-.1,-.22,.10])*v,MON+A3([-.004,.02,.064]),50),.35
    if SHOT=='n7': return OK,mix(orb(-24,2.2,1.28,(.06,-.10,.95)),orb(-10,1.45,1.27,(.00,-.10,1.10)),ez(v)),.3
    if SHOT=='l1': return OK,(MON+A3([.10-.1*v,-.44+.10*v,.30-.04*v]),MON+A3([0,.02,.066]),50),.35
    if SHOT=='l10': return OK,mix((MON+A3([.02,-.36,.28]),MON+A3([0,.02,.066]),50),orb(-12,2.0,1.30,(.18,-.18,.98)),sm(t,2.6,5.2)),.35
    if SHOT=='e1': return OK,(MON+A3([-.16+.14*v,-.46+.16*v,.32-.08*v]),MON+A3([0,.02,.066]),50),.35
    if SHOT=='e3': return OK,orb(-20+14*v,2.35-.2*v,1.25,(.22,-.2,.90)),.3+.5*sm(t,1.2,2.6)
    if SHOT=='e4': state['face']={'expression/units/caucasian/eyebrows-left-inner-up':.8,'expression/units/caucasian/eyebrows-right-inner-up':.8,'expression/units/caucasian/mouth-open':.10}; return OK,orb(-9+10*v,2.45-.22*v,1.20,(.02,-.10,.86),44),.3
    if SHOT=='e5': return OK,mix((MON+A3([-.10,-.34,.26]),MON+A3([0,.02,.066]),50),orb(-26,2.1,1.28,(.12,-.12,.95)),sm(t,1.8,4.2)*.9+.1*v),.3
    if SHOT=='z1': return OK,orb(-30+30*v,3.05-.25*v,1.22,(.16,-.12,.74)),.3
    if SHOT=='z2': return OK,orb(20-12*v,2.5,1.28,(-.18,-.1,.88)),.3
    if SHOT=='z3': state['face']={'expression/units/caucasian/mouth-corner-puller':.35+.45*sm(t,1.2,2.2)}; return OK,mix(orb(-16,2.3,1.27,(.04,-.10,.96)),orb(-6,1.55,1.27,(.0,-.10,1.08)),ez(v)),.3
if SHOT in('h8','e1','e3','e4','e5'): mood_red()
BASE=sum(ord(c) for c in SHOT)%7
# --------------------------------------------------------------- see-through body with the real pelvis and bladder
XR=SHOT=='f6'
if XR:
    R0='/tmp/claude-0/s/403302907423/scratchpad/hra/rel/v1.3/models/'; old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=R0+'VH_M_Pelvis.glb'); pel=[o for o in bpy.data.objects if o not in old and o.type=='MESH']; old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=R0+'VH_M_Urinary_Bladder.glb'); bla=[o for o in bpy.data.objects if o not in old and o.type=='MESH']
    bone=pm('bone',(.80,.74,.60),.5,.3,noise=.2,ns=300); blm=pm('bladder',(1.0,.55,.05),.3,.5,coat=.4,emit=.0); bpr=blm.node_tree.nodes['Principled BSDF']; bpr.inputs['Emission Color'].default_value=(1,.45,.03,1)
    bpy.context.view_layer.update(); rst={}
    for o in pel+bla:
        w_=np.array(o.matrix_world); X=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',X); X=X.reshape(-1,3)@w_[:3,:3].T+w_[:3,3]; o.parent=None; o.matrix_world=Matrix.Identity(4); rst[o]=X-A3([.0027,.018,.045]); o.data.materials.clear(); o.data.materials.append(bone if o in pel else blm); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        if 'spongy' in o.name: o.hide_render=True
    xs=[]
    for m in {m for o in PS.obs for m in o.data.materials}|{seatm,metal}:
        nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs['Surface'].links[0].from_socket; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(.12,.55,1,1); em.inputs['Strength'].default_value=.55 if m not in(seatm,metal) else .12; lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=.28; m1=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lw.outputs['Facing'],m1.inputs[0]); nt.links.new(tr.outputs[0],m1.inputs[1]); nt.links.new(em.outputs[0],m1.inputs[2]); m2=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(src,m2.inputs[1]); nt.links.new(m1.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],out.inputs['Surface']); xs.append(m2)
    sc.cycles.transparent_max_bounces=14
def frame(t):
    st,cam_,infl=plan(t); tt=t+BASE; st=dict(st); talk=st.pop('talk')
    f0=state['face']
    if f0:
        global pose; 
        if not hasattr(pose,'w'):
            _p=pose
            def pose(*a,**k): G,f=_p(*a,**k); f.update(state['face']); return G,f
            pose.w=1; globals()['pose']=pose
    R,P=setup(t=tt,infl=infl,talk=talk,**st)
    if XR:
        x=state['x']; Rr=R['root']; hip=(P['upperleg01.L']+P['upperleg01.R'])/2
        for m2 in xs: m2.inputs[0].default_value=.93*x
        bpr.inputs['Emission Strength'].default_value=.35*x*(1+.4*math.sin(t*6)*state['full'])
        for o,X in rst.items():
            Y=X.copy()
            if o in bla: k=state['full']; n=A3([-.004,-.012,-.033]); Y=(Y-n)*A3([1+.42*k,1+.28*k,1+1.25*k]); c=A3([0,-.022,.040]); d=(Y-c)/A3([.046,.044,.046]); l=np.linalg.norm(d,axis=1)[:,None]; Y=(Y*(1-.8*k)+.8*k*(c+(Y-c)/np.maximum(l,.2)))+n
            o.data.vertices.foreach_set('co',(Y@Rr.T+hip).astype(np.float32).ravel()); o.data.update(); o.hide_render=x<.02 or 'spongy' in o.name
    CUF[0]=(P['upperarm01.L']*.35+P['lowerarm01.L']*.65); aim(*plan(t)[1]); return R,P
def proj(X):
    cl,ct=np.array(co.location),np.array(co.rotation_euler.to_matrix()); q=(np.array(X)-cl)@ct; k=cam.lens/36; return [float(.5+k*q[0]/-q[2]),float(.5-k*q[1]/-q[2]*RX/RY),float(-q[2])]
if FR=='meta':
    M=[]
    for i in range(round(T*24)+1):
        R,P=frame(i/24); hd=P['head']; Rh=R['head']; c=lambda b,o=(0,0,0):P[b]+np.array(o)
        pts=dict(cuff=CUF[0],elbow=P['lowerarm01.L'],wrist=P['wrist.L'],heart=P['spine02']+R['spine02']@A3([.02,-.10,.07]),kneeR=P['lowerleg01.R'],kneeL=P['lowerleg01.L'],back=P['spine03']+R['spine03']@A3([0,.10,0]),chairback=(0,.15,.86),mouth=hd+Rh@A3([0,-.135,-.005]),eyes=hd+Rh@A3([0,-.13,.075]),ear=hd+Rh@A3([-.09,-.04,.04]),pelvis=(P['upperleg01.L']+P['upperleg01.R'])/2+A3([0,-.05,.06]),chest=P['spine02']+R['spine02']@A3([0,-.13,.05]),lungR=P['spine02']+R['spine02']@A3([-.085,-.11,.06]),lungL=P['spine02']+R['spine02']@A3([.085,-.11,.06]),lowback=P['spine04']+R['spine04']@A3([.0,.02,.0]),handR=P['wrist.R'],footL=P['foot.L'],footR=P['foot.R'],head=hd+Rh@A3([0,0,.17]),forearmR=(P['lowerarm01.R']+P['wrist.R'])/2,shoulderR=P['upperarm01.R'],legR=(P['upperleg01.R']+P['lowerleg01.R'])/2)
        for j in range(4): pts[f's{j}']=SCR[j]
        M.append({k:proj(v) for k,v in pts.items()})
    os.makedirs(HERE+'f/'+SHOT,exist_ok=True); json.dump(M,open(HERE+f'f/{SHOT}/meta.json','w')); print('META',SHOT,len(M))
else:
    a,b,s=(int(v) for v in FR.split(':')); out=HERE+('f/' if len(sys.argv)<6 else sys.argv[5]+'/')+SHOT; os.makedirs(out,exist_ok=True); t0=time.time(); n=0
    for i in range(a,min(b,round(T*24)+s),s):
        p=f'{out}/{i:04d}.png'
        if os.path.exists(p): continue
        frame(i/24); sc.render.filepath=p; bpy.ops.render.render(write_still=True); n+=1
    print('TIME',SHOT,n,round((time.time()-t0)/max(1,n),2))
