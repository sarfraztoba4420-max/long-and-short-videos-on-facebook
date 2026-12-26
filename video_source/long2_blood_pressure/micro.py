exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/base3.py').read()); HR=1.15
if SHOT=='glom':      # one kidney filter: a knot of capillaries inside its cup, scarring as high pressure batters it
    rnd=random.Random(11); red=mat('cap',(.70,.03,.035),.28,.7,.25,5,bd=.05,emit=.10); scar=mat('scar',(.66,.60,.52),.6,.2,.8,5,bd=.08); capg=glass('bowman',(.95,.62,.45),.75,.30,.03); art=mat('aff',(.72,.05,.04),.3,.6,.3,4); tub=mat('tub',(.86,.60,.42),.4,.5,.35,5,bd=.06); pod=mat('pod',(.86,.66,.80),.4,.5)
    LO=[]     # capillary loops leaving and returning to the stalk
    for i in range(34):
        z=1-2*(i+.5)/34; a=i*2.39996; d=A3([math.sqrt(1-z*z)*math.cos(a),math.sqrt(1-z*z)*math.sin(a),z]); s=np.cross(d,(.2,.5,.8)); s/=np.linalg.norm(s); v=np.cross(d,s); r=1.42+rnd.uniform(-.12,.12); w_=.34+rnd.random()*.12; st=A3([0,0,1.15])
        pts=[st*.6+d*.15,d*.62+s*w_*.7+st*.12,d*(r*.92)+s*w_*1.05,d*r+v*.22,d*(r*.92)-s*w_*1.05,d*.60-s*w_*.7+v*.25+st*.12,st*.6+d*.2-v*.1]; pts=[p+A3([rnd.uniform(-.09,.09) for _ in range(3)]) for p in pts]; c=spline(pts,46); T_=Tube('l',46,red if i%5 not in(1,3) else red,12); LO.append((T_,c,i%5 in(1,3) or i%7==0,rnd.random()))
    for q in LO:
        if q[2]: q[0].o.data.materials[0]=red.copy()
    nA,nB=72,30; TH=np.linspace(.0,math.radians(118),nB+1); V=A3([(2.08*math.sin(h)*math.cos(2*math.pi*k/nA),2.08*math.cos(h),2.08*math.sin(h)*math.sin(2*math.pi*k/nA)) for h in TH for k in range(nA)]); mesh('cup',V,[(a*nA+k,a*nA+(k+1)%nA,(a+1)*nA+(k+1)%nA,(a+1)*nA+k) for a in range(nB) for k in range(nA)],mat('cupin',(.80,.52,.40),.45,.5,.35,5,bd=.05)); rm=Tube('rim',nA+1,mat('rim',(.90,.66,.50),.35,.6),10); h=TH[-1]; rm.set([(2.08*math.sin(h)*math.cos(2*math.pi*k/nA),2.08*math.cos(h),2.08*math.sin(h)*math.sin(2*math.pi*k/nA)) for k in range(nA+1)],.055)
    t1=Tube('a',30,art,18); t1.set(spline([(1.9,.3,3.6),(1.0,.2,2.8),(.35,.05,2.1),(.10,0,1.2)],30),.30); t2=Tube('b',30,art,18); t2.set(spline([(-1.9,.3,3.5),(-1.0,.2,2.8),(-.30,.05,2.1),(-.05,0,1.2)],30),.21); t3=Tube('t',40,tub,20); t3.set(spline([(0,0,-1.85),(.1,.05,-2.4),(.7,.1,-3.0),(.3,.2,-3.7),(1.2,.3,-4.4)],40),np.linspace(.42,.30,40))
    light((-6,-9,7),620,3,(1,.94,.9)); light((7,-6,-2),220,4,(.7,.8,1)); light((2,6,5),300,3,(.5,.65,1)); BG.inputs['Color'].default_value=(.030,.008,.012,1)
    def pose(t):
        k=sm(t,EV['scar'],T-.1); p=float(wave(t*HR))
        for T_,c,s_,r in LO:
            q=np.clip((k*1.5-r*.5),0,1) if s_ else 0; T_.set(c*(1-.10*q),.165*(1+.10*p*(1-q))*(1-.42*q)*(1+.0*c[:,0]))
            if s_:
                I=P(T_.o.data.materials[0]); I['Base Color'].default_value=(.70+.02*q,.03+.60*q,.035+.50*q,1); I['Emission Strength'].default_value=.10*(1-q); I['Roughness'].default_value=.28+.4*q
        u=t/T; a=math.radians(-22+30*u); r=10.6-2.2*sm(u); aim((r*math.sin(a),-r*math.cos(a),1.3-.5*u),(0,0,.1),46); return dict(tuft=(0,-1.4,0),aff=(1.0,.2,2.8))
