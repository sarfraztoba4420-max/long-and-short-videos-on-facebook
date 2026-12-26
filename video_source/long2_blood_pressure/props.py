exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/base3.py').read()); rnd=random.Random(7); nz=lambda v,s=1.0:noise.noise(Vector((float(v[0])*s,float(v[1])*s,float(v[2])*s)))
def lathe(prof,m,k=48,f=None):
    V=[];n=len(prof)
    for r,z in prof:
        for i in range(k): a=2*math.pi*i/k; v=(r*math.cos(a),r*math.sin(a),z); V.append(f(v,a) if f else v)
    return mesh('l',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(n-1) for i in range(k)]+[tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))],m)
def box(sz,m,bev=.08,loc=(0,0,0),rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=(v.co.x*sz[0],v.co.y*sz[1],v.co.z*sz[2])
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(sz)*.49),segments=4,profile=.6,affect='EDGES'); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def text(s,size,m,loc,rot=(math.pi/2,0,0),ext=.01):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.offset=size*.02; o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; return o
def blob(R,m,s=1.5,a=.15,n=(26,16),seed=0): V,F=ball(*n,1); V=A3(V); q=1+a*2*A3([nz(v+seed,s) for v in V]); return mesh('bl',V*A3(R)*q[:,None],F,m)
class Grp:
    def __init__(g,obs): g.e=bpy.data.objects.new('e',None); sc.collection.objects.link(g.e); g.obs=obs; [setattr(o,'parent',g.e) for o in obs]
    def at(g,loc,s=1,rz=0,rx=0,ry=0): g.e.location=[float(q) for q in loc]; g.e.scale=(max(s,.001),)*3; g.e.rotation_euler=(rx,ry,rz); [setattr(o,'hide_render',s<.01) for o in g.obs]; return g
def pop(t,a,d=.42): x=min(1,max(0,(t-a)/d)); return 0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2      # springy entrance
white=mat('white',(.86,.86,.84),.3,.6); chrome=mat('chrome',(.55,.57,.60),.18,.5); P(chrome)['Metallic'].default_value=1; black=mat('black',(.02,.02,.025),.4,.4); saltm=mat('salt',(.95,.95,.97),.5,.3,.9,60,emit=.06,bd=.02); grain=mat('grain',(.98,.98,1),.3,.5,emit=.35)
def shaker(): 
    b=lathe([(.0,0),(.62,0),(.70,.06),(.66,.6),(.50,1.35),(.46,1.62)],white); c=lathe([(.50,1.60),(.53,1.66),(.52,1.92),(.40,2.12),(.18,2.20),(0,2.21)],chrome); h=[lathe([(.035,0),(.035,.02)],black,10) for _ in range(7)]
    for i,o in enumerate(h): a=i*math.pi/3; r=0 if i==6 else .20; o.location=(r*math.cos(a),r*math.sin(a),2.195-r*.16)
    t=text('SALT',.34,black,(0,-.655,.62),(math.radians(83),0,0),.004); return Grp([b,c,t]+h)
