# the driver is a brain: a car seat, two legs, a brake pedal (alcohol) and a gas pedal (the brain's own push). EV: brake=[[t,0..1],...], gas=[[t,0..1],...], heat=[[t,0..1],...], cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CAST=dict(')]); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); from bpgeo import part as _p1; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp3d'); import want as WT
N2='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz2/'
def prt(i):
    if os.path.exists(N2+i+'.npz'): d=np.load(N2+i+'.npz'); return d['V'].astype(float)*100,d['F']
    return _p1(i)
X_=A3([1,0,0]); p=who('male','caucasian','middleage',.40,'male_casualsuit06','short02','shoes04',dye=(.17,.10,.06),mu=.1,we=.1,tex='m_navy.png'); B=p.b; SEAT=.40
# keep only the legs: everything above the waist is masked away
p.update({})
for o in p.obs:
    q=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',q); z=q.reshape(-1,3)[:,2]; n=o.name.split('.')[0].lower(); WZ=float((B.J['upperleg01.L'][0][2]))+.045; ok=np.where(z<WZ)[0] if not n.startswith(('hair','eye','teeth','brow','lash')) else []
    # hands hang low too: drop everything far out to the side
    ok=[int(i) for i in ok if abs(q[3*i])<.235]; g=o.vertex_groups.new(name='keep'); len(ok) and g.add(ok,1,'REPLACE'); md=o.modifiers.new('m','MASK'); md.vertex_group='keep'
lea=mat('lea',(.045,.050,.065),.42,.5,.25,60,bd=.004); lea2=mat('lea2',(.42,.05,.04),.45,.5,.25,60,bd=.004); met=metal(mat('met',(.50,.54,.60),.26,.4)); rubr=mat('rubr',(.030,.032,.038),.6,.2); dk=mat('dk',(.030,.040,.060),.45,.3)
rbox((.52,.50,.17),lea,.07,(0,.36,SEAT-.115),(-.10,0,0)); [rbox((.10,.50,.15),lea2,.05,(sg*.235,.35,SEAT-.05),(-.10,0,0)) for sg in(-1,1)]; rbox((.46,.14,.66),lea,.065,(0,.66,SEAT+.33),(-.22,0,0)); [rbox((.09,.15,.62),lea2,.045,(sg*.215,.63,SEAT+.32),(-.22,0,0)) for sg in(-1,1)]; rbox((.26,.10,.17),lea,.05,(0,.79,SEAT+.77),(-.22,0,0)); rbox((.44,.46,.16),dk,.03,(0,.36,.10))
# pedals: brake wide and low, gas tall; each hangs on an arm that swings from above
def pedal(x,w,h,col): 
    e=empty((),(x,-.745,.52)); a=rbox((.028,.028,.36),met,.01,(0,.030,-.17),(.10,0,0)); pl=rbox((w,.030,h),mat('pd',col,.45,.4,emit=.10,ec=col),.012,(0,.055,-.37),(.42,0,0)); rb=[rbox((w*.86,.012,.012),rubr,.004,(0,.073+.0,-.37+z),(.42,0,0)) for z in np.linspace(-h*.36,h*.36,5 if h<.12 else 7)]
    for z,q in zip(np.linspace(-h*.36,h*.36,len(rb)),rb): q.location=(0,.055+.018*math.cos(.42)-z*math.sin(.42),-.37+z*math.cos(.42)+.018*math.sin(.42)*0)
    [setattr(o,'parent',e) for o in [a,pl]+rb]; return e,pl.data.materials[0]
