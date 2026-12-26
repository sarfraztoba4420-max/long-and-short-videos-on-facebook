import bpy,sys,math,os,random
from mathutils import Vector, noise
shot,MODE=sys.argv[1],sys.argv[2]
src=open('/tmp/claude-0/s/403302907423/scratchpad/b3d/artery.py').read()
src=src[:src.index('def pose(')]
sys.argv=['x','anim']; exec(src)
L_=L
sc.render.resolution_x,sc.render.resolution_y=960,540; sc.cycles.samples=12
cam.dof.use_dof=False; cam.lens=60
media_in=lambda t,z: R_i(t,z)+0.09
ZR=0.75   # rupture site: upstream shoulder of the plaque
grow=[1.0]; rupt=[0.0]; sten=[0.0]
def outer_exp(z): return 0.14*sten[0]*math.exp(-(z/2.6)**2)
def ph(th,z):
    w=2.0*(1+0.45*sten[0]); g=math.exp(-((z+0.2)/w)**2); side=0.12+0.88*math.exp(-((th-0.35)/1.15)**2)
    return max(0,g*side*1.75*(1+0.22*noise.noise(Vector((th*3,z*1.6,3))))-0.02)*grow[0]*(1-0.72*sten[0])
def rp(th,z): return R_i(th,z)+outer_exp(z)+0.05-ph(th,z)*1.04
def torn(z): return rupt[0]*max(0,1-abs(z-ZR)/0.28)
def clearpl():
    for o in [o for o in sc.collection.objects if o.get('pl')]:
        me=o.data; bpy.data.objects.remove(o)
        if me and me.users==0 and isinstance(me,bpy.types.Mesh): bpy.data.meshes.remove(me)
def walls():
    for o in list(sc.collection.objects):
        if o.type=='MESH' and (o.name in ('o',) or o.name.startswith(('c1','c2'))):
            me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    e=lambda t,z: outer_exp(z)
    surf('o',lambda t,z:R_o(t,z)+e(t,z),outer)
    cutface('c1',lambda t,z:R_m(t,z)+e(t,z),lambda t,z:R_o(t,z)+e(t,z),outer,0.10)
    cutface('c2',lambda t,z:media_in(t,z)+e(t,z),lambda t,z:R_m(t,z)+e(t,z),media,0.14)
def plaque():
    clearpl(); before=set(sc.collection.objects)
    mi=lambda t,z: media_in(t,z)+outer_exp(z)
    cap=lambda t,z: min(mi(t,z),rp(t,z)+0.14)
    # a tear exposes the lipid core: cap retracted where the plaque has broken
    surf('endo',lambda t,z: rp(t,z) + (0.30*torn(z)*min(1,ph(t,z)) ),endo,True)
    cutface('cap',rp,lambda t,z: cap(t,z) if torn(z)<0.05 else rp(t,z),intima,0.10)
    cutface('core',lambda t,z: cap(t,z) if torn(z)<0.05 else rp(t,z)+0.3*torn(z),mi,plqc,0.14)
    for o in set(sc.collection.objects)-before: o['pl']=1
# ---- thrombus: platelets, fibrin strands, trapped red cells ----
random.seed(11)
plt=mat('platelet',(0.85,0.66,0.55),0.45,0.3,0.6,9); fib=mat('fibrin',(0.75,0.55,0.38),0.6,0.1)
clotrbc=mat('clotrbc',(0.16,0.001,0.003),0.4,0.3)
def blob(r,m):
    V=[];F=[];n,k=12,8
    for j in range(k+1):
        p=-math.pi/2+math.pi*j/k
        for i in range(n):
            a=2*math.pi*i/n; q=Vector((math.cos(p)*math.cos(a),math.cos(p)*math.sin(a),math.sin(p)))
            s=r*(1+0.45*noise.noise(q*2.3)); V.append((q.x*s,q.y*s,q.z*s*0.6))
    for j in range(k):
        for i in range(n):
            a=j*n+i; b=j*n+(i+1)%n; F.append((a,b,b+n,a+n))
    o=mesh('blob',V,F,m); o.hide_render=True; return o