def burger():
    bun=mat('bun',(.62,.28,.07),.35,.6,.15,6,bd=.04,col2=(.74,.40,.13),cs=1.4); inb=mat('inb',(.88,.70,.42),.7,.1); pat=mat('pat',(.16,.060,.03),.6,.3,1.0,7,bd=.14); che=mat('che',(.95,.52,.03),.35,.5); let=mat('let',(.24,.48,.06),.4,.4,.4,6,bd=.05,col2=(.40,.62,.14),cs=3); tom=mat('tom',(.72,.06,.025),.2,.8); ses=mat('ses',(.92,.80,.54),.5,.3)
    O=[lathe([(0,0),(1.05,.0),(1.22,.10),(1.25,.26),(1.16,.40),(0,.42)],bun),lathe([(0,.42),(1.18,.42),(1.29,.52),(1.28,.72),(1.15,.82),(0,.84)],pat,64,lambda v,a:(v[0]*(1+.05*nz((math.cos(a)*2,math.sin(a)*2,v[2]*3))),v[1]*(1+.05*nz((math.cos(a)*2,math.sin(a)*2,v[2]*3))),v[2]))]
    n=30; V=[];F=[]
    for j in range(n):
        for i in range(n): x,y=(i/(n-1)-.5)*2.25,(j/(n-1)-.5)*2.25; r=math.hypot(x,y); V.append((x,y,.90-max(0,r-1.12)*1.1))
    c=mesh('che',V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],che); c.rotation_euler=(0,0,.5); O.append(c)
    for a in(.3,2.4,4.5): o=lathe([(0,.92),(.56,.92),(.60,.97),(.56,1.03),(0,1.03)],tom,32); o.location=(.56*math.cos(a),.56*math.sin(a),0); O.append(o)
    O.append(lathe([(0,1.06),(.9,1.07),(1.22,1.10),(1.42,1.08)],let,140,lambda v,a:(v[0],v[1],v[2]+(math.hypot(v[0],v[1])/1.4)**4*(.10*math.sin(a*11)+.06*math.sin(a*23+1))))); O.append(lathe([(1.20,1.12),(1.30,1.20),(1.29,1.36),(1.14,1.62),(.82,1.86),(.42,1.99),(0,2.03)],bun)); O.append(lathe([(0,1.12),(1.20,1.12)],inb))
    V,F=ball(8,6,1); VV=[];FF=[]
    for i in range(70):
        r=1.12*math.sqrt(rnd.random()); a=rnd.uniform(0,6.3); z=2.04-.56*(r/1.2)**2.4; q=A3(V)*A3([.055,.030,.022])@E(0,0,rnd.uniform(0,3)).T+A3([r*math.cos(a),r*math.sin(a),z]); FF+=[tuple(k+len(VV)*len(V) for k in f) for f in F]; VV.append(q)
    O.append(mesh('ses',np.concatenate(VV),FF,ses)); return Grp(O)
def can():
    lab=mat('lab',(.62,.035,.03),.35,.5); cr=mat('cream',(.92,.84,.66),.4,.4); O=[lathe([(0,0),(.66,0),(.70,.04),(.67,.09),(.67,1.75),(.70,1.80),(.69,1.86),(.64,1.86),(.62,1.80),(0,1.80)],chrome),lathe([(.678,.14),(.678,.95)],lab),lathe([(.678,.95),(.678,1.68)],cr)]; O.append(text('SOUP',.40,lab,(0,-.69,1.30),ext=.004)); return Grp(O)
def pizza():
    cru=mat('cru',(.66,.36,.11),.5,.4,.6,6,bd=.08,col2=(.50,.22,.05),cs=2.5); chz=mat('chz',(.93,.62,.16),.3,.6,.5,3.5,bd=.10,col2=(.86,.38,.08),cs=2.2); pep=mat('pep',(.52,.05,.025),.3,.6,.4,12,bd=.03); O=[]; V=[];F=[]; n=18
    for k,z in((0,.0),(1,.13)):
        for j in range(n): 
            for i in range(9): r=.02+2.1*j/(n-1); a=(i/8-.5)*.82; V.append((r*math.sin(a),-r*math.cos(a)+1.05,z+(k*.03*nz((r*3,a*6,1)))))
    G=lambda k,j,i:k*n*9+j*9+i; F+=[(G(1,j,i),G(1,j,i+1),G(1,j+1,i+1),G(1,j+1,i)) for j in range(n-1) for i in range(8)]; F+=[(G(0,j,e),G(0,j+1,e),G(1,j+1,e),G(1,j,e)) for j in range(n-1) for e in(0,8)]; O.append(mesh('pz',V,F,chz)); t=Tube('c',24,cru,14); t.set([(2.14*math.sin(a),-2.14*math.cos(a)+1.05,.12) for a in np.linspace(-.44,.44,24)],.17+.02*np.sin(np.linspace(0,9,24))); O.append(t.o); b=box((.01,.01,.01),cru); O.append(b)
    for x,y in((.02,-.05),(-.38,-.55),(.40,-.62),(.0,.42)): o=lathe([(0,.13),(.24,.13),(.255,.18),(.22,.20),(0,.185)],pep,28); o.location=(x,y,0); O.append(o)
    return Grp(O)
def bag(name,col,tc):
    m=mat('bag'+name,col,.25,.7,.5,2.5,bd=.10); n=28; V=[];F=[]
    for s in(-1,1):
        for j in range(n):
            for i in range(n): x,z=i/(n-1)*2-1,j/(n-1)*2-1; d=(max(0,1-abs(x)**3)*max(0,1-abs(z)**4))**.6; V.append((x*.82*(1-.05*d),s*(.32*d+.02*nz((x*4,z*4,s))),(z+1)*1.08))
    F=[(s*n*n+j*n+i,s*n*n+j*n+i+1,s*n*n+(j+1)*n+i+1,s*n*n+(j+1)*n+i) for s in(0,1) for j in range(n-1) for i in range(n-1)]; o=mesh('bag',V,F,m); return Grp([o,text(name,.36,tc,(0,-.38,1.25),ext=.004)])
