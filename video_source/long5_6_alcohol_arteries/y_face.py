# one face from 20 to 60: shape, skin and hair age together. EV: age=[[t,years],...], cam rows [t,azimuth,distance,height offset,lens]
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CAST=dict(')]); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); X_=(1,0,0); Y_=(0,1,0); Z_=(0,0,1)
_c=open('/tmp/claude-0/s/403302907423/scratchpad/lng/x_crowd.py').read()
ARG=('male_casualsuit06','short02','shoes04'); PQ=[who('male','caucasian','young',.04,*ARG,mu=.12,we=.02,tex='m_navy.png'),who('male','caucasian','old',.86,*ARG,mu=-.05,we=.26,tex='m_navy.png')]
T3=[next(T_+f for f in(f'skin_{a}_caucasian_male_bare.jpg',f'skin_{a}_caucasian_male.jpg') if os.path.exists(T_+f)) for a in('young','middleage','old')]; print([os.path.basename(x) for x in T3])
sk=mat('sk3',(1,1,1),.46,.0,.10,900,bd=.0004); nt=sk.node_tree; TI=[]
for f in T3: t_=nt.nodes.new('ShaderNodeTexImage'); t_.image=bpy.data.images.load(f,check_existing=True); TI.append(t_)
def mixn(a,b,mode='MIX'): m=nt.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type=mode; nt.links.new(a,m.inputs['A']); nt.links.new(b,m.inputs['B']); return m
MA=mixn(TI[0].outputs['Color'],TI[1].outputs['Color']); MB=mixn(MA.outputs['Result'],TI[2].outputs['Color']); nt.links.new(MB.outputs['Result'],P(sk)['Base Color']); P(sk)['Subsurface Weight'].default_value=.10; P(sk)['Subsurface Scale'].default_value=.004; P(sk)['Subsurface Radius'].default_value=(1,.35,.2)
hm=tmat('hair3','hair_short02_dye.png' if os.path.exists(T_+'hair_short02_dye.png') else 'hair_short02.png',alpha=True,rough=.55,spec=.3,col=(.2,.12,.07)); HMX=next(n for n in hm.node_tree.nodes if n.type=='MIX'); bw=next(q for o,q in PQ[0].po if q['kind']=='eyebrows'); bm_=None
for i,(o,q) in enumerate(PQ[0].po):
    if q['kind']=='hair': o.data.materials[0]=hm
    if q['kind']=='eyebrows': bm_=o.data.materials[0]
PQ[0].body.data.materials[0]=sk; [setattr(o,'hide_render',True) for o in PQ[1].obs]
def pz(t):
    G={}; br=math.sin(t*1.7); G['root']=axr(X_,0)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr(X_,.3*br*(i>1))
    G['neck01']=axr(X_,2); G['head']=axr(Z_,EV.get('turn',5)*math.sin(t*1.05+.4))@axr(X_,-2+1.5*math.sin(t*1.3))
    for sd,sg in(('L',1),('R',-1)): B.aim(G,f'upperarm01.{sd}',(sg*.19,.04,-1),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(sg*.05,-.15,-1),0,f'wrist.{sd}'); B.aim(G,f'upperleg01.{sd}',(sg*.05,0,-1),0,f'lowerleg01.{sd}')
    return G
studio((.050,.135,.215),(.004,.012,.028),.55,(.9,1.0)); LT=[light((-1.5,-1.7,.55),60,.9,(1,.94,.86)),light((1.7,-1.1,.2),26,1.0,(.62,.80,1)),light((1.0,1.5,.9),70,.8,(.45,.70,1)),light((-1.2,1.3,.8),45,.8,(1,.62,.36))]; LO=[Vector(l.location) for l in LT]; cam.dof.use_dof=True; cam.dof.aperture_fstop=2.8
def pose(t):
    global B
    ag=float(np.interp(t,[a for a,_ in EV['age']],[b for _,b in EV['age']])); k=(ag-20)/40; X=[]; HP=[]; bl=max(0,1-abs(((t+.5)%2.3)-.1)/.09); f={EXP+'eye-left-closure':bl,EXP+'eye-right-closure':bl,EXP+'mouth-corner-puller':.12}
    for p_ in PQ:
        B=p_.b; R,P_=p_.update(pz(t),f); HP.append(P_['head']); q=[]
        for o in p_.obs: a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); q.append(a)
        X.append(q)
    for o,a,b in zip(PQ[0].obs,*X): o.data.vertices.foreach_set('co',a*(1-k)+b*k); o.data.update()
    MA.inputs['Factor'].default_value=sm(k,.05,.55); MB.inputs['Factor'].default_value=sm(k,.48,1.); g=sm(k,.30,1.); HMX.inputs['B'].default_value=(*mixc((.20,.115,.060),(.66,.65,.63),g),1); h=A3(HP[0])*(1-k)+A3(HP[1])*k; c=h+A3([0,-.045,.055])
    for l,o in zip(LT,LO): l.location=Vector(c)+o; l.rotation_euler=(Vector(c)-l.location).to_track_quat('-Z','Y').to_euler()
    keys([(a,b_,d,float(c[2])+z,(float(c[0]),float(c[1]),float(c[2])-.01),ln) for a,b_,d,z,ln in EV['cam']],t); cam.dof.focus_distance=float(np.linalg.norm(A3(co.location)-(c+A3([0,-.07,0])))); return dict(face=c,top=c+A3([0,0,.17]))
run(pose)
