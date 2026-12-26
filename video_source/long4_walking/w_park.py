import os
# people walking (or stretching) in a park; light, season, people and camera come from EV. they face -y, x = their left
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
def who(sex,race,agek,old,outfit,hair,shoes,dye=None,eyes='brown',mu=0,we=0,ht=0,brows='eyebrow001',tex=None,ocol=None):
    b=Body(macro(sex,race,old=old,muscle=mu,weight=we,height=ht),outfit=outfit,hair=hair,shoes=shoes,skin=f'{agek}_{race}_{sex}',eyes=eyes,brows=brows); m={}
    if dye: f=f'hair_{hair}_dye.png'; m['hair']=tmat('hair',f if os.path.exists(T_+f) else f.replace('.png','.jpg'),alpha=True,rough=.6,spec=.3,col=dye)
    if tex: m['outfit']=tmat('cloth',HERE+'tex/'+tex,rough=.85,spec=.15,sheen=.2)
    if ocol: f=next((T_+f'outfit_{outfit}_dye'+e for e in('.png','.jpg') if os.path.exists(T_+f'outfit_{outfit}_dye'+e)),None); m['outfit']=tmat('cloth',f,rough=.85,spec=.15,sheen=.2,col=ocol,alpha=False)
    return Person(b,m)
CAST=dict(man=lambda:who('male','caucasian','middleage',.40,'male_casualsuit06','short02','shoes04',dye=(.17,.10,.06),mu=.12,we=.12,ht=.12,tex='m_red.png'),
 woman=lambda:who('female','african','middleage',.35,'female_casualsuit01','ponytail01','shoes03',we=.15,ht=.1,dye=(.12,.08,.06),tex='f_coral.png'),
 oldm=lambda:who('male','asian','old',.82,'male_casualsuit06','short01','shoes04',dye=(.60,.59,.57),we=.18,tex='m_navy.png'),
 oldw=lambda:who('female','caucasian','old',.85,'female_casualsuit01',os.environ.get('OH','elvs_reverse_french_braid_bun'),'shoes03',dye=(.72,.67,.63),we=.18,ht=.05,tex='f_plum.png'),
 girl=lambda:who('female','asian','young',.18,'female_casualsuit01','ponytail01','shoes03',dye=(.05,.04,.035),ht=.12,tex='f_teal.png'),
 friend=lambda:who('male','african','middleage',.42,'male_casualsuit05','short04','shoes03',dye=(.05,.04,.035),mu=.12,we=.2))
WDX='/tmp/claude-0/s/403302907423/scratchpad/walk/'; CY=.98; _g=np.linspace(0,1,201)
def _s(k,v):
    k=np.array(k)/100; y=np.interp(_g,k,v)
    for _ in range(60): y[:-1]=(np.roll(y[:-1],1)+2*y[:-1]+np.roll(y[:-1],-1))/4; y[-1]=y[0]
    return y
hip=_s([0,10,30,50,60,72,86,100],[31,28,6,-16,-6,20,34,31]); kne=_s([0,14,38,50,62,73,86,96,100],[5,17,5,12,40,62,34,4,5]); ank=_s([0,7,20,42,52,63,76,100],[0,6,-2,-10,-2,19,2,0]); I_=lambda y,x:float(np.interp(x%1,_g,y))
def gait(t,ph0=0.,amp=1.):
    G={}; X=(1,0,0); ph=t/CY+ph0; G['root']=axr((0,0,1),-5*amp*math.cos(2*math.pi*ph))@axr(X,3*amp)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr((0,0,1),-(2.6-2.8*i)*amp*math.cos(2*math.pi*ph))@axr(X,3.0*amp)
    G['neck01']=axr(X,2); G['head']=axr((0,0,1),2*math.sin(t*.9)+EV.get('turn',0))@axr(X,-1+EV.get('nod',0))
    for sd,sg,q in(('L',1,0),('R',-1,.5)):
        h,k,a=(amp*I_(y,ph+q) for y in(hip,kne,ank)); hr=math.radians(h); kr=math.radians(h-k); B.aim(G,f'upperleg01.{sd}',(sg*.03,-math.sin(hr),-math.cos(hr)),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(-sg*.02,-math.sin(kr),-math.cos(kr)),0,f'foot.{sd}'); G[f'foot.{sd}']=axr((0,0,1),sg*5)@axr(X,-(h-k)+a); G[f'toe1-1.{sd}']=G[f'foot.{sd}']
        s=amp*math.cos(2*math.pi*(ph+q-.03)); f=math.radians(-24*s+2); B.aim(G,f'upperarm01.{sd}',(sg*.17,-math.sin(f),-math.cos(f)),0,f'lowerarm01.{sd}'); e=math.radians(-24*s+2+38*(.35+.65*amp)-12*s); B.aim(G,f'lowerarm01.{sd}',(-sg*.05,-math.sin(e),-math.cos(e)),0,f'wrist.{sd}'); d=A3([-sg*.10,-math.sin(e),-math.cos(e)]); hand(G,sd,d,A3([-sg,.05,0])); fingers(G,sd,[32,36,40,44])
    return G