def mealbox(): m=mat('fz',(.05,.20,.42),.35,.4); m2=mat('fz2',(.90,.55,.12),.4,.4); O=[box((1.9,.34,1.35),m,.03,(0,0,.675)),text('FROZEN',.32,white,(0,-.18,1.02),ext=.004),text('DINNER',.32,white,(0,-.18,.68),ext=.004),box((1.7,.02,.22),m2,.005,(0,-.17,.28))]; return Grp(O)
def ear(): return None
def bean(): V,F=ball(16,10,1); V=A3(V)*A3([.17,.092,.085]); V[:,1]+=.55*V[:,0]**2/.17-.03; return V,F
def bowl(m,r=1.05): return lathe([(0,0),(.42*r,0),(.46*r,.06),(.80*r,.30),(1.0*r,.66),(.97*r,.68),(.76*r,.34),(.42*r,.12),(0,.10)],m)
def pile(V,F,m,n,R,h): 
    VV=[]
    for i in range(n): r=R*math.sqrt((i+.5)/n); a=i*2.39996; z=h*(1-(r/R)**2)+rnd.uniform(-.04,.06); VV.append(A3(V)@E(rnd.uniform(-.7,.7),rnd.uniform(-.7,.7),rnd.uniform(0,6.3)).T+A3([r*math.cos(a),r*math.sin(a),z]))
    return mesh('pile',np.concatenate(VV),[tuple(k+i*len(V) for k in f) for i in range(n) for f in F],m)
