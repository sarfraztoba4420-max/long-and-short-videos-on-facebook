# a man asleep in bed seen from above, his heart glowing through his chest. s1 = woken after four hours, s8 = a full night (ends on the first frame of s1)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); _T=T
from hblend import *
T=_T; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None; exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; rnd=random.Random(4)
b=Body(macro('male','caucasian',old=.35,muscle=.15,weight=.12),outfit='male_casualsuit01',hair='short02',shoes=None,skin='middleage_caucasian_male',eyes='brown',brows='eyebrow001')
TXD=A+'textures/'; hdye='hair_short02_dye'; hf=next((hdye+e for e in('.png','.jpg') if os.path.exists(TXD+hdye+e)),None); M_={}
if hf: M_['hair']=tmat('hair',hf,alpha=True,rough=.6,spec=.3,col=(.16,.10,.07))
p=Person(b,M_); B=b; TOP=.55      # mattress height
def body(t):
    G={}; X=A3([1,0,0]); br=math.sin(t*1.55); G['root']=axr(X,-90)
    for i,q in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[q]=axr(X,-90+(.35*br if i>1 else 0)+1.2*i)
    G['neck01']=axr(X,-90+14); G['head']=axr((0,0,1),-16)@axr(X,-90+20); H=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; G['_loc']=A3([0,-.02,0])-A3([0,0,H[2]])+A3([0,0,TOP+.125])
    for sd,sg in(('L',1),('R',-1)):
        if sd=='L': B.aim(G,'upperarm01.L',(.42,-.88,-.02),0,'lowerarm01.L'); B.aim(G,'lowerarm01.L',(-.62,-.70,.34),0,'wrist.L'); hand(G,'L',(-.92,-.30,.05),(-.05,.10,-1)); fingers(G,'L',[16,20,24,28])
        else: B.aim(G,'upperarm01.R',(-.80,.52,-.02),0,'lowerarm01.R'); B.aim(G,'lowerarm01.R',(.10,.98,.06),0,'wrist.R'); hand(G,'R',(.35,.92,.0),(.15,0,1)); fingers(G,'R',[34,38,42,46])
        B.aim(G,f'upperleg01.{sd}',(sg*.10,-1,.0),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.02,-1,-.02),0,f'foot.{sd}')
    return G