def stretch(t,ph0=0.):      # standing side stretch: one arm over the head, the body bends to the other side
    G={}; X=(1,0,0); k=math.sin(t*1.25+ph0); sg0=1 if k>0 else -1; b_=11*abs(k)**.8*(-sg0); up=abs(k)**.35; G['root']=axr((0,1,0),b_*.15)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr((0,1,0),b_*(.45+.25*i))
    G['neck01']=axr((0,1,0),b_*1.55); G['head']=axr((0,1,0),b_*1.45)
    for sd,sg in(('L',1),('R',-1)):
        B.aim(G,f'upperleg01.{sd}',(sg*.13,0,-1),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.10,0,-1),0,f'foot.{sd}'); G[f'foot.{sd}']=axr((0,0,1),sg*9)
        if sg==sg0: u_=lerp((sg*.95,0,.10),(sg*.20,-.05,1.),up); u_=u_/np.linalg.norm(u_); l_=lerp((sg*.9,0,.4),(-sg*.62,-.08,.78),up); l_=l_/np.linalg.norm(l_)
        else: u_=A3([sg*.50,.10,-.86]); l_=A3([-sg*.62,-.42,-.66]); l_=l_/np.linalg.norm(l_)
        B.aim(G,f'upperarm01.{sd}',u_,0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',l_,0,f'wrist.{sd}'); hand(G,sd,l_,A3([-sg,0,.1]) if sg!=sg0 else A3([0,1.,0])); fingers(G,sd,[12,14,16,20])
    return G
PPL=[]
for q in EV.get('who',[['man',0,0,0]]): p_=CAST[q[0]](); PPL.append((p_,*q[1:]))
SM=[]
for p_,*_ in PPL: b_=p_.b; SM.append([np.where((b_.W[:13380][:,[i for n,i in b_.bi.items() if (n.startswith('foot') or n.startswith('toe')) and n.endswith(sd)]].sum(1)>.6))[0] for sd in 'LR'])
def ground(p_,S_,G):
    b_=p_.b; R,P_=b_.skel(G); X=b_.B[:13380]; z=[]
    for s,sd in zip(S_,'LR'): Q=(X[s]-b_.J[f'foot.{sd}'][0])@R[f'foot.{sd}'].T+P_[f'foot.{sd}']; k=np.argmin(Q[:,2]); z.append((Q[:,2].min(),Q[k,1]))
    return min(z)
B=PPL[0][0].b; gz=[ground(PPL[0][0],SM[0],gait(i/54*CY)) for i in range(54)]; v=float(np.median([(gz[(i+1)%54][1]-gz[i][1])/(CY/54) for i in range(54)])); MODE=EV.get('mode','walk'); v=v if MODE=='walk' else 0.
# ---- season and light: grass, second grass, leaves x3, sun (energy, colour, elevation, direction), sky low, sky high, strength
SEA=dict(morning=((.09,.26,.05),(.16,.34,.07),((.16,.36,.07),(.24,.40,.07),(.10,.29,.08)),(3.6,(1,.84,.62),24,-46),(1,.80,.58),(.36,.60,.95),.80),
 noon=((.08,.25,.05),(.14,.33,.07),((.13,.34,.07),(.20,.40,.08),(.08,.27,.08)),(3.8,(1,.95,.86),52,-38),(.70,.86,1),(.20,.48,.92),.85),
 spring=((.12,.34,.06),(.20,.44,.08),((.95,.52,.66),(.98,.68,.78),(.30,.48,.12)),(3.4,(1,.93,.82),44,-38),(.86,.92,1),(.36,.64,.98),.90),
 autumn=((.30,.26,.07),(.40,.30,.08),((.85,.24,.03),(.92,.46,.04),(.62,.12,.03)),(3.5,(1,.80,.55),28,-44),(1,.86,.66),(.42,.62,.88),.80),
 winter=((.86,.90,.96),(.94,.96,1.),((.90,.94,1.),(.84,.90,.98),(.94,.97,1.)),(2.3,(1,.93,.86),26,-40),(.86,.92,1),(.60,.76,.95),.95),
 sunset=((.13,.19,.05),(.20,.24,.06),((.20,.25,.06),(.28,.26,.06),(.14,.19,.06)),(4.0,(1,.55,.27),13,-58),(1,.44,.16),(.30,.30,.62),.62))
SK=EV.get('sky','morning'); g1,g2,lc,(se,scol,sel,saz),s0,s1,sst=SEA[SK]; WIN=SK=='winter'
grass=mat('grass',g1,.9,0,.6,9,bd=.05,col2=g2,cs=2.5); path=mat('path',(.55,.46,.36) if not WIN else (.70,.72,.76),.9,0,.35,40,bd=.01,col2=(.48,.40,.31) if not WIN else (.60,.63,.68),cs=6); trunk=mat('trunk',(.18,.10,.05),.9,0,.8,12,bd=.03,stretch=(1,1,.25)); lv=[mat('l%d'%i,c,.75,.05,.9,3.5,bd=.25,col2=tuple(x*(.62 if not WIN else .9) for x in c),cs=2.2) for i,c in enumerate(lc)]; hillm=mat('hill',tuple(.6*a+.4*b for a,b in zip(g1,s0)),1,0,.4,2,bd=.2)
PW=EV.get('path',1.05); PG=mesh('grass',[(-60,-60,-.02),(60,-60,-.02),(60,60,-.02),(-60,60,-.02)],[(0,1,2,3)],grass); PT=mesh('path',[(-PW,-60,0),(PW,-60,0),(PW,60,0),(-PW,60,0)],[(0,1,2,3)],path); rnd=random.Random(3); TR=[]; Vb,Fb=ball(26,16,1); Vb=A3(Vb); LP=36.8
def tree(x,y,s,i):
    H=1.7*s; o=Tube('tr',8,trunk,10); o.set([(0,0,z) for z in np.linspace(-.05,H*1.2,8)],np.linspace(.13,.07,8)*s); os_=[o.o]
    for k in range(5 if WIN else 0): a=rnd.uniform(0,6.3); br=Tube('br',5,trunk,7); br.set([(math.cos(a)*q*.75*s,math.sin(a)*q*.75*s,H*(.80+.10*k)+q*.85*s) for q in np.linspace(0,1,5)],np.linspace(.05,.015,5)*s); os_.append(br.o)
    for k in range(4 if not WIN else 3):
        c=A3([rnd.uniform(-.55,.55),rnd.uniform(-.55,.55),rnd.uniform(-.1,.8)])*s+A3([0,0,H*1.25]); r=rnd.uniform(.62,.95)*s*(1 if not WIN else .42); n=A3([noise.noise(Vector((q*2.1+k+i).tolist())) for q in Vb])[:,None]; os_.append(mesh('lf',Vb*r*(1+n*.45)*(1 if not WIN else A3([1.25,1.25,.5]))+c+(A3([0,0,.35*s]) if WIN else 0),Fb,lv[(i+k)%3]))
    TR.append((os_,x,y))
for i in range(16): tree(rnd.choice((-1,1))*rnd.uniform(PW+1.25,PW+2.15) if i%2 else rnd.choice((-1,1))*rnd.uniform(PW+3.2,PW+7),-24+i*2.3,rnd.uniform(.85,1.45),i)
Vh,Fh=ball(40,20,1); [mesh('hl',A3(Vh)*A3([16,10,h])+A3([x,y,-.8]),Fh,hillm) for x,y,h in((-22,34,5.0),(8,42,6.5),(30,30,4.5),(-34,8,5),(36,-2,4.5),(20,-40,5),(-16,-42,6))]
sun=bpy.data.lights.new('sun','SUN'); sun.energy=se; sun.angle=.03; sun.color=scol; so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(90-sel),0,math.radians(EV.get('sunaz',saz)))
fl_=bpy.data.lights.new('fill','SUN'); fl_.energy=EV.get('fill',1.5 if SK=='sunset' else .45); fl_.angle=.5; fl_.color=(1,.86,.74) if SK=='sunset' else (1,.97,.92); fo=bpy.data.objects.new('fill',fl_); sc.collection.objects.link(fo); fo.rotation_euler=(math.radians(62),0,math.radians(-14))
try: fl_.use_shadow=False
except Exception as e_: print('no shadow switch',e_)
wn=w.node_tree; tc=wn.nodes.new('ShaderNodeTexCoord'); sx_=wn.nodes.new('ShaderNodeSeparateXYZ'); rp=wn.nodes.new('ShaderNodeValToRGB'); wn.links.new(tc.outputs['Generated'],sx_.inputs[0]); wn.links.new(sx_.outputs['Z'],rp.inputs['Fac']); wn.links.new(rp.outputs['Color'],BG.inputs['Color']); rp.color_ramp.elements[0].position=.0; rp.color_ramp.elements[0].color=(*s0,1); rp.color_ramp.elements[1].position=.42; rp.color_ramp.elements[1].color=(*s1,1); BG.inputs['Strength'].default_value=sst
FL=None
if SK in('winter','autumn','spring'):      # snowflakes, falling leaves, blossom
    NF=260 if WIN else 90; fm=mat('fl',(1,1,1) if WIN else ((.92,.40,.04) if SK=='autumn' else (1,.72,.82)),.7,0,emit=.25 if WIN else .05); fv,ff=(ball(6,5,.016) if WIN else ([(-.045,0,0),(0,-.028,.008),(.05,0,0),(0,.028,.008)],[(0,1,2,3)])); FL=Batch('fl',fv,ff,NF,fm); f0=A3([[rnd.uniform(-4,4),rnd.uniform(-7,7),rnd.uniform(0,4)] for _ in range(NF)]); fr_=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NF)])