def veggies():
    G_={}; gr=mat('gr',(.10,.30,.05),.5,.3,.4,8,bd=.04); org=mat('org',(.86,.28,.03),.4,.5,.5,3,bd=.04,stretch=(1,1,4)); c=lathe([(0,0),(.05,.03),(.12,.5),(.20,1.2),(.25,1.7),(.21,1.82),(.05,1.86)],org); L=[]
    for i in range(9): a=i*.7; t=Tube('lf',12,gr,6); t.set([(.03*math.cos(a)+.30*q*q*math.cos(a),.03*math.sin(a)+.30*q*q*math.sin(a),1.82+.85*q) for q in np.linspace(0,1,12)],np.linspace(.035,.012,12)); L.append(t.o)
    G_['carrot']=Grp([c]+L); st=mat('stk',(.42,.55,.22),.5,.3); fl=mat('flo',(.06,.24,.04),.75,.1,1.0,16,bd=.10,col2=(.11,.34,.07),cs=6); O=[lathe([(0,0),(.24,0),(.20,.3),(.24,.7),(.0,.9)],st)]
    for i in range(15): z=1-1.15*(i+.5)/15; a=i*2.4; q=math.sqrt(max(0,1-z*z)); o=blob((.34,.34,.30),fl,3.5,.22,(22,14),i); o.location=(.52*q*math.cos(a),.52*q*math.sin(a),.98+.42*z); O.append(o)
    G_['broc']=Grp(O); tm=mat('toma',(.72,.045,.02),.16,.9); G_['tomato']=Grp([lathe([(0,.10),(.25,.03),(.52,.16),(.62,.42),(.54,.72),(.30,.86),(.10,.83),(0,.80)],tm)]+[(lambda t,a:(t.set([(.02*math.cos(a),.02*math.sin(a),.83),(.16*math.cos(a),.16*math.sin(a),.89),(.32*math.cos(a),.32*math.sin(a),.84)],[.05,.045,.01]),t.o)[1])(Tube('s',3,gr,6),i*1.257) for i in range(5)])
    am=mat('apple',(.62,.03,.03),.2,.9,col2=(.72,.22,.05),cs=1.2,stretch=(1,1,.3)); br=mat('stem',(.18,.09,.03),.7,.1); s_=Tube('st',6,br,6); s_.set([(0,0,z) for z in np.linspace(.85,1.25,6)],.03); G_['apple']=Grp([lathe([(0,.10),(.16,.02),(.40,.08),(.60,.38),(.66,.70),(.56,.98),(.32,1.10),(.12,1.02),(0,.88)],am),s_.o]); bn=mat('ban',(.92,.66,.06),.4,.4,col2=(.86,.56,.05),cs=2); tp=mat('tip',(.16,.10,.03),.7,.1); O=[]
    for k in range(3): a=np.linspace(-.95,.95,26); t=Tube('ban',26,bn,10); t.set(np.stack([1.15*np.sin(a),np.full(26,-.24*k+.1*k*np.cos(a)),1.15*(1-np.cos(a))+.17+.02*k],-1),.17*np.clip(1-np.abs(a/1.0)**7,.32,1)); O.append(t.o); e=blob((.06,.06,.06),tp); e.location=(1.15*math.sin(.95),-.24*k+.06*k,1.15*(1-math.cos(.95))+.18); O.append(e)
    G_['banana']=Grp(O); og=mat('orng',(.93,.36,.02),.35,.5,.6,30,bd=.03); G_['orange']=Grp([(lambda o:(setattr(o,'location',(0,0,.52)),o)[1])(blob((.54,.54,.52),og,1,.01,(40,26)))]); blu=mat('bowlb',(.10,.26,.36),.3,.6); crm=mat('bowlc',(.85,.78,.66),.35,.5); V,F=bean(); bm_=mat('bean',(.34,.035,.025),.2,.8); bk=mat('beank',(.05,.025,.03),.2,.8)
    p1=pile(V,F,bm_,100,.70,.30); p1.location=(0,0,.52); G_['beans']=Grp([bowl(blu),p1]); V,F=ball(14,10,1); V=A3(V); V=V*A3([.19,.105,.07]); V[:,1]*=1-.45*np.clip(V[:,0]/.19,0,1); alm=mat('alm',(.48,.22,.08),.55,.3,.8,14,bd=.03,col2=(.36,.14,.045),cs=9,stretch=(.4,3,3)); p2=pile(V,F,alm,84,.62,.28); p2.location=(0,0,.52); G_['nuts']=Grp([bowl(crm,.98),p2])
    crst=mat('crst',(.36,.16,.05),.6,.3,.5,8,bd=.05,col2=(.46,.24,.08),cs=4); crm2=mat('crumb',(.62,.40,.20),.85,.05,.9,12,bd=.06,col2=(.50,.29,.12),cs=9); O=[]
    pr=[(-.62,0),(.62,0),(.66,.55),(.80,.78),(.72,1.08),(.40,1.24),(0,1.28),(-.40,1.24),(-.72,1.08),(-.80,.78),(-.66,.55)]; pr=[(float(a),float(b)) for a,b in np.array(spline(A3([(x,z,0) for x,z in pr+[pr[0]]]),60))[:-1,:2]]
    def slab_(y0,y1): k=len(pr); V=[(x,y,z) for y in(y0,y1) for x,z in pr]; o=mesh('br',V,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],crst); q=mesh('cr',[(x*.965,y0-.004,.02+z*.965) for x,z in pr]+[(0,y0-.03,.62)],[(i,(i+1)%k,k) for i in range(k)],crm2); return [o,q]
    O+=slab_(-.1,1.6); 
    for k in range(2):
        q=slab_(-.09,.09)
        for o in q: o.location=(0,-.42-.36*k,.06); o.rotation_euler=(math.radians(-16-14*k),0,0); O.append(o)
    G_['bread']=Grp(O); return G_
def room(col=(.10,.16,.20),fl=(.26,.13,.06),key=1.0):
    wood=mat('wood',fl,.4,.4,.15,3,bd=.03,col2=tuple(q*.7 for q in fl),cs=1.6,stretch=(.35,3,1)); mesh('tab',[(-30,-14,0),(30,-14,0),(30,9,0),(-30,9,0)],[(0,1,2,3)],wood); mesh('wal',[(-40,9,-20),(40,9,-20),(40,9,30),(-40,9,30)],[(0,1,2,3)],mat('wall',col,.9,0)); light((-6,-7,9),900*key,4,(1,.93,.84),(0,0,1)); light((8,-5,5),260*key,4,(.6,.78,1),(0,0,1)); light((3,6,8),500*key,4,(1,.85,.7),(0,1,1)); light((-8,4,3),200*key,4,(.4,.7,1),(0,1,1)); BG.inputs['Color'].default_value=(.06,.09,.12,1)
