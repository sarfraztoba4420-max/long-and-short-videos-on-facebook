# groups of real-looking people on a dark stage; some light up. EV: block=[[set, n, columns, x, y, dx, dy]], on=[[time, [people], colour r|g|y|b]], dim=time the others go dark, cam keys, mode stand|cheer, live=1 -> everyone breathes, go=[[time, [people], x shift]]
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CAST=dict(')]); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read())
BK,BR,GY,WH_,BL=(.10,.075,.06),(.30,.17,.09),(.55,.53,.50),(.78,.76,.72),(.62,.40,.20)
C=dict(
 y1=('female','african','young',.12,'female_casualsuit01','braid01','shoes02',None,dict(mu=.1,tex='f_teal.png')), y2=('male','asian','young',.12,'male_casualsuit03','short03','shoes02',BK,dict(ht=.1)), y3=('female','caucasian','young',.16,'female_casualsuit01','ponytail01','shoes03',BL,dict(ht=.1,tex='f_coral.png')),
 y4=('male','caucasian','young',.16,'male_casualsuit06','short02','shoes04',BR,dict(ht=.12,mu=.15,tex='m_navy.png')), y5=('female','asian','young',.14,'female_casualsuit01','toigo_blunt_bob','shoes03',BK,dict(tex='f_plum.png')), y6=('male','african','young',.16,'male_casualsuit05','short04','shoes03',BK,dict(mu=.2,ht=.1)),
 m1=('male','caucasian','middleage',.45,'male_casualsuit05','short02','shoes03',BR,dict(we=.35)), m2=('female','asian','middleage',.5,'female_casualsuit01','toigo_blunt_bob','shoes03',BK,dict(ht=.15,tex='f_plum.png')), m3=('male','african','middleage',.42,'male_casualsuit06','short04','shoes04',BK,dict(we=.2,tex='m_red.png')), m4=('female','african','middleage',.45,'female_casualsuit01','afro01','shoes03',BK,dict(we=.3,tex='f_coral.png')), m5=('female','caucasian','middleage',.42,'female_casualsuit01','elvs_reverse_french_braid_bun','shoes03',BR,dict(we=.1,tex='f_teal.png')), m6=('male','asian','middleage',.5,'male_casualsuit03','short03','shoes02',BK,dict(we=.15)),
 s1=('male','caucasian','middleage',.46,'male_elegantsuit01','short02','shoes06',BR,dict(ht=.1)), s2=('female','caucasian','middleage',.44,'female_elegantsuit01','ponytail01','shoes01',BR,dict(ht=.15)), s3=('male','african','middleage',.45,'male_elegantsuit01','short04','shoes06',BK,dict(mu=.2)), s4=('female','asian','middleage',.45,'toigo_female_suit','toigo_blunt_bob','shoes01',BK,dict()), s5=('male','asian','middleage',.5,'toigo_male_double-breasted_suit','short03','shoes06',BK,dict()), s6=('female','african','middleage',.48,'toigo_female_double-breasted_suit','afro01','shoes06',BK,dict(we=.2,ht=.1)),
 o1=('female','caucasian','old',.85,'toigo_female_suit','bob01','shoes01',WH_,dict(we=.15,ht=.1)), o2=('male','caucasian','old',.80,'male_worksuit01','short01','shoes05',GY,dict(we=.4)), o3=('male','asian','old',.80,'male_casualsuit06','short02','shoes04',GY,dict(tex='m_navy.png')), o4=('female','african','old',.80,'female_casualsuit01','bob01','shoes03',GY,dict(we=.25,tex='f_plum.png')), o5=('male','african','old',.82,'male_casualsuit05','short01','shoes03',WH_,dict(we=.15)))
SETS=dict(oneman=['m3'],onewoman=['m5'],y=['y1','y2','y3','y4','y5','y6'],ym=['y4','y2','y6'],yf=['y1','y3','y5'],m=['m1','m5','m3','m2','m6','m4','y4','y3'],s=['s1','s2','s3','s4','s5','s6'],o=['o1','o2','o3','o4','o5'],mix=['m1','y1','s3','m2','o2','y3','m3','m5','y2','m4'])
PO=[]; rs=random.Random(EV.get('seed',5))      # person: type, x, y, turn
for q in EV['block']:
    st,n,cols,x0,y0,dx,dy=q[:7]; L_=SETS[st]; last=None
    for i in range(n):
        r,c=divmod(i,cols); k=L_[(i+r*3)%len(L_)] if len(q)>7 else rs.choice([z for z in L_ if z!=last]); last=k; m_=min(cols,n-r*cols); PO.append([k,x0+(c-(m_-1)/2)*dx+(dx*.5*(r%2) if n>cols*3 else 0)+rs.uniform(-.05,.05)*dx,y0+r*dy+rs.uniform(-.06,.06)*dy,rs.uniform(-9,9)])
N=len(PO); PP={k:who(*C[k][:7],dye=C[k][7],**C[k][8]) for k in dict.fromkeys(q[0] for q in PO)}
def posed(p,t,q):
    global B
    B=p.b; G={}; X=(1,0,0); s=math.sin(t*1.4+q*2.1); ch=EV.get('mode')=='cheer'; j=0.
    if ch: h=(t*1.75+q*.37)%1; j=.13*max(0,math.sin(math.pi*min(1,h/.62))); kn=26*max(0,1-abs(h-.80)/.20)+10*(j>.02)
    else: kn=0
    G['root']=axr(X,kn*.18)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr((0,1,0),.5*s*(i+1)*.3)@axr(X,.35*s*(i>1)+kn*.22)
    G['neck01']=axr(X,0); G['head']=axr((0,0,1),4*math.sin(t*.7+q*3))@axr(X,1.2*math.sin(t*.9+q)-(7 if ch else 0))
    for sd,sg in(('L',1),('R',-1)):
        a=math.radians(kn); B.aim(G,f'upperleg01.{sd}',(sg*.06,-math.sin(a),-math.cos(a)),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.02,math.sin(a),-math.cos(a)),0,f'foot.{sd}'); G[f'foot.{sd}']=axr((0,0,1),sg*8)
        if ch: w_=.16*math.sin(t*9+q+sg); u_=A3([sg*(.46+.10*math.sin(q*5)),-.12,1.]); f_=A3([sg*(.10+w_),-.10,1.]); B.aim(G,f'upperarm01.{sd}',u_/np.linalg.norm(u_),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',f_/np.linalg.norm(f_),0,f'wrist.{sd}'); hand(G,sd,f_,A3([0,-1.,0])); fingers(G,sd,[6,5,6,9] if q%2 else [62,66,70,74])
        else: B.aim(G,f'upperarm01.{sd}',(sg*.19,.04,-1),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(sg*.05,-.20+.02*s,-1),0,f'wrist.{sd}'); hand(G,sd,(-sg*.02,-.14,-1),(-sg,.12,0)); fingers(G,sd,[14,17,20,24])
    R,P_=B.skel(G); lo=min(P_['foot.L'][2],P_['foot.R'][2]); lo0=min(B.J['foot.L'][0][2],B.J['foot.R'][0][2]); G['_loc']=A3([0,0,-B.floor-(lo-lo0)+j]); bl=max(0,1-abs(((t+q*1.37)%3.4)-.1)/.09); f={EXP+'eye-left-closure':bl,EXP+'eye-right-closure':bl,EXP+'mouth-corner-puller':.75 if ch else .26}
    if ch: f[EXP+'mouth-open']=.30+.16*math.sin(t*6+q*2)
    p.update(G,f)
HI_=dict(r=(1,.045,.030),g=(.06,1,.42),y=(1,.62,.05),b=(.08,.62,1)); VER={}
def variant(m,mode):      # n = as they are, d = in the dark, r/g/y/b = tinted and glowing
    k=(m.name,mode)
    if k in VER: return VER[k]
    if mode=='n': VER[k]=m; return m
    q=m.copy(); nt=q.node_tree; I=nt.nodes['Principled BSDF'].inputs; mx_=nt.nodes.new('ShaderNodeMix'); mx_.data_type='RGBA'; mx_.blend_type='MIX'; lk_=I['Base Color'].links
    if lk_: nt.links.new(lk_[0].from_socket,mx_.inputs['A'])
    else: mx_.inputs['A'].default_value=I['Base Color'].default_value
    if mode=='d': mx_.inputs['Factor'].default_value=.80; mx_.inputs['B'].default_value=(.020,.040,.075,1)
    else: mx_.inputs['Factor'].default_value=.60; mx_.inputs['B'].default_value=(*HI_[mode],1); nt.links.new(mx_.outputs['Result'],I['Emission Color']); I['Emission Strength'].default_value=.34; q.cycles.emission_sampling='NONE'
    nt.links.new(mx_.outputs['Result'],I['Base Color']); VER[k]=q; return q
COLN={}; need={'n','d'}|{c for _,_,c in EV.get('on',[])}
for k,p in PP.items():
    posed(p,0.,sum(map(ord,k))%7)
    for md in need:
        cl=bpy.data.collections.new(k+md)
        for o in p.obs:
            c=bpy.data.objects.new(o.name+md,o.data); c.material_slots[0].link='OBJECT'; c.material_slots[0].material=variant(o.data.materials[0],md); cl.objects.link(c)
        COLN[k,md]=cl
    for o in p.obs: o.hide_render=True; o.hide_viewport=False
IN=[]
for k,x,y,a in PO: e=bpy.data.objects.new('i',None); e.instance_type='COLLECTION'; e.instance_collection=COLN[k,'n']; sc.collection.objects.link(e); e.location=(x,y,0); e.rotation_euler=(0,0,math.radians(a)); IN.append(e)
rgm={c:mat('rg'+c,HI_[c],.4,0,emit=2.6,ec=HI_[c]) for c in HI_}; rt=Tube('rt',49,rgm['r'],7); rt.set([(.33*math.cos(a),.33*math.sin(a),.012) for a in np.linspace(0,2*math.pi,49)],.014); rt.o.hide_render=True; RNG={}
ON={}
for a,ds,c in EV.get('on',[]):
    for j,d in enumerate(ds): ON[d]=(a+j*EV.get('step',.05),c); o=bpy.data.objects.new('ring',rt.o.data.copy()); o.data.materials[0]=rgm[c]; sc.collection.objects.link(o); RNG[d]=o
W_=max([abs(q[1]) for q in PO]+[1.5]); D_=max([q[2] for q in PO]+[0]); floor((.016,.034,.066),.30,fade=(W_+2.5+D_*.5,W_+9+D_),c=(0,D_*.5)); studio((.028,.090,.165),(.004,.014,.032),.46,(.9,1.0)); light((-4-W_*.4,-6,5.2),620*(1+W_*.18),3,(1,.94,.88),(0,D_*.4,1.0)); light((5+W_*.4,-4,3.4),240*(1+W_*.18),3,(.65,.80,1),(0,D_*.4,1.0)); light((-2-W_*.5,D_+4.0,4.4),520*(1+W_*.12),2.6,(.40,.66,1),(0,D_*.5,1.2)); light((3+W_*.5,D_+4.0,4.2),420*(1+W_*.12),2.6,(.45,.70,1),(0,D_*.5,1.2)); sc.cycles.transparent_max_bounces=10; sc.cycles.max_bounces=3
CF=None
if EV.get('confetti') is not None:
    NC=260; cm=[mat('c%d'%i,c,.5,.2,emit=.35,ec=c) for i,c in enumerate(((1,.62,.05),(.06,.75,1),(1,.12,.35),(.1,.85,.4)))]; CF=[Batch('cf',[(-.03,-.018,0),(.03,-.018,0),(.03,.018,0),(-.03,.018,0)],[(0,1,2,3)],NC//4,m) for m in cm]; c0=rg.uniform(0,1,(4,NC//4,6))
def pose(t):
    dm=sm(t,EV['dim'],EV['dim']+.01) if 'dim' in EV else 0
    if EV.get('live',1): 
        for k,p in PP.items(): posed(p,t,sum(map(ord,k))%7)
    r={}
    for i,((k,x,y,a),e) in enumerate(zip(PO,IN)):
        st=ON.get(i); on=st and t>=st[0]; md=st[1] if on else ('d' if dm>.5 else 'n'); c=COLN[k,md]
        if e.instance_collection!=c: e.instance_collection=c
        z=1+(.13*max(0,1-abs(t-st[0]-.12)/.16) if st else 0); X_=x
        for g0,ids,dx_ in EV.get('go',[]):
            if i in ids: q=sm(t,g0,g0+1.1); X_+=dx_*q; z*=1.
        ap=EV.get('appear'); z*=back((t-ap-.9*((i*7919)%N)/N)/.35) if ap is not None else 1; e.scale=(max(.001,z),)*3; e.location=(X_,y,0); r[f'p{i}']=(X_,y,1.92)
        if i in RNG: q=back((t-st[0])/.3); RNG[i].location=(X_,y,0); RNG[i].scale=(max(.001,q*(1+.05*math.sin(t*5+i))),)*3; RNG[i].hide_render=q<=.001
    if CF:
        u=t-EV['confetti']
        for j,b in enumerate(CF): q=c0[j]; f=(u*.42+q[:,3])%1.; X=np.stack([(q[:,0]-.5)*7+.25*np.sin(t*2+q[:,4]*9),(q[:,1]-.6)*5,3.9-4.0*f],1); k_=np.where(u*.42+q[:,3]>=1,1.,0.)*(u>0)+np.where((u*.42+q[:,3]<1)&(u>0),1.,0.); b.set(A3([E(t*5+a_[4]*9,t*4+a_[5]*9,a_[3]*6)*max(1e-4,s_) for a_,s_ in zip(q,k_)]),X)
    keys([(a,b,c_,d,tuple(g),h) for a,b,c_,d,g,h in EV['cam']],t); return r
run(pose)