FACE={EXP+'eye-left-closure':1.,EXP+'eye-right-closure':1.,EXP+'eyebrows-left-inner-up':.35,EXP+'eyebrows-right-inner-up':.35,EXP+'mouth-open':.03,EXP+'mouth-corner-puller':.16}
R,P_=p.update(body(0),FACE); pts=[]
for o in p.obs: x=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',x); pts.append(x.reshape(-1,3).astype(float))
AV=np.concatenate(pts); chest=P_['spine01']*.45+P_['spine02']*.55; print('head',P_['head'].round(2),'chest',chest.round(2),'zmin',AV[:,2].min().round(3),'hand',P_['wrist.L'].round(2))
# ---- bed: mattress, sheet, pillow, headboard, duvet draped over the body up to the lower chest
def pm(n,c,r=.5,s=.3,bump=0,ns=30,sheen=0,emit=0,bd=.004): m=mat(n,c,r,0,bump,ns,emit=emit,spec=s,bd=bd); P(m)['Sheen Weight'].default_value=sheen; return m
def rbox(size,loc,m,bev=.03):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=(v.co.x*size[0],v.co.y*size[1],v.co.z*size[2])
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.49),segments=4,profile=.6,affect='EDGES'); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=loc; return o
sheet=pm('sheet',(.52,.56,.66),.9,.1,.5,260,.3); duv=pm('duv',(.10,.20,.40),.88,.1,.5,320,.4); duv2=pm('duv2',(.62,.66,.74),.88,.1,.5,320,.4); wood=pm('wood',(.16,.085,.045),.45,.3,.3,14); rug=pm('rug',(.10,.13,.20),.95,.1,.8,160)
HY=float(P_['head'][1]); rbox((1.56,2.12,.26),(0,HY-.74,TOP-.13),sheet,.09); rbox((1.66,2.16,.20),(0,HY-.74,.20),wood,.04); rbox((1.70,.07,1.05),(0,HY+.36,.62),wood,.03); [rbox((.40,.03,.44),(x,HY+.318,.86),pm('hbp',(.11,.15,.24),.85,.15,.4,200,.4),.05) for x in(-.63,-.21,.21,.63)]; mesh('fl',[(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[(0,1,2,3)],rug,False)
V,F=ball(64,34,1); V=A3(V); V=np.sign(V)*np.abs(V)**.66*A3([.36,.235,.085]); hd=P_['head']; d=np.linalg.norm((V[:,:2]+A3([0,.035]))/A3([.17,.15]),axis=1); V[:,2]-=.050*np.exp(-d**2)*(V[:,2]>0); V+=.012*A3([noise.noise(Vector((q*7).tolist())) for q in V])[:,None]*A3([0,0,1]); pil=mesh('pil',V,F,duv2); pil.location=(hd[0]*.5,HY+.055,TOP+.050)
V2=V*A3([1.0,1.0,.9]); p2=mesh('pil2',V2,F,duv2); p2.location=(-.02,HY+.20,TOP+.020); p2.rotation_euler=(.25,0,.05)
nx,ny=150,190; gx=np.linspace(-.92,.92,nx); y1=.055; gy=np.linspace(HY-1.86,y1,ny); HM=np.full((ny,nx),TOP+.012); q=AV[(AV[:,1]<y1+.03)]
ix=np.clip(((q[:,0]+.92)/1.84*(nx-1)).round().astype(int),0,nx-1); iy=np.clip(((q[:,1]-gy[0])/(gy[-1]-gy[0])*(ny-1)).round().astype(int),0,ny-1); np.maximum.at(HM,(iy,ix),q[:,2]+.030)
def blur(M,k):
    for _ in range(k): M=(M+np.roll(M,1,0)+np.roll(M,-1,0)+np.roll(M,1,1)+np.roll(M,-1,1))/5; M[0]=M[1]; M[-1]=M[-2]; M[:,0]=M[:,1]; M[:,-1]=M[:,-2]
    return M
D_=HM.copy()
for _ in range(170): D_=np.maximum(HM,(np.roll(D_,1,0)+np.roll(D_,-1,0)+np.roll(D_,1,1)+np.roll(D_,-1,1))/4-.00016); D_[0]=D_[1]; D_[-1]=D_[-2]; D_[:,0]=D_[:,1]; D_[:,-1]=D_[:,-2]
HM=blur(D_.copy(),14)+.012; W_=np.array([[noise.noise(Vector((x*2.3+.6*y,y*1.6-.8*x,3)))*.028+noise.noise(Vector((x*6+y*2,y*3.5-x*2,8)))*.013+.010*abs(noise.noise(Vector((x*3.2,y*9,1)))) for x in gx] for y in gy]); GX,GY=np.meshgrid(gx,gy); edge=np.clip((np.abs(GX)-.76)/.10,0,1); base_z=HM+W_+.030-edge**1.6*.34
def drape(t): br=.0065*(math.sin(t*1.55)+1); z=base_z+br*np.exp(-((GX-chest[0])/.20)**2-((GY-y1-.05)/.28)**2); return np.stack([GX-np.sign(GX)*edge*.03,GY,z],-1).reshape(-1,3)
gf=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; DV=mesh('duvet',drape(0),gf,duv); DV.modifiers.new('s','SOLIDIFY').thickness=.030
# folded-back top edge of the duvet, showing its pale lining
nf=26; def_=[]
for j in range(nf):
    f=j/(nf-1); yy=y1+.012-.22*f; iy_=np.clip((yy-gy[0])/(gy[-1]-gy[0])*(ny-1),0,ny-1); z=base_z[int(iy_)]+.030+.016*math.sin(math.pi*min(1,f*1.1))+.006*np.sin(gx*23+f*5); def_.append(np.stack([gx*1.0,np.full(nx,yy)+.012*np.sin(gx*9+1),z],-1))
FD=mesh('fold',A3(def_).reshape(-1,3),[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nf-1) for i in range(nx-1)],duv2); FD.modifiers.new('s','SOLIDIFY').thickness=.020
# ---- nightstand and alarm clock with real digits
NZ=.50; ck=pm('ck',(.02,.022,.028),.35,.5); seg=mat('seg',(1,.10,.04),.4,0,emit=6.0,ec=(1,.07,.02)); SEGS={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'}; DG=[]
def clock(m): sv.data.materials[0]=PI[0] if m==360 else PI[1] if m<1740 else PI[2]; return
phm=pm('ph',(.012,.013,.016),.25,.5); ph_=rbox((.078,.158,.009),(.395,HY-.235,TOP+.022),phm,.006); ph_.rotation_euler=(0,0,-.38); PI=[]
for nm in ('p6','p23','p7'):
    m=mat(nm,(0,0,0),.2,.6); nt=m.node_tree; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(HERE+f'tex/{nm}.png'); nt.links.new(tx.outputs['Color'],P(m)['Emission Color']); P(m)['Emission Strength'].default_value=2.2; m.cycles.emission_sampling='NONE'; PI.append(m)
sv=mesh('scr',[(-.035,-.075,.0052),(.035,-.075,.0052),(.035,.075,.0052),(-.035,.075,.0052)],[(0,1,2,3)],PI[0],False); l_=sv.data.uv_layers.new(name='uv'); l_.data.foreach_set('uv',np.float32([0,0,1,0,1,1,0,1])); sv.location=ph_.location; sv.rotation_euler=ph_.rotation_euler
# ---- the heart, true size and place: behind the breastbone, a little to his left, tip pointing left and down
O=None
exec(open(BPD+'organs.py').read()[open(BPD+'organs.py').read().index('def load('):open(BPD+'organs.py').read().index('def weld(')]); import re
HT=load('v1.3/models/VH_M_Heart.glb',lambda n:('ventricle' in n or 'atrium' in n)); VH=load('v1.4/models/3d-vh-m-blood-vasculature.glb',lambda n:bool(re.search('ascending_aorta|aortic_arch|pulmonary_trunk|superior_vena|left_anterior_desc|right_coronary',n)))
hv=np.concatenate([v for v,_ in HT.values()]); hc=hv.mean(0); HRo=[]; RB=axr((1,0,0),-90); C0=chest+A3([.022,.035,.030])
hm=mat('hrt',(.62,.03,.03),.30,.8,.5,70,emit=.3,ec=(1,.05,.03),bd=.003); hv_=mat('hve',(.95,.22,.10),.30,.8,emit=.35,ec=(1,.20,.08)); hb=mat('hvb',(.12,.22,.70),.30,.8,emit=.22,ec=(.15,.3,1)); HK=light(tuple(C0+A3([-.25,-.10,.42])),0,.10,(1,.93,.88),tuple(C0))
for n,(v,f) in list(HT.items())+list(VH.items()): m=hm if n in HT else (hb if 'cava' in n or 'pulm' in n else hv_); X0=((v-hc)*1.0)@RB.T; HRo.append((mesh(n,X0+C0,f,m),X0,n in HT and 'ventr' in n))
# clothes, skin and duvet turn see-through around the heart
XN=[]
def xray(m):
    nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs['Surface'].links[0].from_socket; g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeVectorMath'); s.operation='DISTANCE'; nt.links.new(g.outputs['Position'],s.inputs[0]); s.inputs[1].default_value=tuple(C0+A3([0,0,.05])); mr=nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs['From Min'].default_value=.085; mr.inputs['From Max'].default_value=.175; mr.inputs['To Min'].default_value=1; mr.inputs['To Max'].default_value=0; nt.links.new(s.outputs['Value'],mr.inputs['Value']); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(mr.outputs['Result'],mu.inputs[0]); mu.inputs[1].default_value=0
    tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(.15,.6,1,1); em.inputs['Strength'].default_value=.16; lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=.25; m1=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lw.outputs['Facing'],m1.inputs[0]); nt.links.new(tr.outputs[0],m1.inputs[1]); nt.links.new(em.outputs[0],m1.inputs[2]); m2=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mu.outputs[0],m2.inputs[0]); nt.links.new(src,m2.inputs[1]); nt.links.new(m1.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],out.inputs['Surface']); XN.append(mu.inputs[1])
