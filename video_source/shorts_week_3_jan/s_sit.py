# a man at his desk; the real leg veins inside his lower legs. t1 hook, t5 pump off, t11 stands up
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None; exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; HERE0=HERE; HERE=BPD; _p=open(BPD+'people.py').read(); exec(_p[_p.index('def who('):_p.index('def stand(')]); T_=A+'textures/'; HERE=HERE0; rnd=random.Random(2)
p=who('male','african','middleage',.35,'male_casualsuit05','short04','shoes03',dye=(.05,.04,.035),mu=.12,we=.22); B=p.b; SEAT=.46; XR=SHOT!='t11'
H0=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; HS=A3([0,.0,SEAT+.105]); STZ=H0[2]-B.floor; ANK={sd:B.J[f'foot.{sd}'][0] for sd in 'LR'}; ANZ=ANK['L'][2]-B.floor
def sitpose(t,k):      # k: 0 sitting, 1 standing
    G={}; X=A3([1,0,0]); br=math.sin(t*1.6); lean=math.sin(math.pi*min(1,k*1.15))*23*(k<.87)+13*(1-sm(k,.2,.9)); hp=lerp(HS,(0,-.34,STZ),sm(k,.18,.95)); hp[1]-=.10*math.sin(math.pi*sm(k,0,.7)); G['_loc']=hp-H0; G['root']=axr(X,lean*.55)
    for i,q in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[q]=axr(X,lean*(.60+.10*i)+(1-k)*4.2*i+br*.3)
    G['neck01']=axr(X,lean*.5+(1-k)*17); G['head']=axr((0,0,1),2.0*math.sin(t*.7))@axr(X,(1-k)*13+lean*.25+1.0*math.sin(t*.9))
    for sd,sg in(('L',1),('R',-1)): ft=A3([sg*.115,-.42 if sd=='L' else -.36,ANZ+.004]); B.ik(G,f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',ft,(sg*.10,-1,.25)); G[f'foot.{sd}']=axr((0,0,1),sg*7)
    q=sm(k,.05,.55); R,P_=B.skel(G)
    for sd,sg in(('L',1),('R',-1)):
        ty=.010*math.sin(t*13+(sg>0)*2.1)*(1-q); w0=A3([sg*.085,-.47+ty,TOPZ+.060+abs(ty)]); S_=P_[f'upperarm01.{sd}']; w1=S_+A3([sg*.13,-.12,-.50]); w=lerp(w0,w1,q); B.ik(G,f'upperarm01.{sd}',f'lowerarm01.{sd}',f'wrist.{sd}',w,(sg*.75,.55,-.55)); hand(G,sd,lerp((-sg*.12,-1,-.05),(0,-.15,-1),q),lerp((0,0,-1),(-sg,0,0),q)); fingers(G,sd,[float(18+7*math.sin(t*12+f*1.7+sg)*(1-q)) for f in range(4)])
    bl=max(0,1-abs(((t+.9)%2.7)-.1)/.09); return G,{EXP+'eye-left-closure':bl,EXP+'eye-right-closure':bl,EXP+'mouth-corner-puller':.10+.4*k}
TOPZ=.735
def rbox(size,loc,m,bev=.012,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=(v.co.x*size[0],v.co.y*size[1],v.co.z*size[2])
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.49),segments=3,profile=.6,affect='EDGES'); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def cyl(r,h,loc,m,k=28,r2=None): r2=r if r2 is None else r2; V=[(rr*math.cos(a),rr*math.sin(a),z) for z,rr in((-h/2,r),(h/2,r2)) for a in np.linspace(0,2*math.pi,k+1)[:-1]]; o=mesh('c',V,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[tuple(range(k))[::-1],tuple(range(k,2*k))],m); o.location=loc; return o
wood=mat('wood',(.40,.23,.12),.42,.3,.12,5,bd=.01,col2=(.32,.17,.085),cs=2.5,stretch=(.4,6,6)); wall=mat('wall',(.17,.25,.30),.9,0); floor=mat('floor',(.30,.27,.25),.55,.2,.1,3,bd=.01); metal=mat('metal',(.10,.10,.11),.35,.3); P(metal)['Metallic'].default_value=.8; seatm=mat('seat',(.05,.06,.075),.85,0,.3,150,bd=.003); alu=mat('alu',(.55,.57,.60),.32,.2); P(alu)['Metallic'].default_value=.9; scr=mat('scr',(.02,.05,.10),.2,.6,emit=1.6,ec=(.45,.68,1)); white=mat('white',(.80,.80,.78),.35,.5); leafm=mat('leaf',(.05,.22,.07),.5,.3); pot=mat('pot',(.62,.55,.46),.6,.1); lampm=mat('lamp',(1,.85,.6),.4,0,emit=3.0,ec=(1,.80,.50)); art=mat('artw',(.75,.40,.22),.8,0,col2=(.18,.32,.40),cs=2.2)
mesh('fl',[(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[(0,1,2,3)],floor,False); mesh('w1',[(-6,1.9,0),(6,1.9,0),(6,1.9,4),(-6,1.9,4)],[(0,1,2,3)],wall,False); mesh('w2',[(-2.3,-6,0),(-2.3,6,0),(-2.3,6,4),(-2.3,-6,4)],[(0,1,2,3)],wall,False)
rbox((1.45,.66,.034),(0,-.70,TOPZ),wood); [rbox((.045,.045,TOPZ),(x,y,TOPZ/2),metal,.006) for x in(-.67,.67) for y in(-.98,-.42) if not(x>0 and y>-.5)]      # the near corner leg is left out so the legs stay visible
rbox((.33,.23,.014),(0,-.61,TOPZ+.024),alu,.006); rbox((.30,.10,.003),(0,-.565,TOPZ+.0325),mat('keys',(.03,.03,.035),.5,.1),.001); rbox((.33,.215,.008),(0,-.745,TOPZ+.125),alu,.004,(math.radians(-14),0,0)); sq=mesh('s',[(-.155,0,-.098),(.155,0,-.098),(.155,0,.098),(-.155,0,.098)],[(0,1,2,3)],scr,False); sq.location=(0,-.7395,TOPZ+.127); sq.rotation_euler=(math.radians(-14),0,0)
cyl(.038,.095,(.36,-.60,TOPZ+.065),white); cyl(.034,.004,(.36,-.60,TOPZ+.106),mat('cof',(.10,.045,.02),.2,.5)); rbox((.16,.22,.03),(-.42,-.62,TOPZ+.032),mat('bk',(.55,.16,.12),.7,.1),.004); rbox((.15,.21,.022),(-.415,-.615,TOPZ+.058),mat('bk2',(.85,.70,.35),.7,.1),.004)
CH=bpy.data.objects.new('chair',None); sc.collection.objects.link(CH); ch=[rbox((.48,.47,.075),(0,.02,SEAT-.035),seatm,.035),rbox((.44,.065,.50),(0,.285,SEAT+.36),seatm,.03,(math.radians(-7),0,0)),rbox((.05,.03,.30),(0,.30,SEAT+.05),metal,.01),cyl(.028,.30,(0,.03,.27),metal)]
for a in range(5): q=2*math.pi*a/5+.3; ch+=[rbox((.27,.045,.028),(.135*math.cos(q),.03+.135*math.sin(q),.095),metal,.01,(0,0,q)),cyl(.028,.03,(.27*math.cos(q),.03+.27*math.sin(q),.030),mat('wh',(.02,.02,.02),.5,.2))]
for o in ch: o.parent=CH
for o in(rbox((.62,.02,.80),(.55,1.88,1.55),art,.004),rbox((.66,.016,.84),(.55,1.89,1.55),white,.004)): pass
cyl(.13,.24,(-1.45,1.25,.12),pot,r2=.16)
for i in range(16): a=rnd.uniform(0,6.28); h=rnd.uniform(.55,1.15); r=rnd.uniform(.18,.42); C=spline([(0,0,.2),(r*.4*math.cos(a),r*.4*math.sin(a),h*.7),(r*math.cos(a),r*math.sin(a),h)],12); W_=np.interp(np.linspace(0,1,12),[0,.35,.7,1],[.008,.03,.045,.004]); s=A3([-math.sin(a),math.cos(a),0]); V=np.concatenate([C-s*W_[:,None],C+s*W_[:,None]]); o=mesh('lf',V,[(j,j+1,13+j,12+j) for j in range(11)],leafm); o.location=(-1.45,1.25,0)
light((2.6,-2.6,2.7),95,1.4,(1,.94,.86),(0,-.2,.8)); light((-2.0,-2.4,2.4),36,1.5,(.60,.76,1),(0,-.2,.8)); light((.9,1.6,2.6),42,1.0,(1,.80,.58),(0,0,.9)); LS=light((0,-.70,TOPZ+.16),2.2,.24,(.55,.75,1),(0,-.05,1.15)); BG.inputs['Color'].default_value=(.05,.07,.09,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=2.4
XN=[]
if XR:      # real left leg (BodyParts3D) placed on the shin bone of this man; mirrored for the right
    _l=open(HERE+'s_leg.py').read(); from bpgeo import *; from mathutils.bvhtree import BVHTree; K=.1; _part=part
    exec(_l[_l.index('SV,SF=outer()'):_l.index('# --- course of the vessels')].replace("if SHOT!='t8'","if True")); exec(_l[_l.index('PT=A3('):_l.index('# --- course')] if False else _l[_l.index('PT=A3('):_l.index('BONES=[')]); BONES=eval(_l[_l.index('BONES=[')+6:_l.index(']',_l.index('BONES=['))+1])
    P(musc)['Alpha'].default_value=.42; ZT=41.6; LEG=[]; BV=[];BF=[];k=0
    for n in BONES:
        V,F=part(n)
        if n in('FMA24475','FMA24487'): continue
        BV.append(V); BF.append(F+k); k+=len(V)
    LEG.append(mesh('bones',np.concatenate(BV)*K,np.concatenate(BF).tolist(),bone)); calf=[]
    for n,m in(('FMA45958',musc),('FMA45961',musc),('FMA22559',musc),('FMA264844',tend),('FMA22545',deepm)): V,F=part(n); V,F=sub(V,F,V[:,2]<39.5); calf.append(mesh(n,V*K,F.tolist(),m))
    LEG+=calf; cut_=lambda C,z=43:C[C[:,2]<z]
    VT=[FTube(cut_(off(PT,-.36,.05)),[.10,.18,.21,.23,.26,.30,.33],vein),FTube(np.concatenate([off(PT[:10],.40,.08),PT[10:12]+A3([.1,.05,0])]),[.09,.18,.22,.26],vein),FTube(cut_(GS),[.10,.14,.17,.20],vein),FTube(cut_(SS),[.10,.14,.16],vein)]; ATs=[FTube(cut_(off(PT,.02,-.30))[::-1],[.24,.17,.12],mat('a_',(.70,.02,.03),.3,.5,emit=.5,ec=(1,.10,.05)))]; LEG+=[v.o for v in VT+ATs]; RLEG=[]
    for o in LEG: c=o.copy(); sc.collection.objects.link(c); RLEG.append(c)
    kb,ab=A3([8.0,-6.6,41.0])*K,A3([8.05,-6.2,7.2])*K
    def place(P_):
        for sd,g,sx in(('L',LEG,1),('R',RLEG,-1)):
            kn,an=P_[f'lowerleg01.{sd}'],P_[f'foot.{sd}']; k0,a0=kb*A3([sx,1,1]),ab*A3([sx,1,1]); s=np.linalg.norm(kn-an)/np.linalg.norm(k0-a0); Rm=axr((0,0,1),0)@rotv(k0-a0,kn-an); M=np.eye(4); M[:3,:3]=Rm*s@np.diag([sx,1,1]); M[:3,3]=an-(Rm*s)@a0
            for o in g: o.matrix_world=Matrix(M.tolist())
    def xray(m):
        nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs['Surface'].links[0].from_socket; g=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],sp.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs['From Min'].default_value=.385; mr.inputs['From Max'].default_value=.455; mr.inputs['To Min'].default_value=1; mr.inputs['To Max'].default_value=0; nt.links.new(sp.outputs['Z'],mr.inputs['Value']); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(mr.outputs['Result'],mu.inputs[0]); mu.inputs[1].default_value=0
        tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(.12,.55,1,1); em.inputs['Strength'].default_value=.6; lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=.24; m1=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lw.outputs['Facing'],m1.inputs[0]); nt.links.new(tr.outputs[0],m1.inputs[1]); nt.links.new(em.outputs[0],m1.inputs[2]); m2=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mu.outputs[0],m2.inputs[0]); nt.links.new(src,m2.inputs[1]); nt.links.new(m1.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],out.inputs['Surface']); XN.append(mu.inputs[1])
    for m in {o.data.materials[0].name:o.data.materials[0] for o in p.obs}.values(): xray(m)
