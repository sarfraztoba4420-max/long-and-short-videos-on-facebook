# glossy things popping in on blue. EV: ob=[[name, x, z, size, time in, {turn, y, tilt, spin, out}], ...], cam. Every object is about 2 units tall, centred, front towards -y
CM=EV['cam']
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
G_=lambda n,c,a=.28,r=.05: clay(n,c,r,1.,alpha=a)
cl=lambda c,n=None,**k: clay(n or (c if isinstance(c,str) else 'c%d'%abs(hash(c))),c,**k)
def tubeo(P_,r,m,n=60,q=12): o=Tube('t',n,m,q); o.set(spline(P_,n),r); return o.o
def ext(pts,th,m,bev=.03):      # flat outline (x,z) made solid
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,-th/2,z)) for x,z in pts]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [v.co.__setitem__(1,th/2) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.bevel(bm,geom=[e_ for e_ in bm.edges if len(e_.link_faces)==2 and e_.calc_face_angle(0)>.5],offset=bev,segments=3,profile=.5,affect='EDGES'); me=bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('x',me); sc.collection.objects.link(o); return o
def sph(r,m,loc=(0,0,0),s=(1,1,1),q=(32,20)): v,f=ball(q[0],q[1],r); o=mesh('s',A3(v)*A3(s),f,m); o.location=loc; return o
AN={}      # moving parts: name -> function(t since entry)
def O_glass(k,o):
    g=lathe([(0,-1.0),(.62,-1.0),(.68,-.96),(.84,1.0),(.80,1.0),(.645,-.84),(0,-.84)],G_('gl',(.80,.92,1),.16)); lv=o.get('lv',.62); w=lathe([(0,-.83),(.64,-.83),(.64+.155*(lv+.83)/1.84,lv),(0,lv)],clay('wt','water',.05,1.,emit=.35,alpha=.86)); return [g,w]
def O_wine(k,o): return [lathe([(0,-1.05),(.52,-1.05),(.50,-1.01),(.06,-.96),(.05,-.25),(.30,-.08),(.60,.30),(.62,.62),(.50,1.05),(.47,1.05),(.585,.62),(.565,.32),(.28,-.03),(0,-.08)],G_('gl',(.86,.93,1),.12)),lathe([(0,-.07),(.27,-.03),(.555,.32),(.578,.45),(0,.45)],clay('win',(.42,.003,.035),.08,1.,emit=.10))]
def O_mug(k,o):
    m=cl((.90,.88,.84),'mug',rough=.25,coat=.7); st=[Tube('st',26,clay('stm','white',.6,0,emit=.5,alpha=.38),8) for _ in range(3)]
    def f(t): [s.set(np.stack([(i-1)*.24+.07*np.sin(np.linspace(0,5,26)+t*3+i),0*np.linspace(0,1,26),np.linspace(.85,1.75,26)],1),.050*np.sin(np.pi*np.linspace(.02,.98,26))) for i,s in enumerate(st)]
    AN[k]=f; return [lathe([(0,-.85),(.60,-.85),(.68,-.78),(.72,.72),(.70,.76),(.64,.74),(.62,-.70),(0,-.74)],m),lathe([(0,.55),(.63,.55)],clay('cof',(.09,.030,.010),.12,.9),cap=False),tubeo([(.66,0,.42),(1.05,0,.40),(1.12,0,-.10),(.98,0,-.45),(.65,0,-.48)],.09,m)]+[s.o for s in st]
def O_cig(k,o):
    e=clay('emb',(1,.07,.005),.6,0,emit=1.0); st=Tube('st',40,clay('stm','white',.6,0,emit=.4,alpha=.35),8); a=[rot_x(lathe([(0,-1.1),(.135,-1.1),(.135,-.35),(0,-.35)],clay('flt',(.86,.40,.08),.6,.1,.4,20,.02))),rot_x(lathe([(0,-.35),(.133,-.35),(.133,.95),(0,.95)],cl('white','cwh',rough=.6,coat=0))),rot_x(lathe([(0,.95),(.128,.95),(.10,1.10),(0,1.12)],e)),st.o]
    AN[k]=lambda t:st.set(np.stack([1.10+.16*np.sin(np.linspace(0,7,40)+t*3)*np.linspace(0,1,40),0*np.linspace(0,1,40),np.linspace(.08,1.5,40)],1),.055*np.sin(np.pi*np.linspace(.03,.97,40))); return a
def rot_x(o): o.data.transform(Matrix.Rotation(math.radians(90),4,'Y')); return o
def O_pills(k,o):
    b=clay('amb',(.95,.30,.02),.08,1.,alpha=.62); w=cl('white','cap_'); L=rbox((.02,.02,.02),w); a=[lathe([(0,-1.0),(.56,-1.0),(.60,-.95),(.60,.50),(.50,.62),(.48,.62),(.55,.48),(.55,-.92),(0,-.94)],b),lathe([(0,.60),(.62,.60),(.64,.64),(.64,.98),(.60,1.02),(0,1.02)],w,f=None),lathe([(.612,-.62),(.612,.28)],clay('lab','white',.5,.2),cap=False),L]; v,f=ball(16,12,.13); g=np.random.default_rng(3); q=[]
    while len(q)<34:
        p=A3([*(g.random(2)-.5)*.95,g.uniform(-.85,-.1)]); 
        if np.hypot(p[0],p[1])<.42: q.append(p)
    B_=Batch('pl',A3(v)*A3([1,1,.55]),f,34,clay('plw',(.95,.95,.93),.3,.5)); B_.set(rots(g.random((34,2))*6),A3(q)); a.append(B_.o)
    c1=clay('cpr','btn',.15,.9); c2=clay('cpw','white',.15,.9)
    for x,z,an in((.98,-.86,.3),(1.42,-.86,-.5)): h=[(0,-.30),(.09,-.28),(.14,-.18),(.14,.0),(0,.0)]; p1=lathe(h,c1,24); p2=lathe([(0,0),(.132,0),(.132,.18),(.085,.27),(0,.29)],c2,24); e=empty((p1,p2),(x,-.15,z)); e.rotation_euler=(0,math.radians(90),an); a.append(e)
    return a
def O_heart(k,o):
    import heart2 as H; obs,root,M=H.load(False); [base(M[a],c) for a,c in(('muscle',(.62,.055,.045)),('atr',(.62,.11,.09)),('art',(.80,.02,.02)),('vein',(.02,.06,.50)),('pa',(.05,.09,.55)),('cor',(.90,.08,.03)))]; e=empty((root,)); root.scale=(.27,)*3; root.rotation_euler=(0,0,math.radians(-22)); AN[k]=lambda t:setattr(root,'scale',(.27*(1+.05*max(0,math.sin(t*7.2))**3),)*3); return [e]
def O_phone(k,o):
    a=[rbox((1.12,.12,2.1),cl('dark','ph',rough=.12,coat=1.),.055,seg=5),rbox((1.03,.02,2.0),clay('scr',tuple(o.get('scr',(.75,.02,.02))),.3,.8,emit=.55),.045,(0,-.058,0),seg=4)]; tx=clay('ptx','white',.4,.2,emit=1.); a.append(text(o.get('txt','911'),o.get('ts',.52),tx,(0,-.085,.30),ext=.012)); g=clay('pgr','green',.3,.6,emit=.7); a.append(lathe([(0,0),(.20,0),(.20,.03),(0,.03)],g)); a[-1].rotation_euler=(math.pi/2,0,0); a[-1].location=(0,-.07,-.52); AN[k]=lambda t:setattr(a[-1],'scale',((1+.10*math.sin(t*9)) if o.get('txt','911')=='911' else 1e-4,)*2+(1,)); return a
def O_dumb(k,o):
    d=cl('dark','dmb',rough=.35,coat=.4); a=[rot_x(lathe([(0,-.9),(.10,-.9),(.10,.9),(0,.9)],chrome()))]
    for s in(1,-1):
        for x,r in((.62,.56),(.86,.46)): L=rot_x(lathe([(0,-.11),(r-.06,-.11),(r,-.06),(r,.06),(r-.06,.11),(0,.11)],d,8)); L.location=(s*x,0,0); L.data.polygons.foreach_set('use_smooth',[False]*len(L.data.polygons)); a.append(L)
    return a
def puff(A,B,m,nq=20):      # a rounded crescent: outer edge A, inner edge B, same number of points
    V=[]; q=np.linspace(0,2*np.pi,nq+1)[:-1]
    for a,b in zip(A3(A),A3(B)): c=(a+b)/2; h=(a-b)/2; w=np.linalg.norm(h); th=min(.30,w*.95); V+=[(c[0]+h[0]*math.cos(x),th*math.sin(x),c[1]+h[1]*math.cos(x)) for x in q]
    n=len(A); return mesh('puff',V,[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(n-1) for j in range(nq)],m)
def O_moon(k,o):
    A=[(math.cos(x),math.sin(x)) for x in np.linspace(math.radians(50.1),math.radians(309.9),60)]; B=[(.5+.78*math.cos(x),.78*math.sin(x)) for x in np.linspace(math.radians(79.5),math.radians(280.5),60)]; 
    m=clay('moon',(1,.74,.18),.35,.5,emit=.35); a=[puff(A,B,m)]; z=clay('zz','white',.4,.3,emit=.4); a+=[text('Z',s,z,(x,-.1,y),ext=.05) for s,x,y in((.55,.75,.05),(.40,1.15,.55),(.28,1.42,.95))]; AN[k]=lambda t:[setattr(q,'location',(x+.05*math.sin(t*2+i),-.1,y+.07*math.sin(t*2.4+i))) for i,(q,(x,y)) in enumerate(zip(a[1:],((.75,.05),(1.15,.55),(1.42,.95))))]; return a
def O_shoe(k,o):
    from human import pack,Body,macro,toB
    B=Body(macro('male','caucasian'),shoes=o.get('sh','shoes03'),teeth=False); q=[p for p in B.parts if p['kind']=='shoes'][0]; V=toB(B.fit(q['meta'],q['a'],B.V))*7.2; F=[tuple(int(i) for i in f) for f in q['F']]; c=V[V[:,0]>0].mean(0); V=(V-c); col=clay('shoe',tuple(o.get('col',(.02,.30,.75))),.4,.4,.15,20,.02); seta_=None; O_=mesh('shoe',V,F,col); z0=V[:,2].min(); attrmix(col,'sole',(.92,.92,.92)); seta(O_,'sole',np.maximum(ss(V[:,2],z0+.30,z0+.26),ss(V[:,2],z0+.95,z0+1.0))); e=empty((O_,)); [setattr(O_,'rotation_euler',(0,0,math.radians(o.get('yaw',62))))]; O_.location=(.4 if o.get('pair',1) else 0,0,0); 
    keep=[f for f in F if all(V[i,0]>-1.0 for i in f)]
    me=bpy.data.meshes.new('sh1'); me.from_pydata(V.tolist(),[],keep); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(col); O_.data=me; seta(O_,'sole',np.maximum(ss(V[:,2],z0+.30,z0+.26),ss(V[:,2],z0+.95,z0+1.0))); return [e]
def O_tape(k,o):
    y=clay('tp',(1,.62,.02),.4,.4); d=cl('dark','tpd',rough=.6,coat=0); n=220; th=np.linspace(0,2*np.pi*2.6,n); r=.62+.035*th/ (2*np.pi)*2; C=[(r_*math.cos(a),r_*math.sin(a)) for r_,a in zip(r,th)]; e=C[-1]; dx,dz=C[-1][0]-C[-2][0],C[-1][1]-C[-2][1]; L_=math.hypot(dx,dz); C+=[(e[0]+dx/L_*s,e[1]+dz/L_*s+.05*math.sin(s*3)) for s in np.linspace(.03,2.0,60)]; C=A3(C); V=np.concatenate([np.stack([C[:,0],0*C[:,0]+w,C[:,1]],1) for w in(-.24,.24)]); m=len(C); a=[mesh('tp',V,[(i,i+1,m+i+1,m+i) for i in range(m-1)],y)]; md=a[0].modifiers.new('s','SOLIDIFY'); md.thickness=.015; T_=np.gradient(C,axis=0); N_=np.stack([T_[:,1],-T_[:,0]],1)/np.linalg.norm(T_,axis=1)[:,None]; tv=[];tf=[]
    for i in range(4,m-1,5):
        ln=.24 if i%25 else .40; j=len(tv); p=C[i]+N_[i]*.018; q=T_[i]/np.linalg.norm(T_[i])*.014
        tv+=[(p[0]-q[0],-.24,p[1]-q[1]),(p[0]+q[0],-.24,p[1]+q[1]),(p[0]+q[0],-.24+ln,p[1]+q[1]),(p[0]-q[0],-.24+ln,p[1]-q[1])]; tf.append((j,j+1,j+2,j+3))
    a.append(mesh('tk',tv,tf,d)); return a
def O_can(k,o): return [lathe([(0,-1.0),(.42,-1.0),(.56,-.88),(.56,.78),(.44,.95),(0,.95)],clay('can'+k,o.get('col','btn'),.18,.9)),lathe([(.44,.95),(.46,.97),(.44,.99),(.40,.93),(0,.92)],chrome()),lathe([(.563,-.35),(.563,.35)],clay('cnw'+k,o.get('col2','white'),.3,.6),cap=False),*([o_t(o['lab'],o.get('ls',.34))] if 'lab' in o else []),*([o_b()] if o.get('bolt') else []),lathe([(0,-1.01),(.42,-1.01),(.45,-.99),(.42,-.97)],chrome())]
def O_plate(k,o):
    a=[lathe([(0,-.05),(.75,-.05),(1.2,.10),(1.2,.13),(.72,0),(0,0)],cl('white','plw_',rough=.15,coat=.9))]; g=np.random.default_rng(2)
    a+=broc(-.45,.25,.62)+broc(-.65,-.15,.5)+broc(-.2,.5,.5); eg=clay('eg',(.96,.96,.93),.2,.8); v,f=ball(40,14,1); v=A3(v); an=np.arctan2(v[:,1],v[:,0]); a.append(mesh('eg',v*A3([.42,.36,.05])*(1+.14*np.sin(an*3+1)+.07*np.sin(an*5))[:,None]+A3([.42,-.35,.05]),f,eg)); a.append(sph(.155,clay('yk',(1,.48,.01),.12,1.),(.42,-.35,.10),(1,1,.7))); a+=bread(.45,.38,.42)
    e=empty(a); e.rotation_euler=(math.radians(o.get('lean',58)),0,0); e.scale=(1.05,)*3; return [e]
def broc(x,y,s):
    m1=clay('brs',(.38,.62,.16),.4,.4) if 'brs' not in bpy.data.materials else bpy.data.materials['brs']; m2=bpy.data.materials.get('brf') or clay('brf',(.03,.33,.05),.5,.3,1.,16,.06); g=np.random.default_rng(int(abs(x*100)+7)); st=lathe([(0,0),(.13*s,0),(.11*s,.35*s),(.20*s,.50*s),(0,.5*s)],m1,16); st.location=(x,y,0); v,f=ball(14,10,1); q=[(x+.27*s*math.cos(a)*(r>0),y+.27*s*math.sin(a)*(r>0),.62*s+(.14*s if r==0 else 0)) for r,a in [(0,0)]+[(1,i*math.pi/3) for i in range(6)]]; B_=Batch('br',A3(v)*.23*s,f,len(q),m2); B_.set(np.tile(np.eye(3),(len(q),1,1)),A3(q)); return [st,B_.o]
def O_broc(k,o): a=broc(0,0,2.3); e=empty(a); e.location=(0,0,-1.0); return [empty((e,))]
def slab(s,m1,m2,d):
    w=[(-.5,-.5),(.5,-.5),(.5,.12),(.60,.30),(.52,.50),(.30,.60),(0,.62),(-.30,.60),(-.52,.50),(-.60,.30),(-.5,.12)]; p=spline(A3([(a,b,0) for a,b in w+w[:1]]),70)[:-1,:2]*s; return [ext([tuple(q) for q in p],d,m1,.04*s),ext([tuple(q) for q in p*.90],d+.012*s,m2,.02*s)]
def bread(x,y,s): m1=bpy.data.materials.get('crs') or clay('crs',(.45,.17,.035),.6,.1,.3,14,.02); m2=bpy.data.materials.get('crm') or clay('crm',(.95,.72,.42),.7,0,.7,22,.02); a=slab(s,m1,m2,.22*s); [setattr(o,'rotation_euler',(-math.pi/2,0,.3)) or setattr(o,'location',(x,y,.08)) for o in a]; return a
def O_bread(k,o): return slab(1.75,clay('crs',(.45,.17,.035),.6,.1,.3,14,.02),clay('crm',(.95,.72,.42),.7,0,.7,14,.03),.42)
def O_scale(k,o):
    a=[rbox((2.2,2.0,.22),clay('scw','teal',.18,.9),.10,seg=5),rbox((1.9,1.12,.03),clay('scg',(.92,.95,.97),.3,.6),.012,(0,-.34,.115),seg=3),rbox((.9,.42,.02),cl('dark','scd',rough=.1,coat=1.),.02,(0,.62,.115))]; tm=clay('sct',(.25,.95,1),.4,0,emit=1.6); a.append(text(o.get('txt','182'),.34,tm,(0,.62,.135),(0,0,0),ext=.004)); e=empty(a); e.rotation_euler=(math.radians(o.get('lean',48)),0,0); return [e]
def O_tube_(k,o):
    a=[lathe([(0,-1.1),(.16,-1.08),(.25,-.95),(.27,-.8),(.27,.9),(.25,.9),(.25,-.8),(.22,-.93),(0,-1.04)],G_('gl',(.85,.93,1),.10)),lathe([(0,-1.09),(.165,-1.075),(.257,-.95),(.278,-.8),(.278,.35),(0,.35)],clay('bld',(.36,.003,.010),.10,1.,emit=.04)),lathe([(0,.80),(.30,.80),(.32,.84),(.32,1.18),(.29,1.22),(0,1.22)],clay('tcp','purple',.3,.6))]; return a
def O_note(k,o):
    a=[rbox((1.6,.14,2.0),clay('nbk','btn',.35,.4),.05),rbox((1.5,.10,1.9),cl('white','pg',rough=.6,coat=0),.02,(.03,-.05,0))]; ln=clay('nln',(.45,.62,.85),.7,0); a+=[rbox((1.25,.01,.014),ln,.002,(.05,-.105,.62-i*.27),seg=1) for i in range(6)]; a+=[text(s_,.27,cl('dark','ink'),(.05,-.112,z),ext=.004) for s_,z in o.get('tx',[['WAIST',.55],['DAY 1',.02]])]; a+=[o2 for z in np.linspace(-.85,.85,9) for o2 in [ringo(-.80,-.02,z)]]; return a
def ringo(x,y,z): q=np.linspace(0,2*np.pi,30); o=Tube('rg',30,bpy.data.materials.get('chr') or chrome(),8); o.set(np.stack([x+.09*np.cos(q),y+.11*np.sin(q),z+0*q],1),.018); return o.o
def O_bolt(k,o): a=ext([(-.05,1.05),(.55,1.05),(.18,.25),(.62,.25),(-.38,-1.1),(-.05,-.12),(-.52,-.12)],.34,clay('blt','yel',.25,.7,emit=.35),.05); AN[k]=lambda t:setattr(a,'rotation_euler',(0,.10*math.sin(t*22)*math.exp(-((t%1.2)-.2)**2*30),0)); return [a]
def O_nail(k,o): return [lathe([(0,-1.1),(.035,-.95),(.075,-.75),(.075,.92),(.24,.95),(.24,1.03),(0,1.05)],chrome(),28)]
def O_x(k,o): m=clay('xx','btn',.2,.7,emit=.25); a=[rbox((2.0,.34,.42),m,.12,seg=5) for _ in(0,1)]; a[0].rotation_euler=(0,math.radians(45),0); a[1].rotation_euler=(0,math.radians(-45),0); return a
def O_ok(k,o): t_=tubeo([(-.75,0,.0),(-.25,0,-.55),(.85,0,.65)],.17,clay('okk','green',.2,.7,emit=.25),60,16); return [t_,sph(.17,bpy.data.materials['okk'],(-.75,0,0)),sph(.17,bpy.data.materials['okk'],(.85,0,.65))]
def O_txt(k,o): return [text(o['s'],o.get('ts',1.),clay('tx3',tuple(o.get('col',C['yel'])),.25,.7,emit=.30),(0,0,0),ext=.10)]
def O_pace(k,o):      # a whole pacemaker: smooth metal capsule, dark ring, small hooks at one end
    m=chrome('pm',(.72,.75,.80),.20); a=[lathe([(0,-1.0),(.10,-.99),(.22,-.93),(.27,-.80),(.27,.72),(.22,.86),(.10,.92),(0,.93)],m),lathe([(.275,.20),(.282,.22),(.282,.34),(.275,.36)],clay('pmr','dark',.3,.5),cap=False)]
    for i in range(4):
        q=i*math.pi/2+.4; h=Tube('hk',18,chrome('hk',(.85,.70,.35),.2),8); u=np.linspace(0,1,18); r=.10+.42*np.sin(u*2.2); z=-.95-.40*np.sin(u*3.0); h.set(np.stack([r*math.cos(q),r*math.sin(q),z],1),.030); a.append(h.o)
    e=empty(a); e.rotation_euler=(0,math.radians(o.get('lean',35)),0); return [e]
def O_plug(k,o):      # the two-disc plug that closes a hole: woven metal mesh
    m=chrome('pg',(.45,.48,.54),.25); a=[]
    for x,R in((-.26,1.0),(.26,.85)):
        for sg in(1,-1):
            for i in range(22):
                u=np.linspace(.12,1,26); q=i*2*math.pi/22+sg*u*1.5; h=Tube('w',26,m,5); h.set(np.stack([x+.10*np.sign(x)*np.sqrt(np.maximum(0,1-u**2)),R*u*np.cos(q),R*u*np.sin(q)],1),.016); a.append(h.o)
        q=np.linspace(0,2*np.pi,60); h=Tube('rm',60,m,6); h.set(np.stack([x+0*q,R*np.cos(q),R*np.sin(q)],1),.024); a.append(h.o)
    a.append(lathe([(.0,-.30),(.24,-.30),(.24,.30),(0,.30)],m)); a[-1].rotation_euler=(0,math.radians(90),0)
    e=empty(a); e.rotation_euler=(math.radians(8),0,math.radians(o.get('yaw',58))); return [e]
def O_ball(k,o): return [sph(.9,clay('bl'+k,o.get('c','water'),.12,.9,emit=.1))]
def O_drop(k,o): return [lathe([(max(0,p[0]),p[1]) for p in spline(A3([(0,-.9,0),(.35,-.82,0),(.60,-.55,0),(.66,-.22,0),(.52,.18,0),(.26,.62,0),(.08,.95,0),(0,1.08,0)]),60)[:,:2].tolist()],clay('dr'+k,o.get('c','water'),.06,1.,emit=.22))]
def O_oil(k,o): return [sph(.95,clay('oil',(1,.58,.04),.07,1.,emit=.22))]
def O_jug(k,o): return O_drop(k,o)
def O_key(k,o): return [keyobj(clay('ky','purple',.18,.85,emit=.12))]
def keyobj(m): q=np.linspace(0,2*np.pi,50); r=Tube('kr',50,m,14); r.set(np.stack([-.62+.36*np.cos(q),0*q,.36*np.sin(q)],1),.115); return empty((r.o,rot_x(lathe([(0,-.30),(.11,-.30),(.11,1.05),(.08,1.10),(0,1.10)],m,20)),rbox((.16,.16,.34),m,.03,(.92,0,-.20)),rbox((.16,.16,.26),m,.03,(.62,0,-.17))))
def O_cube(k,o): return [rbox((1.3,)*3,clay('cb','white',.35,.5,.35,30,.03,emit=.12),.12,seg=5)]
def O_brain(k,o): return []
def O_toilet(k,o):
    m=clay('toi','white',.12,.9); b=lathe([(0,-1.0),(.34,-1.0),(.36,-.90),(.24,-.60),(.30,-.38),(.56,-.10),(.62,.10),(.60,.16),(.50,.16),(.46,.05),(.30,-.22),(0,-.30)],m,48); b.scale=(1,1.18,1); b.location=(0,-.25,0); w=lathe([(0,-.06),(.40,-.06)],clay('tw','water',.05,1.,emit=.2),40); w.scale=(1,1.18,1); w.location=(0,-.25,0); s_=Tube('seat',60,clay('tse',(.80,.84,.90),.15,.9),14); a=np.linspace(0,2*np.pi,60); s_.set(np.stack([.55*np.cos(a),-.25+.65*np.sin(a),0*a+.18],1),.075); return [b,w,s_.o,rbox((1.35,.46,1.0),m,.09,(0,.62,.66),seg=5),rbox((1.45,.54,.13),m,.05,(0,.62,1.20),seg=4),rbox((.22,.10,.07),chrome(),.03,(.42,.37,.98))]
def O_dna(k,o):
    n=90; u=np.linspace(-1.15,1.15,n); q=u*4.2; A_=Tube('d1',n,clay('dn1','purple',.2,.8,emit=.1),14); B_=Tube('d2',n,clay('dn2','teal',.2,.8,emit=.08),14); A_.set(np.stack([.42*np.cos(q),.42*np.sin(q),u],1),.085); B_.set(np.stack([-.42*np.cos(q),-.42*np.sin(q),u],1),.085); L=[A_.o,B_.o]; cs=[clay('dr%d'%i,c,.25,.7) for i,c in enumerate(('yel','btn','green','water'))]
    for i,z in enumerate(np.linspace(-1.05,1.05,13)): a=z*4.2; p=A3([.42*math.cos(a),.42*math.sin(a),z]); L+=[vtube([tuple(p),tuple(p*A3([.5,.5,1])),(0,0,z)],.05,cs[i%4],8,10).o,vtube([(0,0,z),tuple(p*A3([-.5,-.5,1])),tuple(p*A3([-1,-1,1]))],.05,cs[(i+2)%4],8,10).o]
    e=empty(L); AN[k]=lambda t:setattr(e,'rotation_euler',(0,0,t*1.3)); return [e]
def O_band(k,o):
    m=clay('ban',(.93,.60,.36),.5,.2); e=empty((pillmesh(2.3,.72,.10,m),rbox((.72,.60,.06),clay('pad',(.97,.86,.72),.7,0),.03,(0,-.06,0)),*[sph(.028,bpy.data.materials.get('bh') or clay('bh',(.70,.38,.20),.6,0),(s*(.62+.17*i),-.055,z)) for s in(1,-1) for i in(0,1,2) for z in(-.14,.14)])); e.rotation_euler=(0,math.radians(-28),0); return [e]
def pillmesh(w,h,d,m):
    v,f=pillm(w,h,d,.04,m) if False else (None,None); return rbox((w,d,h),m,.049,seg=5)
def o_t(s,ts): q=text(s,ts,clay('labt',(.02,.02,.03),.4,.2),(0,-.575,0),ext=.010); return q
def o_b(): a=ext([(x*.34,z*.34) for x,z in((-.05,1.05),(.55,1.05),(.18,.25),(.62,.25),(-.38,-1.1),(-.05,-.12),(-.52,-.12))],.05,clay('bltc','yel',.25,.7,emit=.45),.01); a.location=(0,-.575,.0); return a
def O_car(k,o):
    m=clay('car'+k,o.get('col','btn'),.12,1.); gl=clay('cgl'+k,(.10,.22,.34),.06,1.); wh=clay('wh'+k,(.03,.03,.035),.5,.2); a=[]
    body=[(-1.15,-.28),(-1.18,.02),(-1.08,.14),(-.72,.19),(-.42,.55),(-.30,.60),(.38,.60),(.50,.55),(.82,.20),(1.10,.10),(1.18,-.02),(1.18,-.28)]
    cab=[(-.60,.21),(-.37,.51),(-.28,.54),(.02,.54),(.02,.21)]; cab2=[(.09,.21),(.09,.54),(.35,.54),(.45,.51),(.70,.21)]; q=ext(body,1.0,m,.09); a.append(q); a+=[ext(cab,1.03,gl,.02),ext(cab2,1.03,gl,.02)]
    for x in(-.68,.70):
        for y in(-.46,.46): w=lathe([(0,-.10),(.20,-.10),(.25,-.06),(.25,.06),(.20,.10),(0,.10)],wh,30); w.rotation_euler=(math.radians(90),0,0); w.location=(x,y,-.28); a.append(w); h=lathe([(0,-.11),(.13,-.11),(.13,.11),(0,.11)],clay('hub'+k,(.75,.78,.82),.2,.8),24); h.rotation_euler=(math.radians(90),0,0); h.location=(x,y,-.28); a.append(h)
    a+=[sph(.075,clay('hl'+k,(1,.92,.55),.1,1.,emit=1.2),(1.17,y,.0),(.5,1,1)) for y in(-.33,.33)]; return a
OB=[]
for i,q in sorted(enumerate(EV['ob']),key=lambda w:w[1][0]!='heart'):
    n,x,z,s,t0=q[:5]; o=q[5] if len(q)>5 else {}; P_=globals()['O_'+n](f'{n}{i}',o); e=empty(P_); OB.append((i,e,x,z,s,t0,o,f'{n}{i}'))
keyl(tuple(EV.get('lt',(0,0,0))),EV.get('ls',1.3),EV.get('lk',.95)); CF=Confetti() if 'conf' in EV else None
def pose(t):
    R={}
    for i,e,x,z,s,t0,o,k in OB:
        a=back((t-t0)/.42) if t0>0 else 1.; 
        if 'out' in o: a*=1-sm(t,o['out'],o['out']+.25)
        tt=max(0,t-t0); e.scale=(max(1e-4,s*a),)*3; e.location=(x+o.get('dx',0)*sm(tt,.2,1.2),o.get('y',0),z+.06*s*math.sin(t*2.1+i*1.7)+(1-min(1,a))*-.5); e.rotation_euler=(math.radians(o.get('lean_',0)),math.radians(o.get('tilt',0)+3*math.sin(t*1.6+i)),math.radians(o.get('turn',-18)+o.get('spin',14)*math.sin(t*.9+i*.8)+(1-min(1,a))*120)); R[f'o{i}']=(x,0,z); R[f'u{i}']=(x,0,z+1.15*s); R[f'd{i}']=(x,0,z-1.25*s)
        if k in AN: AN[k](t)
    if CF: CF.set(t-EV['conf'],tuple(EV.get('cc',(0,0,0))))
    view(t); return R
run(pose)