cam.dof.use_dof=False
NG=170; cc_=.032; cV=[(a*cc_,b*cc_,d*cc_) for a in(-1,1) for b in(-1,1) for d in(-1,1)]; cF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; gr_=A3([[rnd.random() for _ in range(6)] for _ in range(400)])
if SHOT=='salt':
    room(); s=shaker(); b=burger(); pl=lathe([(0,0),(1.3,0),(2.1,.14),(2.12,.18),(1.3,.06),(0,.05)],white); BS=Batch('g',cV,cF,NG,grain)
    def pose(t):
        b.at((0,0,.06),1.02,.3+.15*t); tilt=math.radians(158)*sm(t,.0,.45); sh=.16*math.sin(t*24)*sm(t,.45,.6); u=t/T; h=A3([.55,.15,4.55+sh]); s.at(h+A3([0,0,0]),1.02,rz=0,ry=-tilt); tip=h+A3([-math.sin(tilt)*2.24,0,math.cos(tilt)*2.24]); k=gr_[:NG]; t0=.5+k[:,0]*(T+.6-.5); d=t-t0; z0=tip[2]; x=tip[0]+(k[:,1]-.5)*.5-d*.5*(k[:,3]); y=tip[1]+(k[:,2]-.5)*.5; z=z0-.5*28*np.clip(d,0,9)**2-1.2*np.clip(d,0,9); r=np.hypot(x,y); top=.06+1.02*(2.05-.56*(np.minimum(r,1.2)/1.2)**2.4); top=np.where(r>1.25,.2,top); z=np.maximum(z,top); on=(d>0)*1.0; BS.set(A3([E(q[3]*9+t*0,q[4]*9,0)*max(o,1e-4)*1.15 for q,o in zip(k,on)]),np.stack([x,y,z],-1)); a=math.radians(-20+16*u); r=11.2-1.2*u; aim((r*math.sin(a),-r*math.cos(a),3.4),(0,0,1.95),46); return dict(shaker=h,food=(0,0,1.2))
if SHOT=='sodium':
    room((.07,.13,.18),(.055,.075,.10)); n=40; V=[];F=[]
    for s_ in(1,.93):
        for j in range(15):
            ph=j/14*math.pi/2
            for i in range(n): a=2*math.pi*i/n; r=math.cos(ph); V.append((r*1.55*s_*math.cos(a)*(1+.10*math.cos(a)),r*1.12*s_*math.sin(a),-.62*s_*math.sin(ph)))
    for q in(0,1): F+=[(q*15*n+j*n+i,q*15*n+j*n+(i+1)%n,q*15*n+(j+1)*n+(i+1)%n,q*15*n+(j+1)*n+i) for j in range(14) for i in range(n)]
    F+=[(i,(i+1)%n,15*n+(i+1)%n,15*n+i) for i in range(n)]; sp=mesh('sp',V,F,chrome); hd=box((4.6,.30,.09),chrome,.04,(3.85,0,.10),(0,math.radians(-3),0)); rm=Tube('r',n+1,chrome,8); rm.set([(1.55*math.cos(a)*(1+.10*math.cos(a)),1.12*math.sin(a),0) for a in np.linspace(0,2*math.pi,n+1)],.035); K_=30; V=[];F=[]
    for j in range(K_+1):
        for i in range(64): V.append((j/K_,2*math.pi*i/64,0))
    HS=A3(V); hp=mesh('heap',HS,[(j*64+i,j*64+(i+1)%64,(j+1)*64+(i+1)%64,(j+1)*64+i) for j in range(K_) for i in range(64)],saltm); BS=Batch('g',cV,cF,NG,grain); wob_=A3([nz((q[0]*3*math.cos(q[1]),q[0]*3*math.sin(q[1]),2)) for q in HS]); wb=.045*wob_
    si=EV['ideal']
    def pose(t):
        k=sm(t,si-.1,si+.9); g=sm(t,.0,.5); f=1-.24*k; r,a=HS[:,0],HS[:,1]; X=r*1.42*np.cos(a)*(1+.10*np.cos(a))*f; Y=r*1.03*np.sin(a)*f; Z=(.52*(1-.45*k))*(1-r**1.7)*g-.20*k-.02+wb*(1-r**4); setv(hp,np.stack([X,Y,Z],-1)); q=gr_[:NG]; d=np.clip((t-si+.05-q[:,0]*.7)/1.0,0,1); on=((d>0)&(d<1))*1.0; x=(q[:,1]-.5)*2.0-d*(1.5+3*q[:,3]); y=(q[:,2]-.5)*1.3; z=.35+d*(1.2+1.4*q[:,4])-d*d*1.1; BS.set(A3([E(c[3]*9+t*6,c[4]*9,0)*max(o*(1-e),1e-4)*1.3 for c,o,e in zip(q,on,d)]),np.stack([x,y,z],-1)); u=t/T; s_a=math.radians(-24+26*u); R_=8.8-1.0*u; o=(0,0,1.25); [setattr(ob,'delta_location',o) for ob in(sp,hd,rm.o,hp)]; aim((R_*math.sin(s_a)+.6,-R_*math.cos(s_a),4.0-.3*u),(1.05,0,1.25),46); return dict(heap=(0,0,1.6),spoon=(0,0,1.2))
    for ob in sc.objects:
        if ob.type=='FONT': ob.delta_location=(0,0,1.25)