DEC=None
if 'paint' in EV:      # words painted on the path, lying in front of the walker
    im=bpy.data.images.load(WDX+EV['paint'][0]); pw=EV['paint'][1]; ph_=pw*im.size[1]/im.size[0]; DY0=EV['paint'][2]; dm=mat('paint',(.95,.95,.92),.85,0,emit=.28,ec=(1,1,.96)); nt_=dm.node_tree; ti=nt_.nodes.new('ShaderNodeTexImage'); ti.image=im; nt_.links.new(ti.outputs['Alpha'],P(dm)['Alpha']); nt_.links.new(ti.outputs['Color'],P(dm)['Base Color']); DEC=mesh('dec',[(pw/2,ph_/2,0),(-pw/2,ph_/2,0),(-pw/2,-ph_/2,0),(pw/2,-ph_/2,0)],[(0,1,2,3)],dm,False); l_=DEC.data.uv_layers.new(name='uv'); l_.data.foreach_set('uv',np.float32([1,1,0,1,0,0,1,0] if EV['paint'][3]=='them' else [0,0,1,0,1,1,0,1]))
MP=[next(n for n in m.node_tree.nodes if n.type=='MAPPING') for m in(grass,path)]
def orb(az,r,z,tg,l=46): q=math.radians(az); return (A3([r*math.sin(q)+tg[0],-r*math.cos(q)+tg[1],z]),A3(tg,float),l)      # azimuth 0 = in front of them, 90 = their left side
def mx(p,q,k): return tuple(p[i]*(1-k)+q[i]*k for i in range(3))
CAMF=eval('lambda t,u:'+EV.get('cam','mx(orb(-64,3.15,1.02,(0,-.08,.90)),orb(-26,2.70,1.18,(0,-.10,.98)),sm(u))'))
def spd(t): return (sm(t,EV['go'],EV['go']+.55) if 'go' in EV else 1.)*(1.-sm(t,EV['stop'],EV['stop']+.7) if 'stop' in EV else 1.)
_tt=np.arange(0,T+1,1/48); _sp=np.array([spd(x) for x in _tt]); _cu=np.concatenate([[0],np.cumsum((_sp[1:]+_sp[:-1])/2)])/48; run_=lambda t:float(np.interp(t,_tt,_cu))
def pose(t):
    global B
    u=t/T; r={}; tw=run_(t); am=spd(t)
    for i,((p_,x,y,ph),S_) in enumerate(zip(PPL,SM)):
        B=p_.b; G=gait(tw,ph,am) if MODE=='walk' else stretch(t,ph); z,_=ground(p_,S_,G); G['_loc']=A3([x,y,-z+.022]); plant(p_,S_,G,tw/CY+ph) if EV.get('sole',0) and MODE=='walk' else 0; bl=max(0,1-abs(((t+.7+i*1.3)%3)-.1)/.09); f={EXP+'mouth-corner-puller':EV.get('smile',.45)}
        if 'awake' in EV: q=sm(t,EV['awake']-.2,EV['awake']+.5); bl=max(bl,(.62+.20*math.sin(t*1.7))*(1-q)); f[EXP+'mouth-corner-puller']=.55*q; f[EXP+'eyebrows-left-up']=.35*q; f[EXP+'eyebrows-right-up']=.35*q
        if 'talk' in EV and i in EV['talk']: f[EXP+'mouth-open']=max(0,.16+.22*math.sin(t*13+i)*math.sin(t*4.1+i*2))
        f[EXP+'eye-left-closure']=bl; f[EXP+'eye-right-closure']=bl; R,P_=p_.update(G,f); r[f'head{i}']=tuple(P_['head']+A3([0,-.02,.20])); r[f'chest{i}']=tuple(P_['spine01']+A3([0,-.12,0]))
        if EV.get('sole',0):      # the lowest point of the shoes touches the path exactly
            so=[o for o,q in p_.po if q['kind']=='shoes'][0]; c_=np.empty(len(so.data.vertices)*3,np.float32); so.data.vertices.foreach_get('co',c_); dz=-float(c_[2::3].min())+.001
            for o in p_.obs: o.location.z=dz
    for m in MP: m.inputs['Location'].default_value=(0,-v*tw,0)
    for os_,x,y in TR:
        yy=(y+v*tw+18)%LP-18
        for o in os_: o.location=(x,yy,0)
    if DEC is not None: DEC.location=(0,DY0+v*tw,.004)
    aim(*CAMF(t,u))
    if FL:      # petals and leaves that drift right in front of the camera would fill the picture, so they fade out there
        q=f0.copy(); q[:,2]=(f0[:,2]-t*(.75 if WIN else .55))%4; q[:,1]=(f0[:,1]+v*tw+7)%14-7; q[:,0]+=.18*np.sin(t*1.7+fr_[:,0]); d_=np.linalg.norm(q-np.array(co.location),axis=1); k_=np.clip((d_-1.3)/.5,1e-4,1); FL.set(A3([E(fr_[i,0]+t*2.2,fr_[i,1]+t*1.6,fr_[i,2])*k_[i] for i in range(len(q))]),q)
        if os.environ.get('NEARLOG'):
            for i in np.where(d_<1.8)[0]:
                a_=proj(q[i])
                if a_[2]>0 and -.08<a_[0]<1.08 and -.12<a_[1]<1.12: print('NEAR',round(t*24),i,round(float(d_[i]),2),[round(x,2) for x in a_])
    return r