for m in {o.data.materials[0].name:o.data.materials[0] for o in p.obs}.values(): xray(m)
xray(duv); xray(duv2); HL=bpy.data.lights.new('hl','POINT'); HL.energy=0; HL.color=(1,.10,.06); HL.shadow_soft_size=.05; ho=bpy.data.objects.new('hl',HL); sc.collection.objects.link(ho); ho.location=C0+A3([0,0,.32])
MOON=light((-2.6,HY-.4,3.0),46,1.2,(.42,.60,1),(0,HY-.6,TOP)); FILL=light((2.2,HY-2.6,2.6),12,1.6,(.45,.55,1),(0,HY-.7,TOP)); LAMP=light((1.15,HY+.05,1.10),0,.25,(1,.62,.30),(0,HY-.35,TOP)); PHL=light((.40,HY-.20,TOP+.10),.55,.10,(.55,.75,1),(.1,HY-.1,TOP+.35)); BG.inputs['Color'].default_value=(.010,.018,.050,1); BG.inputs['Strength'].default_value=1.0; sc.cycles.transparent_max_bounces=8; sc.cycles.max_bounces=2
def look(az,el,r,tg,l=50): a,e=math.radians(az),math.radians(el); tg=A3(tg,float); aim(tg+r*A3([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)]),tg,l)
WIDE=(9,58,2.62,(.10,HY-.36,TOP+.06)); CLOSE=(-10,64,1.30,(.02,float(chest[1])+.10,TOP+.12)); mixv=lambda a,b,u:tuple(lerp(x,y,u) if k==3 else float(lerp(x,y,u)) for k,(x,y) in enumerate(zip(a,b)))

