# a big day counter: two ten-sided wheels roll and land on a number. EV: roll=[[t,value 0..99],...], glow=time, cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); R_=1.0; W_=1.12; X2=.62
ap=R_*math.cos(math.pi/10); body_=mat('wh',(.90,.92,.95),.30,.6); ink=mat('ink',(.015,.022,.040),.35,.5); frm=metal(mat('frm',(.42,.50,.62),.22,.5)); fr2=mat('fr2',(.035,.060,.110),.30,.6); gl=mat('gl',(1,.62,.08),.4,.3,emit=.0,ec=(1,.55,.05)); WE=[]
for i in range(2):
    V=[(x,-R_*math.cos(2*math.pi*(j+.5)/10),R_*math.sin(2*math.pi*(j+.5)/10)) for x in(-W_/2,W_/2) for j in range(10)]; F=[(j,(j+1)%10,10+(j+1)%10,10+j) for j in range(10)]+[tuple(range(10)),tuple(range(19,9,-1))]
    me=bpy.data.meshes.new('w'); me.from_pydata(V,[],F); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.022,segments=3,profile=.6,affect='EDGES'); bm.to_mesh(me); bm.free(); me.materials.append(body_); o=bpy.data.objects.new('w',me); sc.collection.objects.link(o); q=[o]
    for d in range(10): a=2*math.pi*d/10; q.append(text(str(d),.66,ink,(0,-(ap+.004)*math.cos(a),(ap+.004)*math.sin(a)),(math.pi/2-a,0,0),.012))
    WE.append(empty(q,((i-.5)*2*X2,0,0)))
rbox((3.35,2.45,.30),fr2,.12,(0,.05,-1.34)); [rbox((.26,1.9,2.55),frm,.10,(sg*1.46,.10,-.02)) for sg in(-1,1)]; ax=lathe([(.10,-1.5),(.10,1.5)],frm,32); ax.rotation_euler=(0,math.pi/2,0); RB=[rbox((2.66,.05,.05),gl,.02,(0,-1.02,z)) for z in(-.40,.40)]; rbox((1.55,.10,.42),fr2,.05,(0,-1.20,-1.30)); DT=text('DAY',.34,mat('dt',(1,1,1),.4,.3,emit=.9,ec=(.8,.92,1)),(0,-1.265,-1.30))
NP=70; cfm=[mat('cf%d'%k,c,.5,.2,emit=.5,ec=c) for k,c in enumerate(((1,.62,.05),(.10,.70,1),(1,.20,.16),(.12,.90,.45)))]; CF=[Batch('cf',[(-.05,0,-.03),(.05,0,-.03),(.05,0,.03),(-.05,0,.03)],[(0,1,2,3)],NP,m) for m in cfm]; cp=rg.random((4,NP,6)); floor((.012,.028,.055),.20,z=-1.50,fade=(7,16)); studio((.045,.120,.215),(.004,.012,.030),.52,(1,1.1)); light((-3.6,-4.6,4.6),420,2.4,(1,.95,.88),(0,0,0)); light((4.2,-3.6,2.0),190,2.4,(.66,.82,1),(0,0,0)); light((0,4.2,4.0),380,3,(.42,.68,1),(0,0,0)); GL_=light((0,-3.4,.4),0,1.4,(1,.62,.14),(0,0,0))
def val(t):
    L=EV['roll']; a=L[0]
    for p_,q in zip(L,L[1:]):
        if p_[0]<=t<=q[0]: k=(t-p_[0])/(q[0]-p_[0]); k=1-(1-k)**2.2 if len(q)>2 else k; return p_[1]*(1-k)+q[1]*k
    return L[-1][1] if t>L[-1][0] else a[1]
def pose(t):
    v=val(t); g=EV['glow']; u=v%10; tens=math.floor(v/10)+max(0,(u-9)) ; WE[1].rotation_euler=(2*math.pi*u/10,0,0); WE[0].rotation_euler=(2*math.pi*tens/10,0,0); k=sm(t,g-.05,g+.15); emi(gl,None,.25+4.2*k*(.75+.25*math.sin(t*6))); GL_.data.energy=130*k*(1+1.3*max(0,1-abs(t-g-.1)/.25))
    s=max(0,t-g)
    for i,b in enumerate(CF):
        q=cp[i]; an=q[:,0]*6.283; sp=1.2+2.6*q[:,1]; x=np.cos(an)*sp*(1-np.exp(-1.6*s))*1.15; y=-1.4+np.sin(an)*sp*(1-np.exp(-1.6*s))*.35; z=.2+(2.2+2.2*q[:,2])*s*np.exp(-.55*s)-1.25*s*s*.55; z=np.maximum(z,-1.47); r=[np.array(__import__('mathutils').Euler((a*9*s+a*6,b_*11*s+b_*5,c_*7*s)).to_matrix()) for a,b_,c_ in q[:,3:6]]; b.set(np.array(r)*(1. if s>0 else 1e-4),np.stack([x,y,z],1))
    keys([(a,b_,c_,d,tuple(g_),h_) for a,b_,c_,d,g_,h_ in EV['cam']],t); return dict(top=(0,-1,1.1),mid=(0,-1,0),low=(0,-1.2,-1.55))
run(pose)
