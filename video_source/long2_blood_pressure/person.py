import sys,math,time,json,os; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp')
import bpy,numpy as np
from mathutils import Vector
HERE='/tmp/claude-0/s/403302907423/scratchpad/bp/'
bpy.ops.wm.read_factory_settings(use_empty=True)
from hblend import *
sc=bpy.context.scene
def sm(x,a=0.0,b=1.0): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def light(loc,e,s,col,tgt=(0,0,.8)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def pm(n,c,r=.5,s=.3,coat=0,emit=0,noise=0,ns=30): 
    m=tmat(n,None,col=c,rough=r,spec=s); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Coat Weight'].default_value=coat
    if emit: p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=emit
    if noise:
        nt=m.node_tree; z=nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=ns; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=noise; b.inputs['Distance'].default_value=.01; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],z.inputs['Vector']); nt.links.new(z.outputs['Fac'],b.inputs['Height']); nt.links.new(b.outputs['Normal'],p.inputs['Normal'])
    return m
def rbox(n,size,loc,m,bev=.02,rot=(0,0,0)):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=(v.co.x*size[0],v.co.y*size[1],v.co.z*size[2])
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.49),segments=4,profile=.6,affect='EDGES'); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def lathe(n,prof,loc,m,k=40):
    V=[(r*math.cos(2*math.pi*i/k),r*math.sin(2*math.pi*i/k),z) for r,z in prof for i in range(k)]; F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(prof)-1) for i in range(k)]; F+=[tuple(range(k))[::-1],tuple(range((len(prof)-1)*k,len(prof)*k))]
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); o.location=loc; return o
class Tube:
    def __init__(s,n,k,m,q=10):
        s.k,s.q=k,q; me=bpy.data.meshes.new(n); me.from_pydata([(0,0,0)]*(k*q),[],[(j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i) for j in range(k-1) for i in range(q)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); s.o=bpy.data.objects.new(n,me); sc.collection.objects.link(s.o)
    def set(s,ctrl,r):
        P=np.array(ctrl,float); t=np.linspace(0,1,s.k)[:,None]; n=len(P)-1; C=sum(math.comb(n,i)*t**i*(1-t)**(n-i)*P[i] for i in range(n+1)); d=np.gradient(C,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; u=np.cross(d,(.3,.2,1)); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(d,u); a=2*np.pi*np.arange(s.q)/s.q
        s.o.data.vertices.foreach_set('co',(C[:,None]+r*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*v[:,None])).astype(np.float32).ravel()); s.o.data.update()
# ------------------------------------------------------------------ the person
AGE=dict(old=.6,weight=.42,muscle=.25)
ex={'head/head-square':.5,'chin/chin-width-incr':.4,'head/head-fat-incr':.3,'stomach/stomach-tone-decr':.5}
Blong=Body(macro(**AGE,extra=ex),outfit='male_casualsuit02',hair='short04',brows='eyebrow010',shoes='shoes04',eyes='brown'); Bshort=Body(macro(**AGE,extra=ex),outfit='male_casualsuit04',hair='short04',brows='eyebrow010',shoes='shoes04',eyes='brown')
CHB=.0
cloth=lambda n:tmat('cl'+n,HERE+f'tex/shirt{n}.png',rough=.88,spec=.15,normal=f'outfit_male_casualsuit{n}_normal.jpg',sheen=.15)
skinm=tmat('skin','skin_middleage_caucasian_male_bare.jpg',rough=.48,spec=.35)
hairm=tmat('hair','hair_short04_dye.png',alpha=True,rough=.6,spec=.3,col=(.42,.38,.34))
PL=Person(Blong,{'outfit':cloth('02'),'body':skinm,'hair':hairm}); PS=Person(Bshort,{'outfit':cloth('04'),'body':skinm,'hair':hairm}); B=Blong
SEAT=.47
def palm(side):     # direction the palm faces in the rest pose
    J=B.J; w=J[f'wrist.{side}'][0]; n=np.cross(J[f'finger2-1.{side}'][0]-w,J[f'finger5-1.{side}'][0]-w); n/=np.linalg.norm(n); mid=J[f'finger3-2.{side}'][0]
    return n if (J[f'finger1-3.{side}'][1]-w)@n>0 else -n
def hand(G,side,d,n):     # fingers point along d, palm faces n
    J=B.J; d0=J[f'finger3-1.{side}'][0]-J[f'wrist.{side}'][0]; n0=palm(side)
    def fr(x,y): x=np.array(x,float); x/=np.linalg.norm(x); y=np.array(y,float); y-=x*(x@y); y/=np.linalg.norm(y); return np.stack([x,y,np.cross(x,y)],1)
    G[f'wrist.{side}']=fr(d,n)@fr(d0,n0).T
def fingers(G,side,curl,thumb=None):
    s=B.J; n=palm(side)
    for f in (2,3,4,5):
        d=s[f'finger{f}-1.{side}'][1]-s[f'finger{f}-1.{side}'][0]; ax=np.cross(d,n); c=curl[f-2] if hasattr(curl,'__len__') else curl
        for k in(1,2,3): b=f'finger{f}-{k}.{side}'; R,_=B.skel(G); G[b]=R[B.par[b]]@axr(ax,c)
    d=s[f'finger1-1.{side}'][1]-s[f'finger1-1.{side}'][0]; ax=np.cross(d,n)
    for k in(2,3): b=f'finger1-{k}.{side}'; R,_=B.skel(G); G[b]=R[B.par[b]]@axr(ax,thumb if thumb is not None else c*.5)
def lerp(a,b,u): return np.array(a,float)*(1-u)+np.array(b,float)*u
def lapfix(X,q,R,P):     # the shirt hem rests on the lap instead of hanging between the thighs
    if 'shirt' not in q:
        m=np.zeros(len(X)); 
        for f,u in zip(q['F'],q['U']):
            c=q['uv'][np.asarray(u,int)].mean(0)
            if 1-c[1]<.415: m[np.asarray(f,int)]=1
        q['shirt']=m>0
    hip=(P['upperleg01.L']+P['upperleg01.R'])/2; L=hip[2]+.092; w=np.clip((hip[1]-.03-X[:,1])/.07,0,1)*q['shirt']; low=np.maximum(0,L-X[:,2]); X=X.copy(); X[:,2]+=w*low*.86; X[:,1]-=w*np.minimum(low,.05)*.45; return X
def pose(legs=0,back=0,arm=0,phone=0,t=0,talk=0):   # each 0 = the mistake, 1 = corrected
    G={}; br=math.sin(t*1.5); H=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; hipz=SEAT+.105
    G['_loc']=np.array([0,-H[1]-.085*(1-back),hipz-H[2]]); X=(1,0,0)
    lean=(16*(1-back)-5*back); G['root']=axr(X,lean*.35); slump=(1-back)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr(X,lean*(.35+.13*i)+slump*5*i+br*.35)
    nod=2.2*talk*math.sin(t*5.2)*math.sin(t*1.7); G['neck01']=axr(X,lean*.5+slump*8)
    G['head']=axr((0,0,1),(1-phone)*9+3*math.sin(t*.7))@axr((0,1,0),-(1-phone)*9+2*talk*math.sin(t*2.1))@axr(X,-1+nod+4*slump)
    # legs: right thigh over the left knee, then both feet flat
    th=lerp((.02,-1,-.02),(.10,-1,-.015),legs); B.aim(G,'upperleg01.L',th,0,'lowerleg01.L'); B.aim(G,'lowerleg01.L',lerp((0,-.10,-1),(.0,-.02,-1),legs),0,'foot.L'); G['foot.L']=axr((0,0,1),6)
    lift=math.sin(math.pi*legs)*.25; d=lerp((.34,-.92,.24),(-.10,-1,-.015),legs)+np.array([0,0,lift]); B.aim(G,'upperleg01.R',d,0,'lowerleg01.R'); B.aim(G,'lowerleg01.R',lerp((.24,-.46,-.93),(0,-.02,-1),legs)+np.array([0,-lift*1.1,0]),0,'foot.R')
    R,_=B.skel(G); G['foot.R']=axr((0,0,1),-6*legs)@axr(X,(1-legs)*(-22+4*math.sin(t*2.6)))
    R,P=B.skel(G); S=P['upperarm01.L']
    # left (cuffed) arm: hanging -> resting on the table with the cuff at heart level
    aU=np.linalg.norm(B.J['lowerarm01.L'][0]-B.J['upperarm01.L'][0]); dz=min(aU*.95,S[2]-(TOPZ+.050)); hz=math.sqrt(aU*aU-dz*dz); u=arm
    ud=lerp((.07,.06,-1),np.array([hz*.80,-hz*.60,-dz])/aU,u); fd=lerp((.05,-.10,-1),(.12,-1,-.075),u)+np.array([.35,0,.25])*math.sin(math.pi*u)
    B.aim(G,'upperarm01.L',ud,0,'lowerarm01.L'); B.aim(G,'lowerarm01.L',fd,0,'wrist.L')
    hand(G,'L',lerp((.03,-.10,-1),(-.03,-1,.0),u),lerp((-1,0,.05),(-.15,0,1),u)); fingers(G,'L',float(lerp(12,17,u)))
    # right arm: phone at the ear -> hand resting on the thigh
    R,P=B.skel(G); hd=P['head']; Rh=G['head']; ear=hd+Rh@np.array([-.140,-.055,-.075]); lap=np.array([-.165,-.285,hipz+.118]); u=phone; mid=np.array([-.45,-.36,hipz+.42]); w=(1-u)**2*ear+2*u*(1-u)*mid+u*u*lap
    B.ik(G,'upperarm01.R','lowerarm01.R','wrist.R',w,lerp((-.55,-.55,-1),(-1,.75,-.45),u)); hand(G,'R',lerp((.12,.16,.95),(.16,-1,-.12),u),lerp((1,.20,-.05),(.05,-.12,-1),u)); fingers(G,'R',[float(lerp(q,9,u)) for q in(16,20,24,28)],float(lerp(20,8,u)))
    m=talk*max(0,math.sin(t*9.3)*.6+math.sin(t*14.1+1)*.4+.15); bl=max(0,1-abs(((t+.6)%3.1)-.08)/.08)
    face={'expression/units/caucasian/mouth-open':.38*m,'expression/units/caucasian/eye-left-closure':bl,'expression/units/caucasian/eye-right-closure':bl,'expression/units/caucasian/mouth-corner-puller':.25+.25*phone}
    return G,face
PL.lap=PS.lap=lapfix
TOPZ=.745
# ------------------------------------------------------------------ the room
wall=pm('wall',(.10,.17,.20),.9,.1,noise=.05,ns=60); floor=pm('floor',(.20,.11,.06),.45,.35); wood=pm('wood',(.34,.18,.085),.42,.35,coat=.2); seatm=pm('seat',(.07,.19,.24),.8,.2,noise=.25,ns=220); metal=pm('metal',(.05,.05,.055),.35,.5); white=pm('white',(.82,.84,.86),.32,.45,coat=.3); dark=pm('dark',(.012,.014,.018),.25,.5,coat=.5); cuffm=pm('cuff',(.035,.075,.17),.72,.25,noise=.35,ns=420); velcro=pm('velcro',(.16,.19,.24),.95,.1); tubem=pm('tube',(.03,.03,.035),.4,.4); leaf=pm('leaf',(.05,.20,.06),.5,.3); pot=pm('pot',(.65,.60,.52),.6,.3); art=pm('art',(.62,.33,.16),.8,.1); art2=pm('art2',(.75,.70,.60),.8,.1)
rbox('floor',(9,9,.1),(0,0,-.05),floor,.001); rbox('wall',(9,.1,4),(0,1.35,2),wall,.001); rbox('skirt',(9,.03,.12),(0,1.29,.06),pm('sk',(.55,.56,.56),.6),.005)
CH=[rbox('seat',(.47,.47,.07),(0,-.045,SEAT-.045),seatm,.03),rbox('back',(.45,.055,.50),(0,.178,SEAT+.33),seatm,.026,(-.09,0,0))]
for x in(-.19,.19):
    lathe('leg',[(.013,0),(.018,SEAT-.07)],(x,-.23,0),metal,16); lathe('leg',[(.013,0),(.018,SEAT-.07)],(x,.14,0),metal,16); rbox('post',(.03,.02,.30),(x,.158,SEAT+.06),metal,.008,(-.09,0,0))
rbox('top',(.80,.92,.035),(.665,-.36,TOPZ-.0175),wood,.014)
for x in(.33,.99):
    for y in(-.76,.04): lathe('tleg',[(.016,0),(.024,TOPZ-.035)],(x,y,0),metal,16)
rbox('pic',(.62,.03,.78),(-1.05,1.27,1.62),pm('frame',(.03,.03,.03),.4),.008); rbox('picin',(.54,.012,.70),(-1.05,1.25,1.62),art2,.002); a1=lathe('sun',[(.13,0),(.13,.004)],(-1.00,1.242,1.70),art); a1.rotation_euler=(math.pi/2,0,0); rbox('hill',(.54,.006,.20),(-1.05,1.24,1.37),pm('hill',(.12,.28,.27),.8),.002)
lathe('pot',[(.10,0),(.15,.30),(.145,.31),(.12,.29)],(1.25,.85,0),pot)
rg=np.random.default_rng(5)
for i in range(16):
    a=i*2.4; L=.45+.35*rg.random(); tilt=.25+.6*rg.random(); n=9; V=[];
    for j in range(n):
        u=j/(n-1); r=L*math.sin(tilt)*u; z=.28+L*(math.cos(tilt)*u-.35*u*u*tilt)+.35*u; ww=.055*math.sin(math.pi*min(1,u*.93+.07))**.8+.003
        c=(r*math.cos(a),r*math.sin(a),z); V+=[(c[0]-ww*math.sin(a),c[1]+ww*math.cos(a),c[2]+.012),(c[0],c[1],c[2]),(c[0]+ww*math.sin(a),c[1]-ww*math.cos(a),c[2]+.012)]
    F=[(3*j+k,3*j+k+1,3*j+k+4,3*j+k+3) for j in range(n-1) for k in(0,1)]; me=bpy.data.meshes.new('lf'); me.from_pydata(V,[],F); me.materials.append(leaf); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new('lf',me); sc.collection.objects.link(o); o.location=(1.25,.85,0)
lathe('lampb',[(.08,0),(.085,.012),(.015,.02),(.012,.33)],(.93,-.02,TOPZ),metal); shade=lathe('shade',[(.13,.30),(.085,.47)],(.93,-.02,TOPZ),pm('shade',(1,.72,.42),.8,emit=2.2))
mug=lathe('mug',[(.036,0),(.040,.09),(.036,.09),(.033,.012)],(.86,-.60,TOPZ),pm('mugm',(.70,.20,.13),.3,.5,coat=.4))
# monitor: body, tilted face with a screen; SCR = screen corners for the numbers drawn later
MON=np.array([.60,-.62,TOPZ]); MR=np.array(axr((0,0,1),-16)@axr((1,0,0),24)); from mathutils import Matrix
def place(o,p): o.matrix_world=Matrix.Translation(Vector(MON+MR@np.array(p)+np.array([0,0,.052])))@Matrix(MR.tolist()).to_4x4()
mb=rbox('mon',(.135,.175,.055),(0,0,0),white,.02); place(mb,(0,0,0)); sr=rbox('scr',(.105,.108,.004),(0,0,0),dark,.002); place(sr,(0,.022,.0275)); bt=lathe('btn',[(.017,0),(.015,.006)],(0,0,0),pm('blue',(.05,.25,.75),.35,.4),32); place(bt,(0,-.060,.0265))
SCR=np.array([MON+MR@np.array([x,y,.0302])+np.array([0,0,.052]) for x,y in((-.049,.073),(.049,.073),(.049,-.029),(-.049,-.029))])
tube=Tube('hose',60,tubem); ph=rbox('phone',(.072,.150,.009),(0,0,0),dark,.004); 
# ------------------------------------------------------------------ cuff fitted to the measured arm, lower edge about 2.5 cm above the elbow
Lh,Le=B.J['upperarm01.L'][0],B.J['lowerarm01.L'][0]; ad=(Le-Lh)/np.linalg.norm(Le-Lh); AL=np.linalg.norm(Le-Lh); c0,c1=AL-.160,AL-.025
wa=B.W[PL.used][:,[B.bi['upperarm01.L'],B.bi['upperarm02.L']]].sum(1); av=B.B[Bshort and PS.used] if False else B.B[:13380]; q=(av-Lh)@ad; rad=(av-Lh)-q[:,None]*ad; wa=B.W[:13380][:,[B.bi['upperarm01.L'],B.bi['upperarm02.L']]].sum(1); sel=(wa>.8)&(q>c0-.02)&(q<c1+.02); u1=np.cross(ad,(0,1,0)); u1/=np.linalg.norm(u1); u2=np.cross(ad,u1); an=np.arctan2(rad[sel]@u2,rad[sel]@u1); rr=np.linalg.norm(rad[sel],axis=1)
NA,NZ=64,22
def armr(a,z): w=np.exp(-((np.angle(np.exp(1j*(an-a))))/.35)**2-((q[sel]-z)/.03)**2); return (w*rr).sum()/w.sum()
CR=np.array([[armr(2*math.pi*i/NA,c0+(c1-c0)*j/(NZ-1)) for i in range(NA)] for j in range(NZ)]); print('arm radius cm',(CR.mean()*100).round(2),'upper arm length',round(AL,3))
me=bpy.data.meshes.new('cuff'); fac=[(j*NA+i,j*NA+(i+1)%NA,(j+1)*NA+(i+1)%NA,(j+1)*NA+i) for j in range(NZ+3) for i in range(NA)]; me.from_pydata([(0,0,0)]*(NA*(NZ+4)),[],fac); me.polygons.foreach_set('use_smooth',[True]*len(fac)); me.materials.append(cuffm); me.materials.append(velcro); co_=bpy.data.objects.new('cuff',me); sc.collection.objects.link(co_)
for k,f in enumerate(me.polygons):
    i=k%NA; j=k//NA
    if 40<=i<54 and 4<=j<NZ-2: f.material_index=1
def cuffset(R,P,infl,sleeve):
    b='upperarm02.L'; J0=B.J[b][0]; V=[]
    for j in range(-2,NZ+2):
        jj=min(NZ-1,max(0,j)); u=jj/(NZ-1); z=c0+(c1-c0)*u; edge=(1-abs(2*u-1)**6)
        for i in range(NA):
            a=2*math.pi*i/NA; r=CR[jj,i]+(.0035+.004*sleeve) + (0 if j<0 or j>=NZ else edge*(.0075+.011*infl*(1+.12*math.cos(3*a))))
            if j==-2 or j==NZ+1: r=CR[jj,i]*.8
            V.append(Lh+ad*z+r*(math.cos(a)*u1+math.sin(a)*u2))
    V=(np.array(V)-J0)@R[b].T+P[b]; me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.update(); return V.reshape(NZ+4,NA,3)
def setup(t=0,sleeve=1,infl=.35,**k):
    G,face=pose(t=t,**k); p,h=(PL,PS) if sleeve else (PS,PL)
    for o in p.obs: o.hide_render=False
    for o in h.obs: o.hide_render=True
    R,P=p.update(G,face); V=cuffset(R,P,infl,sleeve); out=V[NZ+0,34]; port=MON+MR@np.array([.03,.088,0])+np.array([0,0,.045]); d=(P['lowerarm01.L']-P['upperarm02.L']); d/=np.linalg.norm(d)
    tube.set([out,out+d*.10+np.array([.03,0,0]),lerp(out,port,.45)+np.array([.10,.03,-.16 if k.get('arm',0)<.5 else -.02]),port+np.array([.02,.16,.02]),port],.0032)
    Rh=R['head']; c=P['head']+Rh@np.array([-.094,-.052,.022]); y=Rh@np.array([.02,.42,.90]); y/=np.linalg.norm(y); z=Rh@np.array([-1,-.12,0]); z-=y*(y@z); z/=np.linalg.norm(z); M=np.stack([np.cross(y,z),y,z],1)
    ph.matrix_world=Matrix.Translation(Vector(c))@Matrix(M.tolist()).to_4x4(); ph.hide_render=k.get('phone',0)>.25
    return R,P
light((-2.2,-3.0,2.6),150,1.6,(1,.93,.85)); light((2.6,-2.6,2.2),70,2,(.72,.86,1)); light((-1.8,1.0,2.6),70,1.0,(.55,.78,1)); light((.93,-.02,1.25),6,.2,(1,.7,.4),(.4,0,.8))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(.10,.13,.17,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=.6
cam=bpy.data.cameras.new('c'); cam.lens=50; cam.sensor_width=36; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
def aim(pos,tgt,lens=50): co.location=pos; co.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens; cam.dof.focus_distance=(Vector(tgt)-Vector(pos)).length
sc.render.engine='CYCLES'; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.cycles.transparent_max_bounces=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.render.use_persistent_data=True; sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'

LIGHTS=[o for o in bpy.data.objects if o.type=='LIGHT']
def mood_red():      # emergency section: darker room, red key
    for o,(e,c) in zip(LIGHTS,((85,(1,.55,.47)),(45,(.55,.70,1)),(95,(1,.22,.16)),(4,(1,.6,.35)))): o.data.energy=e; o.data.color=c
    w.node_tree.nodes['Background'].inputs['Strength'].default_value=.22