clot=[]
def build_clot():
    start=Vector((rp(0.35,ZR)*math.cos(0.35),0.15,ZR))
    pts=[]
    while len(pts)<750:
        x=random.uniform(-2,2); y=random.uniform(-0.15,1.9); z=ZR+random.gauss(0,0.42)
        th=math.atan2(max(y,0),x); r=math.hypot(x,y)
        if r<rp(th,z)-0.05: pts.append(Vector((x,y,z)))
    pts.sort(key=lambda p:(p-start).length+random.uniform(0,0.4))
    bases=[blob(0.085,plt)]
    V_,F_=cell_mesh()
    d=mesh('clotcell',V_,F_,clotrbc); d.hide_render=True; bases+=[d,d]
    for i,p in enumerate(pts):
        early=i<170; b=bases[0] if (early or random.random()<0.2) else random.choice(bases[1:])
        o=b.copy(); o.hide_render=False; sc.collection.objects.link(o); o.location=p; o.rotation_euler=[random.uniform(0,6.3) for _ in range(3)]
        clot.append((o,(i+1)/len(pts)))
    for i in range(420):
        a,b=random.sample(range(len(pts)),2)
        b=min(range(len(pts)),key=lambda j: abs((pts[j]-pts[a]).length-0.7))
        cu=bpy.data.curves.new('f','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.012; s=cu.splines.new('POLY'); s.points.add(2)
        mid=(pts[a]+pts[b])/2+Vector((random.uniform(-.15,.15),random.uniform(-.3,0),random.uniform(-.15,.15)))
        for k,q in enumerate((pts[a],mid,pts[b])): s.points[k].co=(*q,1)
        cu.materials.append(fib); o=bpy.data.objects.new('f',cu); sc.collection.objects.link(o)
        clot.append((o,max(a,b)/len(pts)*0.9+0.1))
# ---- stent and balloon ----
def wire(name,pts,r,m):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; s=cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for k,q in enumerate(pts): s.points[k].co=(*q,1)
    cu.materials.append(m); o=bpy.data.objects.new(name,cu); sc.collection.objects.link(o); o['st']=1; return o
metal=mat('metal',(0.75,0.77,0.8),0.22,0.3); metal.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1.0
ball=mat('balloon',(0.55,0.8,0.95),0.1,0.8)
ball.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=0.85
cath=mat('cath',(0.1,0.25,0.5),0.3,0.5)
AX=Vector((-0.35,0.25,0))   # centre of the narrowed channel
def device(expand,balloon,show_stent,wire_on):
    for o in [o for o in sc.collection.objects if o.get('st')]:
        d=o.data; bpy.data.objects.remove(o)
    if wire_on: wire('g',[(AX.x*(1-sten[0]),AX.y,z) for z in [-8+i*0.5 for i in range(33)]],0.045,cath)
    R=0.30+1.22*expand
    cx=AX.x*(1-expand)
    if show_stent:
        for k in range(12):
            for d in (1,-1):
                pts=[]
                for i in range(61):
                    z=-2.3+4.6*i/60; th=k*math.pi/6+d*z*1.9
                    r=min(R,max(0.2,rp(abs(math.atan2(math.sin(th),math.cos(th))),z)-0.03)) if expand>0.9 else R
                    pts.append((cx+r*math.cos(th),r*math.sin(th) if math.sin(th)>-0.15 else -0.15*r, z))
                wire('s',pts,0.022,metal)
    if balloon>0:
        V=[];F=[];n,m=48,40; br=0.12+(R-0.16)*balloon
        for j in range(m+1):
            z=-2.6+5.2*j/m; taper=min(1,(1-abs(z)/2.6)*4)**0.5 if abs(z)<2.6 else 0
            for i in range(n+1):
                th=math.pi*i/n; V.append((cx+br*taper*math.cos(th),br*taper*math.sin(th),z))
        for j in range(m):
            for i in range(n):
                a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
        o=mesh('bal',V,F,ball); o['st']=1
N=48
def sm(x): x=min(1,max(0,x)); return x*x*(3-2*x)
zclot=ZR+0.85
free=[random.uniform(0,1) for _ in cells]
if shot=='rupture': grow[0]=0.86; build_clot()
if shot=='healthy': grow[0]=0.0
if shot=='stentflow': sten[0]=1.0; walls()
def pose(f):
    u=f/(N-1); t=f/12; expand=0
    if shot=='grow': grow[0]=0.05+0.95*sm(u/0.85)
    if shot=='rupture': rupt[0]=sm((u-0.12)/0.12)
    if shot=='stent':
        expand=sm((u-0.3)/0.3); sten[0]=sm((u-0.32)/0.32); walls()
    if shot=='stentflow': device(1.0,0,True,False)
    plaque()
    prog=sm((u-0.25)/0.62) if shot=='rupture' else 0
    for o,at in clot:
        o.hide_render = not (prog>=at)
    for k,(o,phs,rad,th,rx,ry,s) in enumerate(cells):
        sp=2.2*(1.25-rad*0.5); z=((phs*L - t*sp)%L)-L/2
        if shot=='rupture' and prog>0.05:
            # flow stops: upstream cells pile up behind the clot, downstream cells drain away
            t0=0.25*(N-1)/12; z0=((phs*L - t0*sp)%L)-L/2
            if z0>ZR: z=max(z0-(t-t0)*sp, zclot+free[k]*3.2) if t>t0 else z
            else: z=z0-(t-t0)*sp if t>t0 else z
        r=rad*max(0.0,rp(abs(th),z)-0.3)
        if shot=='stent': r=r if expand>0.5 or abs(z)>2.8 else r*0.25
        o.location=(r*math.cos(th),r*math.sin(th),z); o.rotation_euler=(rx+t*0.9,ry+t*0.6,0); o.scale=(s*0.85,)*3
        o.hide_render = abs(z)>L/2
    if shot=='stent':
        device(expand, sm((u-0.3)/0.3)*(1-sm((u-0.72)/0.12)) if u>0.1 else 0, u>0.1, u<0.9)
    if shot in ('plaqueflow','stentflow'): u=1.0
    d=17-2.5*u if shot!='rupture' else 16.5-6*sm(u/0.5)
    tz=0 if shot!='rupture' else 0.6*sm(u/0.5)
    tgt=Vector((0,0,tz)); pos=tgt+Vector((0.9,-d,0.6))
    co.location=pos
    fwd=(tgt-pos).normalized(); zax=Vector((0,0,1)); up=fwd.cross(zax).normalized()   # artery runs across the frame
    if up.x<0: up=-up
    right=fwd.cross(up).normalized(); up=right.cross(fwd).normalized()
    from mathutils import Matrix
    co.rotation_euler=Matrix((right,up,-fwd)).transposed().to_euler()
os.makedirs(f'shots/{shot}',exist_ok=True)
for f in ([N-1] if MODE=='still' else range(N)):
    p=f'shots/{shot}/{f:03d}.png'
    if MODE!='still' and os.path.exists(p): continue
    pose(f); sc.render.filepath=p; bpy.ops.render.render(write_still=True)