def plant(p_,S_,G,ph):      # both soles meet the path: the body sinks toward the landing foot and the knees take up the rest
    b_=p_.b; x,y=G['_loc'][:2]; G['_loc']=A3([x,y,0.]); R,P_=b_.skel(G); X=b_.B[:13380]; H=[-float((((X[s]-b_.J[f'foot.{sd}'][0])@R[f'foot.{sd}'].T)[:,2]+P_[f'foot.{sd}'][2]).min()) for s,sd in zip(S_,'LR')]
    pp=(ph%1,(ph+.5)%1); a=0 if pp[0]<.5 else 1; loc=H[a]+(H[1-a]-H[a])*sm(pp[a],.34,.5); G['_loc']=A3([x,y,loc]); P0={sd:P_[f'foot.{sd}']+A3([0,0,loc]) for sd in 'LR'}
    for f,(sd,sg) in enumerate((('L',1),('R',-1))):
        dz=H[f]-loc; q=pp[f]; dz=dz if dz>0 else dz*sm(q,.36,.46)*(1-sm(q,.60,.74)); dz=max(dz,-.026)
        if abs(dz)>1e-4: b_.ik(G,f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',P0[sd]+A3([0,0,dz]),(sg*.04,-1,0))
def _hem(X,q,R,P_):      # trouser hems sit outside the shoes
    X=X.copy()
    for sd in 'LR':
        kn,an=P_[f'lowerleg01.{sd}'],P_[f'foot.{sd}']; d=an-kn; L=np.linalg.norm(d); d=d/L; r=X-kn; s=r@d; ax=kn+s[:,None]*d; rad=X-ax; dist=np.linalg.norm(rad,axis=1); w=np.clip((s/L-.52)/.18,0,1)*(dist<.13); X+=rad/np.maximum(dist,1e-4)[:,None]*(w*.017)[:,None]
    return X
for p_,*_ in PPL: p_.lap=_hem
HERE=HERE0; print('speed',round(v,2)); run(pose)