PB,mB=pedal(-.115,.155,.105,(.05,.42,1)); PG,mG=pedal(.125,.075,.185,(1,.16,.03)); [rbox((.05,.05,.56),dk,.012,(sg*.34,-.745,.28)) for sg in(-1,1)]; rbox((.73,.05,.05),dk,.012,(0,-.745,.54)); floor((.018,.030,.052),.35,fade=(2.6,6)); cp=mat('cp',(.028,.036,.052),.95,0,.8,220,bd=.002); mesh('cp',[(-.62,-.86,.004),(.62,-.86,.004),(.62,.62,.004),(-.62,.62,.004)],[(0,1,2,3)],cp,False)
# the driver
VV=[];FF=[];k=0
for i in WT.brain: V,F=prt(i); VV.append(V); FF.append(np.asarray(F)+k); k+=len(V)
V=np.concatenate(VV); V=V-(V.max(0)+V.min(0))/2; S_=.56/(V[:,1].max()-V[:,1].min()); brm=mat('brain',(.86,.48,.44),.32,.7,emit=.06,ec=(1,.35,.25)); BRN=mesh('brain',V*S_,np.concatenate(FF).tolist(),brm); print('brain',(V*S_).min(0).round(2),(V*S_).max(0).round(2)); BC_=A3([0,.36,SEAT+.34]); R_=.30
ey=mat('ey',(.95,.96,.98),.12,.9); pu=mat('pu',(.01,.012,.02),.15,.9); br_=mat('brw',(.22,.05,.05),.6,.1)
EYE=[]
for sg in(-1,1): v,f=ball(26,18,1); e=empty([mesh('e',A3(v)*.060,f,ey),lk(mesh('p',A3(v)*A3([.028,.011,.030]),f,pu),location=(0,-.056,0))]); EYE.append(e); e.parent=BRN; e.location=(sg*.075,-.250,.045)
LID=[rbox((.105,.022,.024),br_,.010,(sg*.078,-.300,.128),(0,sg*.25,0)) for sg in(-1,1)]; [setattr(o,'parent',BRN) for o in LID]
# electrical sparks around the brain
NS=26; spk=mat('spk',(1,.85,.45),.4,0,emit=7,ec=(1,.55,.12)); SK=[Tube('sk',12,spk,5) for _ in range(NS)]; sd=[rnd.random() for _ in range(NS)]
studio((.060,.080,.130),(.006,.012,.026),.58,(.9,1.0)); light((-2.0,-2.4,2.3),70,1.1,(1,.95,.88),(0,0,.5)); light((2.2,-1.3,1.5),30,1.2,(.60,.78,1),(0,0,.5)); light((.6,2.4,2.0),70,1.0,(.45,.66,1),(0,.3,.8)); light((0,-1.5,.95),7,.4,(1,.9,.8),(0,-.7,.2)); HL=light((0,-.35,1.15),0,.35,(1,.14,.05),(0,.4,.8)); sc.cycles.max_bounces=3
def kf(L,t): return float(np.interp(t,[a for a,_ in L],[b for _,b in L]))
def legs(b,g,t):
    G={}; ln=-8; H=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; G['_loc']=A3([0,.42-H[1],SEAT+.085-H[2]]); G['root']=axr(X_,ln)
    for i,q in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[q]=axr(X_,ln)
    for sd,sg,k,x in(('R',-1,b,-.115),('L',1,g,.125)):
        ank_=A3([x,-.575-.060*k,.150-.018*k]); B.ik(G,f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',ank_,(sg*.12,-.35,1.)); G[f'foot.{sd}']=axr((0,0,1),sg*3)@axr(X_,-36+20*k+1.2*math.sin(t*11)*k*(sd=='L')); G[f'toe1-1.{sd}']=G[f'foot.{sd}']
    return G
def pose(t):
    b,g,h=kf(EV['brake'],t),kf(EV['gas'],t),kf(EV['heat'],t); lift=kf(EV.get('lift',[[0,0]]),t); G=legs(b,g,t); p.update(G); PB.rotation_euler=(-.16*b+.30*lift,0,0); PG.rotation_euler=(-.20*g,0,0); PB.location=(-.115,-.745,.52+.9*lift**2)
    sh=h*.010; BRN.location=tuple(BC_+A3([sh*math.sin(t*47),sh*math.sin(t*39+1),.012*math.sin(t*2.2)+sh*math.sin(t*53)])); BRN.rotation_euler=(.06+.05*math.sin(t*1.1),0,.05*math.sin(t*.9)+sh*2*math.sin(t*41)); BRN.scale=(1+.03*h*math.sin(t*22),)*3
    base(brm,mixc(mixc((.86,.48,.44),(.46,.52,.80),max(0,-h)),(.92,.13,.06),max(0,h))); emi(brm,mixc(mixc((1,.35,.25),(.15,.45,1),max(0,-h)),(1,.10,.02),max(0,h)),.06+.16*max(0,-h)+(.42+.16*math.sin(t*17))*max(0,h)); HL.data.energy=26*max(0,h)*(.8+.2*math.sin(t*19)); emi(mB,None,.10+1.1*b); emi(mG,None,.10+1.5*g*(.85+.15*math.sin(t*13)))
    for e in EYE: e.rotation_euler=(-.35*max(0,-h)+.05*math.sin(t*2),0,.25*math.sin(t*1.3)*(1-abs(h))+.10*h*math.sin(t*31)); e.scale=(1,1,1-.42*max(0,-h)+.18*max(0,h))
    for o,sg in zip(LID,(-1,1)): o.rotation_euler=(0,sg*(-.10*max(0,-h)+.52*max(0,h)),0); o.location=(sg*.078,-.300,.128-.022*max(0,-h)+.012*max(0,h))
    for i,(s,q) in enumerate(zip(SK,sd)):
        f=t*5.5+q*9; j=int(f); f-=j; rr=random.Random(j*77+i); on=max(0,h)>rr.random()*1.05; s.o.hide_render=not on
        if on: a=rr.uniform(0,6.283); e=rr.uniform(-.25,1.25); d=A3([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)]); c=BC_+d*A3([.24,.30,.23]); u=np.cross(d,(0,0,1.)); u/=np.linalg.norm(u)+1e-9; w_=np.cross(d,u); q_=np.linspace(0,1,12); J=A3([[rr.uniform(-.018,.018) for _ in range(3)] for _ in range(12)]); L_=rr.uniform(.10,.20); s.set(c+d*(.02+L_*q_[:,None])+u*(L_*.5*(q_[:,None]-.3)*rr.choice([-1,1]))+J*q_[:,None],np.linspace(.0045,.0012,12)*(1-f*.6))
    keys([(a,b_,c_,d,tuple(g_),h_) for a,b_,c_,d,g_,h_ in EV['cam']],t); return dict(brake=(-.115,-.70,.23+.9*lift**2),gas=(.125,-.70,.27),brain=(0,.35,SEAT+.62),seat=(0,.3,.4))
run(pose)