if SHOT=='eye':
    K=100.0; import re; old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=HRA+'v1.4/models/3d-vh-m-eye-l.glb'); bpy.context.view_layer.update(); O={}
    for o in [o for o in bpy.data.objects if o not in old]:
        n=o.name.replace('VH_M_','')
        if o.type=='MESH': w_=np.array(o.matrix_world); X=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',X); O[n]=(X.reshape(-1,3)@w_[:3,:3].T+w_[:3,3],[tuple(p.vertices) for p in o.data.polygons])
        bpy.data.objects.remove(o)
    c0=O['sclera_L'][0].mean(0); L=lambda X:(X-c0)*K; sclm=mat('scl',(.90,.86,.82),.25,.8,.15,4,bd=.05,col2=(.86,.72,.68),cs=1.4); irm=mat('iris',(.05,.16,.30),.3,.6,.9,9,bd=.08,col2=(.12,.30,.42),cs=5); corg=glass('cor',(.75,.90,1),.40,.18,.0); ret=mat('ret',(.75,.18,.08),.4,.4,.2,4,emit=.25,ec=(1,.25,.08)); lens=glass('lens',(.9,.95,1),.6,.35,.05); blk=mat('pup',(.001,.001,.002),.9,0,spec=0); print({n:(L(v).min(0).round(2).tolist(),L(v).max(0).round(2).tolist()) for n,(v,f) in O.items() if n in('sclera_L','cornea_L','iris_L','lens_L','retina_L','optic_disc_L','macula_lutea_L')})
    cutx=lambda V,F,x0:[f for f in F if not(min(V[i][0] for i in f)>x0)]
    ir=L(O['iris_L'][0]); ic=(ir.max(0)+ir.min(0))/2
    for n,m in(('sclera_L',sclm),('iris_L',irm),('cornea_L',corg)): V,F=O[n]; mesh(n,L(V),F,m)
    V,F=ball(30,16,1); mesh('pupil',A3(V)*A3([.27,.04,.27])+ic+A3([0,.03,0]),F,blk)
    dsk=L(O['optic_disc_L'][0]).mean(0); mac=L(O['macula_lutea_L'][0]).mean(0); art=mat('ra',(.65,.02,.02),.3,.6,emit=.2); rnd=random.Random(2)
    rv=mat('cv',(.70,.05,.04),.3,.6); Rs=1.225; cS=A3([.045,.16,-.04])
    for k in range(26):      # fine surface vessels on the white of the eye
        a=2*math.pi*k/26+rnd.uniform(-.1,.1); q=[]; h=math.radians(rnd.uniform(78,92)); e=math.radians(rnd.uniform(40,54))
        for z in np.linspace(0,1,24): a+=rnd.uniform(-.07,.07); b=h+(e-h)*z; q.append(cS+A3([math.sin(b)*math.cos(a)*1.0,-math.cos(b)*.93,math.sin(b)*math.sin(a)])*Rs)
        Tube('cv',24,rv,6).set(q,np.linspace(.011,.003,24))
    light((-5,-7,5),240,3,(1,.96,.92)); light((6,-3,2),160,3,(.7,.82,1)); light((2,5,5),140,3,(.5,.65,1)); BG.inputs['Color'].default_value=(.010,.012,.026,1)
    def pose(t): u=(t/T)**1.5; q0=ic+A3([-2.2,-5.6,1.3]); q1=ic+A3([-.02,-.62,.02]); p_=q0+(q1-q0)*sm(u); aim(p_,ic*(sm(u))+A3([0,.0,0])*(1-sm(u)),46); return dict(pupil=ic)