sc.cycles.transparent_max_bounces=8; WIDE=((2.12,-.98,1.16),(.04,-.27,.70),46); LEGS=((1.42,-.62,.44),(.05,-.335,.255),50); LEG2=((1.20,-.36,.38),(.06,-.32,.245),50); mx=lambda a,b,u:tuple(lerp(x,y,u) if i<2 else float(lerp(x,y,u)) for i,(x,y) in enumerate(zip(a,b)))
def pose(t):
    u=t/T; k=sm(t,.12,1.28) if SHOT=='t11' else 0; G,f=sitpose(t,k); R,P_=p.update(G,f); CH.location=(0,.16*sm(t,.35,1.1) if SHOT=='t11' else 0,0)
    if SHOT=='t1': c=mx(mx(WIDE,((1.98,-.92,1.08),(.04,-.28,.67),46),min(1,t/1.6)),LEGS,sm(t,1.35,2.75)); x=sm(t,EV['look']-.35,EV['look']+.35)
    if SHOT=='t5': c=mx(LEGS,LEG2,sm(u)); x=1
    if SHOT=='t11': c=mx(WIDE,((2.50,-1.30,1.28),(.0,-.27,.92),46),sm(t,.15,1.3)*(1-.0*u)); x=0
    if XR:
        place(P_)
        for i in XN: i.default_value=.95*x
        for o in LEG+RLEG: o.hide_render=x<.02
        off_=sm(t,.55,1.35) if SHOT=='t5' else .85; setph(vein,(.9*min(t,.9)+.08*t) if SHOT=='t5' else .22*t); P(musc)['Base Color'].default_value=(.52-.28*off_*(SHOT=='t5'),.05+.03*off_*(SHOT=='t5'),.04+.05*off_*(SHOT=='t5'),1)
    aim(*c); return dict(kneeL=P_['lowerleg01.L'],ankL=P_['foot.L'],kneeR=P_['lowerleg01.R'],ankR=P_['foot.R'],head=P_['head'],calf=(P_['lowerleg01.L']*.65+P_['foot.L']*.35)+A3([0,.05,0]))
for o_ in sc.objects:
    if o_.type=='LIGHT': o_.visible_camera=False
run(pose)