if SHOT=='trap':
    room((.12,.09,.08)); s=shaker(); IT=[(burger(),-3.35,-.15,.80,0),(can(),-1.62,.55,.98,1),(mealbox(),.10,.95,1.0,2),(pizza(),1.0,-1.05,.85,3),(bag('CHIPS',(.80,.44,.03),white),2.05,.55,1.0,4)]; bl=mat('hl',(.62,.36,.12),.5,.4,.5,5,bd=.05); BS=Batch('g',cV,cF,NG,grain); pk=EV['pack']
    def pose(t):
        o=sm(t,pk-.75,pk-.05); s.at((-0.2+7.0*o**1.4,-.4-.6*o,0),1.18,rz=.25*math.sin(t*1.4),ry=.5*o); 
        for i,(g,x,y,sz,_) in enumerate(IT): a=pk-.45+i*.27; g.at((x,y,0),sz*pop(t,a),rz=(.9-.9*sm(t,a,a+.6))+.06*math.sin(t+i))
        q=gr_[:NG]; j=(q[:,5]*5).astype(int); bx=A3([(i_[1],i_[2]) for i_ in IT])[j]; d=((t-pk-.5-j*.2)*.42+q[:,0])%1; on=(t>pk+.55+j*.2)*np.minimum(1,np.minimum(d/.15,(1-d)/.25)); BS.set(A3([E(c[3]*9+t*1.5,c[4]*9+t,0)*max(o_,1e-4)*1.05 for c,o_ in zip(q,on)]),np.stack([bx[:,0]+(q[:,1]-.5)*1.7+.2*np.sin(t*1.5+q[:,3]*9),bx[:,1]+(q[:,2]-.5)*1.2-.5,.6+d*2.9],-1)); u=t/T; w_=sm(t,pk-.7,pk+.5); r=8.4+3.4*w_-.7*u; a=math.radians(-10+18*u); aim((r*math.sin(a)-.55*w_,-r*math.cos(a),2.7+.9*w_),(-.5*w_,0,1.15),46); return dict(shaker=(-.2,-.4,2.6),food=(0,0,2.8))
if SHOT=='veg':
    room((.30,.36,.30),(.36,.20,.09)); G_=veggies(); e=EV; PLN=[('broc',-3.35,.15,1.02,e['vegetables']-.35),('carrot',-2.55,-.95,.85,e['vegetables']-.2),('tomato',-1.95,-.35,.85,e['vegetables']-.05),('apple',-1.35,.85,.95,e['fruit']-.2),('banana',.15,1.25,.92,e['fruit']-.05),('orange',-.55,-.15,.85,e['fruit']+.1),('beans',.55,-1.05,.82,e['beans']-.15),('nuts',2.25,-.75,.82,e['nuts']-.15),('bread',2.75,1.0,.95,e['whole']-.15)]
    def pose(t):
        for i,(n,x,y,sz,a) in enumerate(PLN):
            if n=='carrot': G_[n].at((x-.5,y,.22),sz*pop(t,a),rz=math.radians(25),rx=0,ry=math.radians(84))
            else: G_[n].at((x,y,0),sz*pop(t,a),rz=(1.2-1.2*sm(t,a,a+.7))+(-.35 if n=='bread' else 0))
        u=t/T; xc=-1.9*(1-sm(t,.4,3.4)); r=9.0+1.2*sm(t,.6,3.6); a=math.radians(-12+20*u); aim((r*math.sin(a)+xc,-r*math.cos(a),4.1),(xc-.1,0,.72),46); return {n:(x,y,1.5) for n,x,y,_,_ in PLN}
