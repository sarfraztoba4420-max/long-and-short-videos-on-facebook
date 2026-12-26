exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(5); EN=SHOT[0]=='e'; CH=3.14 if EN else 2.44; CR=.66
def texmat(n,img,rough=.28,metal=.55,coat=.6):
    m=mat(n,(1,1,1),rough,coat); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); nt.links.new(t.outputs['Color'],P(m)['Base Color']); P(m)['Metallic'].default_value=metal; return m
def lathe(prof,m,k=96,uv=None):
    n=len(prof); V=[(r*math.cos(2*math.pi*i/k),r*math.sin(2*math.pi*i/k),z) for r,z in prof for i in range(k)]; F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(n-1) for i in range(k)]; o=mesh('l',V,F,m)
    if uv:
        l=o.data.uv_layers.new(name='uv'); q=[]
        for j in range(n-1):
            for i in range(k): a,b=(i/k+uv)%1,(i/k+uv)%1+1/k; z0,z1=(prof[j][1]-prof[0][1])/(prof[-1][1]-prof[0][1]),(prof[j+1][1]-prof[0][1])/(prof[-1][1]-prof[0][1]); q+=[(a,z0),(b,z0),(b,z1),(a,z1)]
        l.data.foreach_set('uv',np.float32(q).ravel())
    return o
