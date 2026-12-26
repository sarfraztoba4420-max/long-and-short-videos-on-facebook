# added to the can scene: a bright morning table with a glass of water, a mug of coffee and (gw2) the soda can being swapped out
W1=LNAME=='gw1'; FLO.data.materials[0]=mat('wd',(.36,.215,.125),.62,0,.12,5,col2=(.27,.155,.085),cs=1.5,stretch=(.35,5.0,1))
BG.inputs['Color'].default_value=(.36,.52,.66,1); BG.inputs['Strength'].default_value=.55
for o in [o for o in sc.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
light((-4.6,-4.2,6.2),620,2.6,(1,.97,.92),(0,0,1.2)); light((4.6,3.8,4.6),520,2.4,(1,.86,.62),(0,0,1.2)); light((-4.5,4.0,3.2),300,2.2,(.62,.82,1),(0,0,1.4))
wall=mat('wall',(.42,.58,.68),.9,0); mesh('wl',[(-60,26,-1),(60,26,-1),(60,26,40),(-60,26,40)],[(0,1,2,3)],wall,False); win=mat('win',(1,1,1),.5,0,emit=1.5,ec=(1,.96,.86)); [mesh('wn',[(x,25.8,5.0),(x+4.4,25.8,5.0),(x+4.4,25.8,13.5),(x,25.8,13.5)],[(0,1,2,3)],win,False) for x in(-9.6,-4.6,6.5)]
leaf_=mat('leaf',(.10,.30,.09),.6,.1); PL=Batch('plant',*ball(8,5,1),60,leaf_); rp=random.Random(3); R_=[];L__=[]
for i in range(60): a=rp.uniform(0,6.283); e=rp.uniform(.2,1.3); R_.append(E(0,-e,a)@np.diag([.62,.16,.05])); L__.append(A3([7.2,15,3.4])+A3([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)*1.5])*rp.uniform(.8,2.6))
PL.set(A3(R_)*1.6,A3(L__)); lathe([(0,0),(.9,0),(1.2,2.0),(1.0,2.0),(0,1.9)],mat('pot',(.80,.42,.28),.7,.1)).location=(7.2,15,0)
glm=mat('glass',(.70,.85,.95),.03,1,alpha=.10); wat=mat('wat',(.42,.70,.82),.03,1,alpha=.12,emit=.03,ec=(.6,.9,1)); ice=mat('ice',(.85,.95,1),.10,1,alpha=.24,emit=.05,ec=(.8,.95,1)); RG=lambda z:.555+.105*(z-.16)/1.9
GL=bpy.data.objects.new('GL',None); sc.collection.objects.link(GL); g1=lathe([(0,.0),(.60,0),(.62,.12),(.74,2.45),(.70,2.45),(.585,.16),(0,.14)],glm); wk=64; wz=np.linspace(0,1,8); wo=lathe([(0,.17)]+[(.5,.2+.1*i) for i in range(8)]+[(0,1.0)],wat,wk)
def level(z,t,rip=0):
    v=[]; 
    prof_=[(0,.17)]+[(RG(.17+(z-.17)*q)-.004,.17+(z-.17)*q) for q in wz]+[(0,z)]
    for j,(r,zz) in enumerate(prof_):
        for i in range(wk): a=2*math.pi*i/wk; dz=rip*.03*math.sin(a*3+t*17)*(j>=8)*(r>0); v.append((r*math.cos(a),r*math.sin(a),zz+dz))
    setv(wo,v)