if SHOT=='trio':
    tb,tc_=EV['b'],EV['c']; g_=mat('floor',(.10,.20,.24),.5,.3); scw=mat('scw',(.80,.83,.86),.25,.6); scg=mat('scd',(.03,.045,.06),.2,.7); led=mat('led',(.35,1,.75),.4,0,emit=3.0,ec=(.3,1,.7)); sB=box((3.3,3.3,.34),scw,.16,(0,0,.24)); sP=[box((1.25,2.05,.03),mat('rub',(.16,.19,.22),.8,.1,.6,20),.01,(x,-.42,.425)) for x in(-.78,.78)]; dsp=box((1.75,.74,.03),scg,.01,(0,1.10,.425)); num=text('200 lb',.46,led,(0,1.10,.45),(0,0,0),.004); SCALE=Grp([sB,dsp,num]+sP)
    glm=mat('glass',(.85,.92,1),.03,1,alpha=.16); amb=mat('beer',(.88,.42,.03),.15,.8,emit=.16,ec=(1,.45,.03)); foam=mat('foam',(.95,.90,.78),.8,.1,.6,9,bd=.05); wine=mat('wine',(.26,.006,.03),.1,.9); BEER=Grp([lathe([(0,.16),(.56,.16),(.66,2.0),(.67,2.02)],amb),lathe([(0,2.0),(.67,2.0),(.71,2.2),(.66,2.34),(.40,2.40),(0,2.42)],foam),lathe([(.0,.0),(.60,0),(.62,.12),(.74,2.55),(.70,2.55)],glm)]); WINE=Grp([lathe([(0,1.12),(.30,1.20),(.60,1.52),(.70,1.95),(0,1.96)],wine),lathe([(0,0),(.58,0),(.60,.03),(.10,.09),(.055,.2),(.05,.95),(.12,1.05),(.36,1.18),(.66,1.52),(.76,1.98),(.70,2.45),(.60,2.75),(.57,2.75)],glm)])
    shn=mat('sheet',(.62,.68,.80),.85,.05,.4,1.6,bd=.15); duv=mat('duv',(.09,.17,.38),.85,.1,.5,1.8,bd=.2); hdb=mat('hdb',(.16,.08,.04),.5,.4); n=46; V=[]
    for j in range(n):
        for i in range(n): x,y=(i/(n-1)-.5)*2,(j/(n-1)-.5)*2; e=(1-abs(x)**6)*(1-abs(y)**6); V.append((x*2.75,y*1.9,1.05+.42*max(e,0)**.4+.16*nz((x*2.4,y*2.6,3))+.07*nz((x*6,y*6,1))-.75*(max(0,abs(y)-.90)*10)**1.3*.4))
    dv=mesh('duvet',V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],duv); dv.location=(.9,0,0); V,F=ball(40,22,1); V=A3(V); V=np.sign(V)*np.abs(V)**.62*A3([.95,1.35,.40]); pil=mesh('pil',V+A3([.02*nz(v,3) for v in V])[:,None],F,shn); pil.location=(-2.45,0,1.55); pil.rotation_euler=(0,math.radians(18),0); moon=[]; BED=Grp([dv,pil,box((6.6,4.0,.62),shn,.18,(0,0,.85)),box((6.8,4.1,.5),hdb,.05,(0,0,.32)),box((.22,4.3,3.0),hdb,.06,(-3.45,0,1.5))]); mo=mat('moon',(1,.95,.80),.9,0,.6,1.2,emit=1.1,ec=(1,.93,.75),bd=.1); m_=blob((1.15,1.15,1.15),mo,1,.01,(40,26)); m_.location=(3.0,7.4,4.55); stars=[blob((.05,.05,.05),mo,1,0,(8,6)) for _ in range(26)]; [setattr(o,'location',(rnd.uniform(-7,7),8.3,rnd.uniform(2.6,6.2))) for o in stars]; NIGHT=Grp([m_]+stars)
    mesh('fl',[(-30,-14,0),(30,-14,0),(30,9,0),(-30,9,0)],[(0,1,2,3)],g_); wl=mat('wall',(.10,.20,.24),.9,0); mesh('wal',[(-40,9,-20),(40,9,-20),(40,9,30),(-40,9,30)],[(0,1,2,3)],wl); LS_=[light((-6,-7,9),900,4,(1,.93,.84),(0,0,1)),light((8,-5,5),260,4,(.6,.78,1),(0,0,1)),light((3,6,8),500,4,(1,.85,.7),(0,1,1))]; BG.inputs['Color'].default_value=(.06,.09,.12,1); E0=[900,260,500]
    def pose(t):
        A_=t<tb-.10; B_=(not A_) and t<tc_-.12; C_=not(A_ or B_); SCALE.at((0,0,0),1 if A_ else 0,rz=.0); k=sm(t,2.0,3.3); num.data.body=f'{round(200-10*k)} lb'; BEER.at((-1.0,0,0),1.12*pop(t,tb-.25) if B_ else 0); WINE.at((1.05,.1,0),1.06*pop(t,tb-.10) if B_ else 0); BED.at((0,0,0),1 if C_ else 0); NIGHT.at((0,0,0),1 if C_ else 0); c=(.012,.022,.06) if C_ else (.20,.07,.09) if B_ else (.10,.20,.24); P(wl)['Base Color'].default_value=(*c,1); P(g_)['Base Color'].default_value=(*[q*1.1 for q in c],1)
        for l,e in zip(LS_,E0): l.data.energy=e*(.42 if C_ else 1)
        LS_[0].data.color=(.6,.75,1) if C_ else (1,.93,.84)
        if A_: u=t/tb; a=math.radians(-24+26*u); r=8.0-2.8*sm(u); aim((r*math.sin(a),-r*math.cos(a),6.2-1.0*u),(0,.10+.50*sm(u),.35),46)
        elif B_: u=(t-tb)/(tc_-tb); a=math.radians(-14+26*u); r=9.8-1.6*u; aim((r*math.sin(a),-r*math.cos(a),2.6),(0,0,1.40),46)
        else: u=(t-tc_)/(T-tc_); a=math.radians(-26+8*u); aim((-1.8+.6*u,-13.6+1.2*u,5.0),(-.1,0,2.35),44)
        return dict(num=(0,1.10,.46),beer=(-1.0,0,2.9),wine=(1.05,0,3.0),bed=(0,0,2))
