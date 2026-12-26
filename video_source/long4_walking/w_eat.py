exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(4); np.random.seed(4)
# dinner: a burger and fries that are gone in four bites
def lathe(prof,m,k=80,wob=0):
    n=len(prof); V=[(r*math.cos(2*math.pi*i/k)*(1+wob*math.sin(5*2*math.pi*i/k+j)),r*math.sin(2*math.pi*i/k)*(1+wob*math.sin(7*2*math.pi*i/k+2*j)),z) for j,(r,z) in enumerate(prof) for i in range(k)]
    F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(n-1) for i in range(k)]; F+=[tuple(range(k-1,-1,-1)),tuple((n-1)*k+i for i in range(k))]; return mesh('l',V,F,m)
def smooth(P_,n=6):      # rounder profile
    P_=np.array(P_,float); u=np.arange(len(P_)); v=np.linspace(0,len(P_)-1,(len(P_)-1)*n+1); out=[]
    for x in v:
        i=min(int(x),len(P_)-2); f=x-i; a,b,c,d=P_[max(i-1,0)],P_[i],P_[i+1],P_[min(i+2,len(P_)-1)]; out.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    out=np.array(out); out[:,0]=np.maximum(out[:,0],.02); return out
table=mat('table',(.20,.095,.04),.42,.35,.22,10,bd=.02,col2=(.33,.17,.075),cs=2.6,stretch=(.30,3.2,1)); mesh('t',[(-30,-14,0),(30,-14,0),(30,7,0),(-30,7,0)],[(0,1,2,3)],table,False)
plate=mat('plate',(.84,.86,.88),.16,.8); lathe(smooth([(.02,.05),(1.5,.05),(1.78,.09),(2.26,.29),(2.38,.35),(2.33,.385),(2.22,.34),(1.80,.16),(1.55,.115),(.02,.115)],4),plate,96)
bun=mat('bun',(.60,.27,.075),.42,.45,.10,7,bd=.02,col2=(.74,.40,.14),cs=2.4); crumb=mat('crumb',(.90,.76,.52),.85,0,.8,22,bd=.03); patty=mat('patty',(.115,.045,.020),.55,.35,1.,13,bd=.05,col2=(.19,.080,.035),cs=9); patin=mat('patin',(.30,.115,.065),.7,.2,1.,16,bd=.05); lett=mat('lett',(.16,.42,.05),.45,.3,.3,9,bd=.02,col2=(.30,.58,.12),cs=4); chee=mat('chee',(.95,.52,.05),.35,.4); tom=mat('tom',(.72,.07,.035),.25,.7); tomin=mat('tomin',(.80,.16,.08),.3,.5); seed=mat('seed',(.93,.82,.58),.5,.3); fry=mat('fry',(.90,.58,.16),.5,.25,.25,12,bd=.02,col2=(.82,.45,.10),cs=6)
BX,BY=-.42,.0
def at0(o): o.location=(BX,BY,0); return o
dome=smooth([(.02,.90),(.90,.90),(1.03,.99),(1.02,1.12),(.92,1.33),(.70,1.49),(.40,1.59),(.02,1.62)],6)
L=[(at0(lathe(smooth([(.02,.115),(.90,.115),(1.01,.19),(1.03,.29),(.96,.385),(.02,.39)],5),bun)),crumb),(at0(lathe(smooth([(.02,.44),(.96,.44),(1.06,.52),(1.06,.64),(.97,.725),(.02,.73)],5),patty,wob=.012)),patin),(at0(lathe(dome,bun)),crumb)]
for x,y in((-.50,-.42),(.46,-.46),(.0,.5)): o=lathe(smooth([(.02,.775),(.46,.775),(.50,.81),(.50,.84),(.46,.87),(.02,.87)],3),tom,48); o.location=(BX+x,BY+y,0); L.append((o,tomin))
def sheet(n,f,m):      # thin wavy sheet with its own bites cut out
    g=[(i/n*2-1,j/n*2-1) for j in range(n+1) for i in range(n+1)]; V=[f(x,y) for x,y in g]; F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]; return V,F,m