IC=[]
for i in range(3):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=.40); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.05,segments=3,affect='EDGES'); me=bpy.data.meshes.new('ice'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(ice); o=bpy.data.objects.new('ice',me); sc.collection.objects.link(o); IC.append(o)
st=Tube('stream',26,wat,10); BU=Batch('bub',*ball(8,6,1),70,glm); rb=random.Random(9); bq=np.array([[rb.uniform(-.32,.32),rb.uniform(-.32,.32),rb.random(),rb.uniform(.012,.035)] for _ in range(70)])
for o in [g1,wo,st.o,BU.o]+IC: o.parent=GL
# mug of coffee
MG=bpy.data.objects.new('MG',None); sc.collection.objects.link(MG); cer=mat('cer',(.86,.86,.84),.22,.8); cof=mat('cof',(.050,.018,.006),.10,.9); crema=mat('crema',(.36,.17,.06),.4,.4); m1=lathe([(0,.02),(.52,0),(.60,.07),(.64,.4),(.65,1.42),(.62,1.46),(.585,1.42),(.57,.3),(0,.2)],cer); m2=lathe([(0,1.22),(.57,1.22)],cof); m3=lathe([(.50,1.224),(.584,1.232)],crema); h=Tube('hnd',40,cer,14); aa=np.linspace(-1.56,1.56,40); h.set(np.stack([.60+.42*np.cos(aa),0*aa,.76+.42*np.sin(aa)],-1),.085)
for o in(m1,m2,m3,h.o): o.parent=MG
CN=bpy.data.objects.new('CN',None); sc.collection.objects.link(CN)
for o in CAN+[BD.o]: o.parent=CN
BS.set(np.eye(3)[None]*np.full((NS,1,1),1e-5),np.zeros((NS,3)))
Q=[cube(i) for i in range(10)] if not W1 else []
def pose(t):
    u=t/T; drops(t); lid(1)
    if W1:
        CN.location=(60,0,0); f=sm(t,.10,EV['coffee']-.35); z=.20+1.82*f; po=sm(t,0,.12)*(1-sm(t,EV['coffee']-.45,EV['coffee']-.25)); GL.location=(-.95,0,0); MG.location=(1.25,.35,0); MG.rotation_euler=(0,0,-.5)
        e=sm(t,EV['coffee']-.45,EV['coffee']+.45); look(-14+20*u,6.6-.9*e,2.7+.35*e,(-.55+1.35*e,0,1.10-.20*e),50)
    else:
        e=sm(t,EV['water']-.15,EV['water']+.55); CN.location=(-7.5*e,0,0); CN.rotation_euler=(0,0,-1.4*e); GL.location=(7.0*(1-e),0,0); MG.location=(60,0,0); z=2.02; po=0
        for i,o in enumerate(Q): a=EV['ten']+.10*i; k=1-sm(t,a,a+.22); o.location=((i-4.5)*.42,-1.9,.16+.55*(1-k)); o.scale=(max(k,.001)*1.02,)*3; o.rotation_euler=(0,0,(1-k)*2.5+.1*((i*7)%5-2)); o.hide_render=k<.02
        look(-12+22*u,7.6-.7*u,2.5,(0,-.4,1.05),50)
    slosh=max(0,1-abs(t-EV.get('water',9)-.5)/.9) if not W1 else 0
    level(z,t,po+slosh*1.2)
    s=np.linspace(0,1,26); zt=5.6; C=np.stack([.04*np.sin(s*9+t*21)*s,.03*np.cos(s*7+t*17)*s,zt*(1-s)+(z-.02)*s],-1); st.set(C+A3([.05,0,0]),np.maximum(.0005,po*(.085-.030*s+.006*np.sin(s*30-t*40)))); st.o.hide_render=po<.03
    q=(bq[:,2]+t*.9)%1; BU.set(np.eye(3)[None]*(bq[:,3]*np.sin(np.pi*q)*max(.05,po))[:,None,None],np.stack([bq[:,0]*(z>.4),bq[:,1]*(z>.4),.2+(z-.24)*q],-1))
    for i,o in enumerate(IC): a=i*2.1+.5+t*.18; o.location=(.27*math.cos(a),.27*math.sin(a),max(.42,z-.10+.02*math.sin(t*2.2+i))); o.rotation_euler=(.3+i*.7,.4+i*.5,a)
    return dict(water=tuple(A3(GL.location)+A3([0,-.7,1.3])),mug=tuple(A3(MG.location)+A3([0,-.6,.8])),can=tuple(A3(CN.location)+A3([0,-.66,H_*.5])))