if SHOT=='pills':
    room((.07,.14,.20),(.12,.16,.20)); amb=mat('rx',(.90,.30,.02),.12,.9,alpha=.60); lab=mat('lab',(.93,.93,.90),.5,.2); capw=mat('capw',(.90,.92,.94),.35,.5); tabm=mat('tab',(.93,.94,.96),.4,.4); tab2=mat('tab2',(.42,.66,.90),.4,.4); O=[lathe([(0,0),(.86,0),(.90,.05),(.90,2.0),(.80,2.12),(.80,2.2)],amb),lathe([(.80,2.16),(.94,2.18),(.95,2.72),(.90,2.78),(0,2.78)],capw,48,lambda v,a:(v[0]*(1+.012*(math.sin(a*36)>0)),v[1]*(1+.012*(math.sin(a*36)>0)),v[2]))]; pr=[(.908,.42),(.908,1.70)]; k=40; V=[(r*math.cos(a),r*math.sin(a),z) for r,z in pr for a in np.linspace(-math.pi*.5-1.25,-math.pi*.5+1.25,k)]; O.append(mesh('lb',V,[(i,i+1,k+i+1,k+i) for i in range(k-1)],lab)); O.append(text('Rx',.62,mat('rxt',(.05,.20,.42),.5,.2),(0,-.93,1.20),ext=.004)); O+= [box((.9,.012,.05),mat('ln',(.55,.58,.62),.6,.1),.002,(0,-.925,z)) for z in(.80,.66)]; BO=Grp(O); V=[];F=[]; TB=[]
    for i in range(16):
        a=rnd.uniform(-2.7,.0); r=rnd.uniform(1.5,3.2); o=lathe([(0,0),(.20,0),(.25,.035),(.25,.10),(.20,.135),(0,.15)],tabm if i%3 else tab2,28); TB.append((o,A3([r*math.cos(a)*1.15,r*math.sin(a)*.9,0]),rnd.random()))
    def pose(t):
        BO.at((0,.5,0),1.05,rz=.35-.18*t)
        for o,p,q in TB: d=max(0,t-.05-q*.6); z=max(0,3.5-16*d*d) if d<.47 else .28*abs(math.sin((d-.47)*9))*math.exp(-(d-.47)*5); o.location=(p[0],p[1],z); s_=math.exp(-max(0,d-.47)*5); o.rotation_euler=(6*(1-min(1,d/.6))+.0,4*(1-min(1,d/.6))*q,q*9)
        u=t/T; a=math.radians(20-34*u); r=9.8-1.5*u; aim((r*math.sin(a),-r*math.cos(a),3.6-.5*u),(0,0,1.12),46); return dict(bottle=(0,.5,3.0))
run(pose)
