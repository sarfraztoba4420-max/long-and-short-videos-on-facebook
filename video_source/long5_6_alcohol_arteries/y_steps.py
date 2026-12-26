# five steps, one for each decade, with a person of that age on each. metres. EV: on=[[t,step,'y|g|r|b']], dark=[[t,step]], cam, climb=time (the person from step 2 climbs to step 3), solo=1 only the climber is clear
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CAST=dict(')]); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); X_=(1,0,0); Y_=(0,1,0); Z_=(0,0,1)
_c=open('/tmp/claude-0/s/403302907423/scratchpad/lng/x_crowd.py').read()
exec(_c[_c.index('BK,BR,GY'):_c.index('SETS=dict(')]); _q=_c[_c.index('def posed('):_c.index('HI_=dict(')]; exec(_q); D_=1.42; Z0_,RZ=.74,.30; WX=.80; HIC=dict(y=(1,.62,.06),g=(.08,1,.45),r=(1,.06,.04),b=(.10,.62,1))
BLK=[]; topz=lambda k:Z0_+RZ*k; yk=lambda k:-D_*k
for k in range(5):
    m=mat('blk%d'%k,(.060,.095,.160),.28,.6,.05,20,bd=.004); ed=mat('edg%d'%k,(.10,.30,.60),.4,.3,emit=.4,ec=(.10,.45,1)); nm=mat('num%d'%k,(.80,.88,1),.35,.5,emit=.25,ec=(.7,.85,1)); h=topz(k)+.3; b=rbox((2*WX,D_-.02,h),m,.03,(0,yk(k),topz(k)-h/2)); e=[rbox((.022,D_-.06,.022),ed,.008,(-WX-.004,yk(k),topz(k)-.018)),rbox((2*WX-.04,.022,.022),ed,.008,(0,yk(k)+D_/2-.004,topz(k)-.018))]
    tx=text(str(20+10*k),.50,nm,(-WX-.012,yk(k),topz(k)-.34),(math.pi/2,0,-math.pi/2),.018); BLK.append((m,ed,nm))
WHO=['y4','y1','m3','m5','o3']; CL=EV.get('climb'); PPL=[]
for k,nm_ in enumerate(WHO): p_=who(*C[nm_][:7],dye=C[nm_][7],**C[nm_][8]); e=empty(p_.obs,(-.12,yk(k),topz(k))); e.rotation_euler=(0,0,math.radians(-90+(8,-6,5,-8,4)[k])); PPL.append((p_,e))
if CL is not None: [setattr(o,'hide_render',True) for o in PPL[3][0].obs]
def climb(t):      # local: starts at the middle of its step, walks to the edge, steps up, stands on the next one
    global B
    p_,e=PPL[2]; B=p_.b; e.rotation_euler=(0,0,0); G={}; X=(1,0,0); s0=t-CL; H=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; az_=B.J['foot.L'][0][2]-B.floor; f0=sm(s0,-.45,.0)
    st=[(0.,.50,'R',0.,-.40,0.,0.),(.42,1.05,'L',0.,-.98,0.,RZ),(.95,1.62,'R',-.40,-1.30,0.,RZ),(1.50,1.95,'L',-.98,-1.36,RZ,RZ)]; F=dict(L=[0.,0.,0.],R=[0.,0.,0.])
    for a,b_,sd,y0,y1,z0,z1 in st:
        if s0>=a: k=sm(s0,a,b_); q=min(1,max(0,(s0-a)/(b_-a))); F[sd]=[y0+(y1-y0)*sm(q,.12,1.),z0+(z1-z0)*sm(q,.0,.62)+(.13 if z1>z0 else .07)*math.sin(math.pi*q),18*math.sin(math.pi*min(1,q*1.1))]
    hy=float(np.interp(s0,[0,.45,1.05,1.62,1.95],[0,-.20,-.66,-1.18,-1.34])); hz=float(np.interp(s0,[0,.45,.80,1.45,1.95],[0,-.02,.0,RZ-.01,RZ])); mv=sm(s0,-.05,.2)*(1-sm(s0,1.7,2.1)); ln=9*mv; G['_loc']=A3([0,hy-H[1],H[2]-B.floor+hz-H[2]-.012*mv]); G['root']=axr(X,ln*.5)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr(X,ln*(.6+.1*i))
    G['neck01']=axr(X,ln*.4); G['head']=axr(X,-3*mv)
    for sd,sg in(('L',1),('R',-1)): y,z,pit=F[sd]; B.ik(G,f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',A3([sg*.085,y+.045,z+az_+.10*math.sin(math.radians(pit))]),(sg*.06,-1,.25)); G[f'foot.{sd}']=axr((0,0,1),sg*6)@axr(X,pit)
    up=sm(s0,1.75,2.25); sw=math.sin(2*math.pi*s0/1.1)*mv
    for sd,sg in(('L',1),('R',-1)):
        a=math.radians(sg*20*sw); u0=A3([sg*.16,-math.sin(a),-math.cos(a)]); l0=A3([0,-math.sin(a)-.35,-1.]); u1=A3([sg*(.62 if sg<0 else .30),-.35,.55 if sg<0 else -.9]); l1=A3([sg*.05,-.35,1.] if sg<0 else [sg*.1,-.8,-.4]); u_=u0*(1-up)+u1*up; l_=l0*(1-up)+l1*up; B.aim(G,f'upperarm01.{sd}',u_/np.linalg.norm(u_),0,f'lowerarm01.{sd}'); l_/=np.linalg.norm(l_); B.aim(G,f'lowerarm01.{sd}',l_,0,f'wrist.{sd}'); hand(G,sd,l_,A3([-sg,-.1,.1])); fingers(G,sd,[lerp(20,70,up)]*4)
    p_.update(G,{EXP+'mouth-corner-puller':.3+.6*up,EXP+'mouth-open':.18*up}); e.rotation_euler=(0,0,math.radians(-38*sm(s0,1.6,2.3)))
floor((.012,.028,.055),.26,z=0,fade=(8,19),c=(0,-2.8)); studio((.040,.110,.205),(.004,.012,.030),.52,(1.0,1.1)); light((-6,2.0,6.5),720,3,(1,.95,.88),(0,-2.8,1.4)); light((-5,-8.5,5),460,3,(.72,.86,1),(0,-2.8,1.4)); light((5,-3,6.5),900,4,(.42,.68,1),(0,-2.8,1.6)); light((-4.5,-3,.7),70,2.,(.85,.92,1),(0,-2.8,1.2)); SPOT=light((-2.4,-5.0,4.6),0,.8,(1,.80,.42),(-.1,yk(3),topz(3)+.9))
def pose(t):
    st=[None]*5; tm_=[0]*5
    for a,k,c in EV.get('on',[]):
        if t>=a: st[k]=c; tm_[k]=a
    for a,k in EV.get('dark',[]):
        if t>=a and a>=tm_[k]: st[k]='d'; tm_[k]=a
    for k,(m,ed,nm) in enumerate(BLK):
        if st[k] in HIC: q=sm(t,tm_[k],tm_[k]+.22); fl=1+1.6*max(0,1-abs(t-tm_[k]-.12)/.22); c=HIC[st[k]]; emi(nm,c,(.25+1.5*q)*fl); base(nm,mixc((.8,.88,1),c,q)); emi(ed,mixc((.1,.45,1),c,q),(.4+2.6*q)*fl); base(m,mixc((.060,.095,.160),tuple(.10*x+.05 for x in c),q))
        elif st[k]=='d': q=sm(t,tm_[k],tm_[k]+.35); emi(nm,(.7,.85,1),.25*(1-q)+.02); emi(ed,(.1,.45,1),.4*(1-q)+.03); base(m,mixc((.060,.095,.160),(.020,.030,.050),q)); base(nm,mixc((.8,.88,1),(.16,.20,.28),q))
    for k,(p_,e) in enumerate(PPL):
        if CL is not None and k==2 and t>CL-.05: climb(t)
        else: posed(p_,t,k*3+1)
    if CL is not None: SPOT.data.energy=260*sm(t,CL+1.4,CL+1.9)
    keys([(a,b_,c_,d,tuple(g_),h_) for a,b_,c_,d,g_,h_ in EV['cam']],t); r={f'h{k}':(-.12,yk(k),topz(k)+1.92) for k in range(5)}; r.update({f'n{k}':(-WX-.02,yk(k),topz(k)-.34) for k in range(5)}); r.update({f'b{k}':(-WX-.02,yk(k),topz(k)-.70) for k in range(5)})
    if CL is not None and t>CL: hy=float(np.interp(t-CL,[0,.45,1.05,1.62,1.95],[0,-.20,-.66,-1.18,-1.34])); hz=float(np.interp(t-CL,[0,.45,.80,1.45,1.95],[0,-.02,.0,RZ-.01,RZ])); r['h2']=(-.12,yk(2)+hy,topz(2)+hz+1.92)
    return r
run(pose)