def fl(x,y): r=math.hypot(x,y); k=1/max(1e-6,max(abs(x),abs(y)))*0+1; a=math.atan2(y,x); R=max(abs(x),abs(y)); q=R*1.17*(1+.03*math.sin(9*a)); return (q*math.cos(a),q*math.sin(a),.415+.055*R**3*math.sin(13*a)-.05*max(0,R-.8)*5*.3)
def fc(x,y): X,Y=x*.93,y*.93; r=math.hypot(X,Y); c,s=math.cos(.55),math.sin(.55); return (X*c-Y*s,X*s+Y*c,.755-.62*max(0,r-.96)-(.25*max(0,r-1.1)))
SH=[sheet(64,fl,lett),sheet(40,fc,chee)]
# the bites: groups of tall round cutters, the way teeth leave an edge
def cut(a,d,w=.34): a=math.radians(a); t=(-math.sin(a),math.cos(a)); return [((d+(.10 if k==0 else 0))*math.cos(a)+k*w*.92*t[0],(d+(.10 if k==0 else 0))*math.sin(a)+k*w*.92*t[1],w) for k in(-1,0,1)]
C1=cut(-38,1.02); C2=C1+cut(-88,.98,.36)+[(.72,-.72,.40)]; C3=C2+cut(-10,.70,.40)+cut(-60,.42,.42)+cut(-125,.72,.40)+cut(35,.80,.42)+[(.0,-.35,.42),(.30,.15,.45),(.62,.55,.5)]
CU=[[],C1,C2,C3]; bv,bf=ball(28,18,1); bv=np.array(bv)
def inside(X,Y,cs): return any((X-x)**2+(Y-y)**2<r*r for x,y,r in cs)
ST=[]      # objects of each stage
for s,cs in enumerate(CU):
    ob=[]
    if s==0: ob+= [o for o,_ in L]
    else:
        for o,inn in L:
            V=[];F=[]
            for i,(x,y,r) in enumerate(cs): V+=[(BX+x+r*p[0],BY+y+r*p[1],.85+1.25*p[2]) for p in bv]; F+=[tuple(j+i*len(bv) for j in f) for f in bf]
            cu=mesh('cut',V,F,inn); cu.hide_render=True; q=o.copy(); q.data=o.data.copy(); sc.collection.objects.link(q); b=q.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=cu; b.solver='EXACT'; b.use_self=True; b.material_mode='TRANSFER'
            bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); r_=bpy.data.objects.new('st',me); r_.location=o.location; sc.collection.objects.link(r_); ob.append(r_); bpy.data.objects.remove(q); bpy.data.objects.remove(cu)
    for V,F,m in SH: ob.append(at0(mesh('sh',V,[f for f in F if not inside(*(np.mean([V[i][:2] for i in f],0)),cs)],m)))
    ST.append(ob)
NS=85; sv,sf=ball(8,6,1); SB=Batch('seed',sv,sf,NS,seed); sp=[]
while len(sp)<NS:
    a=rnd.uniform(0,6.283); r=.93*math.sqrt(rnd.random()); z=float(np.interp(-r,-dome[:,0][::-1][::-1],dome[:,1])) if 0 else float(np.interp(r,dome[::-1][:,0][dome[::-1][:,1]>1.1],dome[::-1][:,1][dome[::-1][:,1]>1.1]))
    if all((r*math.cos(a)-x)**2+(r*math.sin(a)-y)**2>.0085 for x,y,_,_ in sp): sp.append((r*math.cos(a),r*math.sin(a),z,a))
def seeds(s,k):
    R=np.zeros((NS,3,3)); X=np.zeros((NS,3))
    for i,(x,y,z,a) in enumerate(sp): g=0 if s>=4 or inside(x,y,CU[min(s,3)]) else 1; r=math.hypot(x,y); R[i]=E(0,.95*r**1.6,a)@E(0,0,i*1.7)@np.diag([.052,.030,.018])*max(g,1e-4); X[i]=(BX+x,BY+y,z*k+.004)
    SB.set(R,X)
FR_=[]; 
for i in range(22):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(.105,.105,rnd.uniform(.75,1.15)),verts=bm.verts[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.016,segments=2,affect='EDGES'); me=bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(fry); o=bpy.data.objects.new('f',me); sc.collection.objects.link(o)
    lay=i//7; o.location=(1.22+rnd.uniform(-.24,.24)-.05*lay,rnd.uniform(-.62,.62)*(1-.18*lay),.20+.105*lay); o.rotation_euler=(math.pi/2+rnd.uniform(-.10,.10),rnd.uniform(-.1,.1),rnd.uniform(-.75,.75)+(math.pi/2 if i%5==0 else 0)*.6); FR_.append((o,.35+1.45*(21-i)/21+rnd.uniform(-.06,.06)))