if SHOT=='fundus':    # looking at the back of the eye: optic disc on the nose side, macula beside it, arteries thin and bright, veins wider and darker
    rnd=random.Random(8); R=11.0; surf=lambda x,y:R-np.sqrt(np.maximum(R*R-x*x-y*y,1))            # gentle bowl; camera looks along +y in scene, so (x, depth, z)
    N=90; g=np.linspace(-9.2,9.2,N); XX,ZZ=np.meshgrid(g,g); V=np.stack([XX.ravel(),-surf(XX,ZZ).ravel(),ZZ.ravel()],-1); F=[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(N-1) for i in range(N-1)]
    ret=mat('ret',(.62,.13,.035),.34,.5,.12,2.5,bd=.08,col2=(.48,.075,.02),cs=.9,emit=.0); mesh('retina',V,F,ret); dc=A3([3.3,.25]); mc=A3([-1.55,-.15]); at=lambda x,z,h=0:(x,-float(surf(np.float64(x),np.float64(z)))-h,z)
    nt=ret.node_tree; pb=nt.nodes['Principled BSDF']; src=pb.inputs['Base Color'].links[0].from_socket; tc=nt.nodes.new('ShaderNodeTexCoord'); vd=nt.nodes.new('ShaderNodeVectorMath'); vd.operation='DISTANCE'; vd.inputs[1].default_value=at(*mc); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.15; mr.inputs['From Max'].default_value=1.9; mr.inputs['To Min'].default_value=.38; mr.inputs['To Max'].default_value=1; mr.interpolation_type='SMOOTHSTEP'; ml=nt.nodes.new('ShaderNodeVectorMath'); ml.operation='SCALE'; nt.links.new(tc.outputs['Object'],vd.inputs[0]); nt.links.new(vd.outputs['Value'],mr.inputs['Value']); nt.links.new(src,ml.inputs[0]); nt.links.new(mr.outputs['Result'],ml.inputs['Scale']); nt.links.new(ml.outputs['Vector'],pb.inputs['Base Color'])
    def patch(cx,cz,rx,rz,ang,m,h0,dome,edge=None,n=64,rr=9):     # a soft-edged patch lying on the curved retina
        V=[at(cx,cz,h0+dome)]
        for j in range(1,rr+1):
            for k in range(n):
                a=2*math.pi*k/n; q=j/rr; e=(1 if edge is None else 1+edge(a)*q); x,z=rx*q*e*math.cos(a),rz*q*e*math.sin(a); V.append(at(cx+x*math.cos(ang)-z*math.sin(ang),cz+x*math.sin(ang)+z*math.cos(ang),h0+dome*(1-q**2)-.03*(q>.99)))
        return V,[(0,1+k,1+(k+1)%n) for k in range(n)]+[(1+(j-1)*n+k,1+j*n+k,1+j*n+(k+1)%n,1+(j-1)*n+(k+1)%n) for j in range(1,rr) for k in range(n)]
    dm=mat('disc',(.92,.52,.24),.4,.4,.15,4,emit=.10,ec=(1,.6,.3)); cp=mat('cup',(1,.86,.62),.4,.4,emit=.18); V2,F2=patch(*dc,.80,.92,0,dm,.012,.02); mesh('d',V2,F2,dm); V2,F2=patch(dc[0]-.10,dc[1],.34,.40,0,cp,.036,.012); mesh('c',V2,F2,cp)
    am=mat('artery',(.80,.05,.03),.25,.7,emit=.06); vm=mat('vein',(.33,.012,.025),.28,.7); VS=[]
    def grow(x,z,a,L_,r,vein,depth,bend):
        n=26; P_=[(x,z)]; 
        for i in range(n): a+=bend/n+rnd.uniform(-.05,.05); x+=math.cos(a)*L_/n; z+=math.sin(a)*L_/n; P_.append((x,z))
        c=A3([at(px,pz,.03 if vein else .06) for px,pz in P_]); r1=r*.62; T_=Tube('v',n+1,vm if vein else am,10); VS.append((T_,c,np.linspace(r,r1,n+1),vein,rnd.random()))
        if depth: 
            for s in(1,-1): grow(x,z,a+s*rnd.uniform(.28,.55),L_*rnd.uniform(.62,.8),r1*rnd.uniform(.72,.86),vein,depth-1,-s*rnd.uniform(.1,.5))
        if depth>1: k=n//2; px,pz=P_[k]; s=rnd.choice((-1,1)); grow(px,pz,a+s*.9,L_*.5,r*.45,vein,depth-2,-s*.5)
    for vein,da,r in((0,0,.105),(1,.16,.150)):       # upper and lower arcades sweep around the macula; shorter branches go toward the nose
        for a,b,l in((2.15-da,1.15,3.9),(-2.10+da,-1.15,3.9),(.75+da,-.35,2.5),(-.80-da,.35,2.5)): grow(dc[0]+.25*math.cos(a),dc[1]+.25*math.sin(a),a,l,r,vein,3,b)
    hm=mat('hemo',(.30,.004,.008),.3,.6,.3,6); cw=mat('cot',(.98,.90,.74),.6,.2,.5,5,emit=.08); HE=[]; V3,F3=ball(22,12,1)
    SP=[(-.4,1.75),(.9,2.35),(-2.3,2.15),(2.05,1.80),(-3.3,1.2),(1.5,-1.30),(.2,-1.55),(-1.0,-1.25),(-1.9,-1.55),(-3.2,-.85),(-1.4,1.35),(-2.95,1.75),(1.2,1.55),(.6,-1.05)]
    for i,(x,z) in enumerate(SP):      # flame-shaped bleeds and soft pale spots along the arcades
        b=math.atan2(z-dc[1],x-dc[0]); soft=i%4==3; k=rnd.uniform(.75,1.25); sd=i*3.7; fl=(lambda a:.16*noise.noise(Vector((math.cos(a)*1.5+sd,math.sin(a)*1.5,0)))*2) if soft else (lambda a:(.34*noise.noise(Vector((a*4.2+sd,sd,0)))+.22*noise.noise(Vector((a*9+sd,1,0))))*abs(math.cos(a))**.6)
        V2,F2=patch(x,z,(.25 if soft else .36)*k,(.19 if soft else .125)*k,b,None,.020,.035 if soft else .018,fl); V2=A3(V2); c=A3(at(x,z,0)); HE.append((mesh('h',V2,F2,cw if soft else hm),V2-c,c,rnd.random()))
    light((-3,-11,5),620,4,(1,.93,.85)); light((6,-10,-4),260,4,(1,.85,.75)); BG.inputs['Color'].default_value=(.02,.006,.004,1)
    def pose(t):
        k=sm(t,EV['dmg'],EV['dmg']+2.0); p=float(wave(t*HR))
        for T_,c,r,vein,q in VS: nar=1+.05*p if vein else (1+.10*p)*(1-k*(.30+.22*np.sin(np.linspace(0,9,len(r))+q*6)**2)); T_.set(c,r*nar)
        for o,q,c,a in HE: g=sm(t,EV['dmg']+.5+a*1.5,EV['dmg']+.9+a*1.5); o.hide_render=g<.02; G=max(g,.05); setv(o,c+q*A3([G,1,G])+A3([0,0,0]))
        u=t/T; aim((1.6-2.4*u,-15.5+4.6*sm(u),1.2-1.4*u),(.9-1.0*sm(u),0,.1+.35*sm(u)),46); return dict(disc=at(*dc,.1),macula=at(*mc,.05),bleed=HE[0][2],art=VS[0][1][16])
run(pose)