alu=mat('alu',(.72,.74,.77),.22,.3); P(alu)['Metallic'].default_value=1; dark=mat('hole',(.004,.003,.002),.3,.6); lab=texmat('lab',HERE+f"tex/{'energy' if EN else 'soda'}.png"); drop=mat('drop',(.75,.88,1),.03,1,alpha=.42); sugar=mat('sugar',(.94,.94,.96),.6,.15,.9,38,emit=.10,bd=.012,ec=(1,1,1)); hot=mat('hot',(.96,.34,.22),.6,.15,.9,38,emit=.25,bd=.012,ec=(1,.12,.05)); cola=mat('cola',(.75,.92,.05) if EN else (.35,.10,.02),.1,.9,emit=.25 if EN else .05)
H_=CH; prof=[(.0,.07),(.40,.06),(.47,0),(.52,0),(.62,.09),(CR,.16)]; top=[(CR,H_-.16),(.645,H_-.12),(.555,H_-.03),(.565,H_),(.545,H_+.005),(.525,H_-.01),(.515,H_-.075),(.49,H_-.085),(.0,H_-.075)]
def canparts(full=True):
    O=[lathe(prof,alu),lathe([(CR,.16),(CR,H_-.16)],lab,uv=.545),lathe(top,alu)]
    # opening, score line and pull tab on the lid
    a=np.linspace(0,2*math.pi,48,endpoint=False); X=.17*np.cos(a)*(1+.10*np.sin(a)); Y=-.255-.165*np.sin(a); z=H_-.066; O.append(mesh('hole',[(x,y,z) for x,y in zip(X,Y)],[tuple(range(48))],dark)); hole=O[-1]
    s=Tube('score',49,alu,6); s.set([(1.12*X[i%48],-.255+1.12*(Y[i%48]+.255),z) for i in range(49)],.007); O.append(s.o)
    bm=bmesh.new(); n=40
    def ol(k,zz,sx,sy,cy): return [bm.verts.new((sx*np.sign(math.cos(t))*abs(math.cos(t))**.8,cy+sy*np.sign(math.sin(t))*abs(math.sin(t))**.8,zz)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    A,B_,C,D_=ol(0,.0,.135,.235,.03),ol(0,.03,.135,.235,.03),ol(0,.03,.075,.085,.10),ol(0,.0,.075,.085,.10)
    for i in range(n):
        j=(i+1)%n
        for p,q in((A,B_),(B_,C),(C,D_),(D_,A)): bm.faces.new((p[i],p[j],q[j],q[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); me=bpy.data.meshes.new('tab'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); me.materials.append(alu); tab=bpy.data.objects.new('tab',me); sc.collection.objects.link(tab); b=tab.modifiers.new('b','BEVEL'); b.width=.008; b.segments=2; tab.location=(0,0,H_-.066); O.append(tab); r=lathe([(.045,H_-.075),(.045,H_-.03),(.03,H_-.02),(0,H_-.02)],alu,24); O.append(r); return O,hole,tab
CAN,hole,tab=canparts(); ND=520; dv,df=ball(10,7,1); dv=A3(dv); dv[:,2]*=1; BD=Batch('drops',dv,df,ND,drop); da=np.array([rnd.uniform(0,6.283) for _ in range(ND)]); dz=np.array([rnd.uniform(.17,H_-.17) for _ in range(ND)]); ds=np.array([.006+.022*rnd.random()**3 for _ in range(ND)]); dsl=np.array([1 if rnd.random()<.05 else 0 for _ in range(ND)])
def drops(t):
    z=dz-dsl*((t*.16+da)%1.0)*.9; z=np.where(z<.17,z+H_-.34,z); R=np.zeros((ND,3,3)); c,s=np.cos(da),np.sin(da); R[:,0,0]=c*ds*.55; R[:,1,0]=s*ds*.55; R[:,0,1]=-s*ds; R[:,1,1]=c*ds; R[:,2,2]=ds*(1.15+dsl*.5); BD.set(R,np.stack([c*CR,s*CR,z],-1))
floor=mat('fl',(.012,.016,.028) if EN else (.030,.012,.016),.16,.5); FLO=mesh('fl',[(-400,-60,0),(400,-60,0),(400,900,0),(-400,900,0)],[(0,1,2,3)],floor,False)
KC=(.55,1,.10) if EN else (1,.45,.20); light((-4.2,-5.6,6.4),560,2.2,(1,.97,.94),(0,0,1.6)); light((4.0,2.6,4.0),520,1.8,KC,(0,0,1.5)); light((-3.8,3.6,2.8),330,1.8,(.35,.6,1),(0,0,1.4)); light((2.8,-5.2,1.8),100,2,(.8,.9,1),(0,0,1.0)); BG.inputs['Color'].default_value=(.010,.014,.026,1) if EN else (.030,.010,.016,1)
sc.cycles.transparent_max_bounces=6; cam.dof.use_dof=True; cam.dof.aperture_fstop=1.2
if SHOT in('e1','e10','e11','d1','d10'):      # the lamp panels must not mirror in the floor as bright patches: the floor gets its own broad soft glow
    P(floor)['Roughness'].default_value=.24; RC=bpy.data.collections.new('rec'); RC.objects.link(FLO); RC.collection_objects[0].light_linking.link_state='EXCLUDE'
    for o in [o for o in sc.collection.objects if o.type=='LIGHT']: o.light_linking.receiver_collection=RC
    FC=bpy.data.collections.new('fl'); FC.objects.link(FLO); FC.collection_objects[0].light_linking.link_state='INCLUDE'
    for l_ in(light((7,10,11),125,16,KC,(0,1,0)),light((-8,9,11),95,16,(.35,.6,1),(0,1,0))): l_.light_linking.receiver_collection=FC
if SHOT=='d9': light((-8,-10,12),2600,6,(1,.95,.9),(0,3,1)); light((10,-6,10),1500,6,(1,.80,.65),(1,4,1)); light((2,20,9),1800,8,(.6,.7,1),(0,6,1))
# spray when the seal breaks
NS=150; BS=Batch('spray',*ball(8,6,1),NS,cola); sv=np.array([[rnd.gauss(0,.55),rnd.gauss(-.25,.5),rnd.uniform(1.2,3.4)] for _ in range(NS)]); s0=np.array([rnd.uniform(0,.35) for _ in range(NS)]); ss=np.array([rnd.uniform(.006,.019) for _ in range(NS)])
def spray(t):
    q=np.maximum(0,t-s0); p=np.stack([sv[:,0]*q,-.255+sv[:,1]*q,H_-.05+sv[:,2]*q-3.4*q*q],-1); k=np.where((t>s0)&(p[:,2]>H_-.25)&(q<1.25),ss,1e-5); BS.set(np.eye(3)[None]*k[:,None,None],p)
def lid(op): tab.rotation_euler=(math.radians(-62*math.sin(math.pi*min(1,op*1.0))**1.0*(op<1)),0,0); hole.scale=(1,max(.001,op),1); hole.location=(0,-.42*(1-op)*.98,0); hole.hide_render=op<.03
# sugar cubes: one cube = one teaspoon
def cube(n):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=.30); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.022,segments=2,affect='EDGES'); me=bpy.data.meshes.new('q'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(sugar); o=bpy.data.objects.new('q',me); sc.collection.objects.link(o); return o
rows=[5,4,3,1] if EN else [4,3,2,1]; PZ=[]
for r_,n in enumerate(rows):
    for i in range(n): PZ.append(((i-(n-1)/2)*.325+(.0),r_*.30+.15))
def look(a,r,z,tg,l=50): a=math.radians(a); tg=A3(tg,float); aim((tg[0]+r*math.sin(a),tg[1]-r*math.cos(a),z),tg,l)
LOOPV=(-20,6.9 if EN else 5.9,H_+2.1,(0,-.05,H_*.55),50)      # first frame, and the frame the last shot lands on
if SHOT in('e2','d2'):
    Q=[cube(i) for i in range(len(PZ))]; te=EV['n'] if EN else EV['ten']+1.15; ta=.05; RX_=[(rnd.uniform(-3,3),rnd.uniform(-3,3),rnd.uniform(-2,2)) for _ in PZ]; YAW=[rnd.uniform(-.10,.10) for _ in PZ]
    def pose(t):
        drops(t); lid(1); spray(-1); out=[]
        for i,(o,(x,z)) in enumerate(zip(Q,PZ)):
            a=ta+(te-ta)*i/(len(PZ)-1); q=(t-a)/.30; k=min(1,max(0,q)); h=3.4*(1-k)**1.0*(1-k*.2); b=.05*abs(math.sin(min(3.14,max(0,(q-1)*5))))*math.exp(-max(0,q-1)*4) if q>1 else 0; o.location=(x,-1.25,z+h+b); f=(1-k); o.rotation_euler=(RX_[i][0]*f,RX_[i][1]*f,YAW[i]+RX_[i][2]*f); o.hide_render=q<=0
            if not EN: o.data.materials[0]=hot if (t>EV['more']-.1 and i>=9) else sugar
        u=t/T; tg=(0,-.7,1.28); look(-17+30*u,7.0-1.3*sm(u),2.6-.7*u,tg); return {f'q{i}':(x,-1.4,z) for i,(x,z) in enumerate(PZ)}|dict(can=(0,-.6,H_*.5))
elif SHOT in('d9',):      # the days line up
    OBS=[o for o in CAN if o.type=='MESH']; G=[]
    for j in range(7):
        for i in (0,-1,1,-2,2):
            if (i,j)==(0,0): continue
            e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); e.location=((i)*1.55,j*1.75,0)
            for o in OBS: c=o.copy(); sc.collection.objects.link(c); c.parent=e
            G.append((e,EV['day']+.07*(abs(i)*1.3+(i>0)*.6+j*3.0),[c for c in e.children]))
    def pose(t):
        drops(t); lid(1); spray(-1)
        for e,a,ch in G:
            x=min(1,max(0,(t-a)/.38)); k=0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2; e.scale=(max(k,.001),)*3; 
            for c in ch: c.hide_render=k<.02 or c.name.startswith('hole') and False
        q=sm(t,EV['day']-.3,EV['day']+2.2); u=t/T; a0=(-18+10*u,7.2-.5*t,4.0,A3([0,0,H_*.52])); a1=(-13+22*u,21.5-2.4*u,15.0-1.2*u,A3([0,4.4,.2])); look(a0[0]*(1-q)+a1[0]*q,a0[1]*(1-q)+a1[1]*q,a0[2]*(1-q)+a1[2]*q,a0[3]*(1-q)+a1[3]*q); return {}
else:
    def pose(t):
        u=t/T; drops(t)
        if SHOT in('e1','d1'):
            to=EV.get('open',.30); op=sm(t,to,to+.32); lid(op); spray(t-to-.10); q=sm(t,T*.45,T)**1.3 if SHOT=='d1' else sm(t,.9,T)*.50; a,r,z,tg,l=LOOPV; tg=A3(tg)*(1-q)+A3([0,-.26,H_-.07])*q; r=r*(1-q)+.30*q; z=z*(1-q)+(H_+.62)*q; look(a+24*u,r,z,tg)
        elif SHOT=='e10': lid(1); spray(-1); look(-60+84*sm(u),7.4-1.0*math.sin(u*3.1),1.2+2.6*u,(0,0,H_*.52))
        elif SHOT in('e11','d10'):      # settle onto the opening frame
            lid(0 if t>.05 else 0); spray(-1); q=1-(1-u)**2; a,r,z,tg,l=LOOPV; look(a+40*(1-q),r-2.0*(1-q),z-2.0*(1-q),tg)
        return dict(can=(0,-.66,H_*.5),top=(0,0,H_),l=(-.66,0,H_*.5),r=(.66,0,H_*.5))
if __name__=='__main__': run(pose)