NC=46; CB=Batch('crumbs',*ball(7,5,1),NC,crumb); cb=[(BX+rnd.gauss(.20,.55),BY+rnd.gauss(-.25,.50),rnd.uniform(.014,.040),rnd.choice((.50,.95,1.40,1.85)),rnd.uniform(.5,1.)) for _ in range(NC)]
BT=(.50,.95,1.40,1.85)
def crumbs(t):
    R=np.zeros((NC,3,3)); X=np.zeros((NC,3))
    for i,(x,y,s,b,h) in enumerate(cb): q=t-b; z=max(.125+s*.5,h+.115-5.5*max(0,q)**2); R[i]=E(i,2*i,0)@np.diag([s,s*.8,s*.7])*(1 if q>0 else 1e-4); X[i]=(x,y,z)
    CB.set(R,X)
# a warm evening room far behind, only seen as soft lights
wall=mat('wall',(.085,.045,.030),.9,0); mesh('w',[(-40,16,-2),(40,16,-2),(40,16,22),(-40,16,22)],[(0,1,2,3)],wall,False)
LAMPS=[]      # out-of-focus lamps: warm discs with soft edges that always face the camera
for i in range(15):
    em=bpy.data.materials.new(f'e{i}'); em.use_nodes=True; nt=em.node_tree; nt.nodes.clear(); N=nt.nodes.new; k=nt.links.new
    tc_=N('ShaderNodeTexCoord'); ln=N('ShaderNodeVectorMath'); ln.operation='LENGTH'; mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; ex=N('ShaderNodeEmission'); tr=N('ShaderNodeBsdfTransparent'); mi=N('ShaderNodeMixShader'); ou=N('ShaderNodeOutputMaterial'); em.cycles.emission_sampling='NONE'
    k(tc_.outputs['Object'],ln.inputs[0]); k(ln.outputs['Value'],mr.inputs['Value']); mr.inputs['From Min'].default_value=.62; mr.inputs['From Max'].default_value=1.0; mr.inputs['To Min'].default_value=rnd.uniform(.30,.62); mr.inputs['To Max'].default_value=0
    ex.inputs['Color'].default_value=(*rnd.choice(((1,.42,.12),(1,.55,.22),(1,.33,.08))),1); ex.inputs['Strength'].default_value=rnd.uniform(.55,1.1); k(mr.outputs['Result'],mi.inputs['Fac']); k(tr.outputs[0],mi.inputs[1]); k(ex.outputs[0],mi.inputs[2]); k(mi.outputs[0],ou.inputs['Surface'])
    q_=[(math.cos(j*math.pi/24),math.sin(j*math.pi/24),0) for j in range(48)]; o=mesh('bk',q_,[tuple(range(48))],em,False); r_=rnd.uniform(.45,1.05); o.scale=(r_,r_,r_); o.location=(-10.5+21*(i+.5)/15+rnd.uniform(-.5,.5),rnd.uniform(10,14.5),rnd.choice((rnd.uniform(2.2,3.6),rnd.uniform(4.0,6.6)))); LAMPS.append(o)
gl=mat('gl',(.70,.82,.95),.03,1,alpha=.09); wa=mat('wa',(.35,.52,.70),.03,1,alpha=.12)
for pr,m in((smooth([(.02,.04),(.40,.04),(.43,.10),(.50,1.75)],4),gl),(smooth([(.02,.10),(.40,.10),(.46,1.25),(.02,1.25)],4),wa)): o=lathe(pr,m,56); o.location=(2.75,1.55,0)
light((-4.6,-4.4,6.2),620,2.6,(1,.93,.84),(0,0,.6)); light((4.2,3.4,4.4),520,2.0,(1,.66,.36),(0,0,.7)); light((-3.6,4.0,3.2),260,1.8,(.62,.76,1),(0,0,.7)); light((2.2,-5.4,2.4),110,2.2,(1,.92,.86),(0,0,.5)); BG.inputs['Color'].default_value=(.045,.030,.026,1)
sc.cycles.transparent_max_bounces=8; cam.dof.use_dof=True; cam.dof.aperture_fstop=1.3
def look(a,r,z,tg,l=50): a=math.radians(a); aim((tg[0]+r*math.sin(a),tg[1]-r*math.cos(a),z),tg,l)
def pose(t):
    s=sum(t>=b for b in BT); k=1.0
    for b in BT:
        if t>=b: k-=.05*math.exp(-9*(t-b))*math.cos(20*(t-b))
    for i,ob in enumerate(ST):
        for o in ob: o.hide_render=i!=s; o.scale=(2-k,2-k,k)
    seeds(s,k); crumbs(t)
    for o,b in FR_: o.hide_render=t>=b
    u=t/T; look(-20+26*u,6.9-1.5*sm(u),3.0-.35*u,(.22,0,.98-.12*u))
    for o in LAMPS: o.rotation_euler=co.rotation_euler
    return dict(burger=(BX,BY,1.0))
if __name__=='__main__': run(pose)