MD=EV['mode']; phv=lambda t:t
def rateat(t): return EV['r0']+(EV.get('r1',EV['r0'])-EV['r0'])*sm(t,EV.get('slow',98),EV.get('slow',98)+1.0)
_ph=np.concatenate([[0],np.cumsum([rateat(i/240)/60/240 for i in range(int(T*240)+480)])])
SKO=max(p.obs,key=lambda o:len(o.data.vertices)); 
if MD=='rem':      # the eyes move under closed lids
    for o in p.obs:
        if o.name.split('.')[0].lower().startswith(('skin','body')): SKO=o
    EJ=[A3(P_[k]) for k in ('eye.L','eye.R')] if 'eye.L' in P_ else None; UPD=p.update; hd_=A3(P_['head']); rs=np.random.default_rng(8); JT=np.cumsum(rs.uniform(.14,.42,80)); JX=rs.choice([-1,-.6,.6,1,.8,-.8],80)*rs.uniform(.6,1,80); JZ=rs.uniform(-.45,.45,80)
def eyes(t,g):
    X=np.empty(len(SKO.data.vertices)*3,np.float32); SKO.data.vertices.foreach_get('co',X); X=X.reshape(-1,3).astype(float); i=int(np.searchsorted(JT,t)); k=sm(t,JT[i-1] if i else -1,(JT[i-1] if i else -1)+.07); a=(JX[i-1]*(1-k)+JX[i]*k)*g if i else 0; b=(JZ[i-1]*(1-k)+JZ[i]*k)*g if i else 0
    for e in EJ: q=X-e; r=np.linalg.norm(q,axis=1); m=(r<.021)&(q[:,2]>.004); n=q[m]/r[m][:,None]; d=A3([math.sin(a*.62),math.sin(b*.5),1.]); d/=np.linalg.norm(d); w=np.exp(-((1-n@d)/.045)); X[m]+=n*(w*.0022)[:,None]
    setv(SKO,X)
def pose(t):
    u=t/T; G=body(t); p.update(G,FACE); setv(DV,drape(t)); clock(EV.get('clock',23*60+1)); x=EV.get('xray',1.)*sm(t,EV.get('x0',-1),EV.get('x0',-1)+.6)
    for i_ in XN: i_.default_value=.94*x
    f=_ph[int(t*240)]%1; sq=math.exp(-(((f-.30+.5)%1-.5)/.12)**2); hot=1-sm(t,EV.get('slow',98),EV.get('slow',98)+1.) if EV.get('red',1) else 0
    for o,X0,ve in HRo: o.hide_render=x<.02; ve and setv(o,C0+X0*(1-.10*sq))
    P(hm)['Emission Strength'].default_value=(.30+1.30*sq)*x; P(hm)['Emission Color'].default_value=(1,.07+.20*(1-hot),.04+.22*(1-hot),1); HK.data.energy=3.4*x; HL.energy=(.45+1.6*sq)*x*(.45+.55*hot); HL.color=(1,.10+.35*(1-hot),.06+.40*(1-hot))
    if MD=='rem': eyes(t,sm(t,EV.get('rem',0),EV.get('rem',0)+.2)*(1-sm(t,EV.get('stop',98),EV.get('stop',98)+.2)))
    K=EV['cam']; a=b=K[-1]
    for p_,q_ in zip(K,K[1:]):
        if p_[0]<=t<=q_[0]: a,b=p_,q_; break
    k=0 if a is b else sm(t,a[0],b[0]); v=lambda i:a[i]*(1-k)+b[i]*k; tg=[a[4][i]*(1-k)+b[4][i]*k for i in range(3)]; ref=A3(P_['head']) if MD=='rem' else A3([.02,float(chest[1])+.10,TOP+.12]); look(v(1),v(2),v(3),ref+A3(tg),v(5)); return dict(heart=C0+A3([0,0,.10]),head=P_['head']+A3([0,.0,.15]),eyeL=tuple(P_['eye.L']) if 'eye.L' in P_ else (0,0,0),eyeR=tuple(P_['eye.R']) if 'eye.R' in P_ else (0,0,0))
for o_ in sc.objects:
    if o_.type=='LIGHT': o_.visible_camera=False
run(pose)
