# poses for the stroke Short, inside a brain artery (2.7 mm). shots b2 b5 b6 b7. blood runs from top to bottom; the clot blocks it
hide(BA,SH,MK,WI,WT_,RINGS,LINKS); wall(); ZC=2.75; nk=64; zc=np.linspace(-ZC,ZC,nk); nt=33; tc=np.linspace(0,np.pi,nt); TC,ZQ=np.meshgrid(tc,zc); C1=np.array([[noise.noise(Vector((math.cos(a)*1.8,math.sin(a)*1.8,b*1.1+9))) for a in tc] for b in zc]); C2=np.array([[noise.noise(Vector((math.cos(a)*4,math.sin(a)*4,b*2.6))) for a in tc] for b in zc]); CO_,CI_=Sheet('clo',nk,nt,clotm),Sheet('cli',nk,nt,clotm,True); CF=[Sheet('clf',nk,7,clotm) for _ in(0,1)]; stm=mat('strand',(.72,.42,.30),.5,.3); NS_=60; STR=Wires(NS_,6,stm,5); g_=np.random.default_rng(3); sa_=g_.uniform(.05,np.pi-.05,NS_); sz_=g_.uniform(-2.2,2.0,NS_); sl_=g_.uniform(.3,.9,NS_); sr_=g_.uniform(.35,.97,NS_); ss_=g_.uniform(-.5,.5,NS_)
MOUTH=[60.]; RQ=1.97
def squeeze(z):      # inside the suction tube everything is pressed to its inner width
    x=np.clip((z-MOUTH[0]+1.5)/1.7,0,1); return 1-(1-1.20/RQ)*x*x*(3-2*x)
def clot(dz,rin,tail=0.):      # rin(theta,z') = radius of the channel the mesh has opened
    tz=1-np.abs(ZQ/ZC)**8; Rc=RQ*np.maximum(.02,tz)**.42*(1-.10*np.clip(-ZQ/ZC,0,1)*tail)+.10*C1*tz; ri=np.minimum(rin(TC,ZQ)*np.where(tz>.0,1,1),Rc-.02); z=ZQ+dz+.16*C2-tail*.7*np.clip(-ZQ/ZC,0,1)**2; k=squeeze(z); f=lambda R:np.stack([k*R*np.cos(TC),k*R*np.sin(TC),z],-1); CO_.set(f(Rc-.02)); CI_.set(f(ri)); w=np.arange(7)/6
    for s,j,sg in zip(CF,(0,-1),(1,-1)): r=ri[:,j,None]+(Rc[:,j,None]-ri[:,j,None])*w; bul=.16*np.sin(np.pi*w)*np.minimum(1,(Rc-ri)[:,j,None]*2)*(1+.9*C2[:,[3,9,14,20,25,29,31]]); s.set(np.stack([sg*r*k[:,j,None],-bul,np.repeat(z[:,j,None],7,1)],-1))
    u=np.linspace(-.5,.5,6)[None]; Z=sz_[:,None]+u*sl_[:,None]*1.6; A=sa_[:,None]+u*ss_[:,None]*1.8; i=np.clip((Z+ZC)/(2*ZC)*(nk-1),0,nk-1).astype(int); j=np.clip(A/np.pi*(nt-1),0,nt-1).astype(int); R=ri[i,j]-.035; Zz=Z+dz; q=squeeze(Zz); STR.set(np.stack([q*R*np.cos(A),q*R*np.sin(A),Zz],-1),.030)
# the mesh: closed diamond cells, open at the bottom, gathered to a push wire at the top
MR,MC=11,5; MK_=MC*8+1; ma=2*np.pi*np.arange(MK_)/(MK_-1); MT=np.repeat(ma[None],MR,0); mz=(np.arange(MR)-3.9)*.98-1.2; MZ=mz[:,None]+.49*np.where(np.arange(MR)%2,-1,1)[:,None]*(2*np.arcsin(np.cos(MC*ma)*.985)/np.pi)[None]; RET=Wires(MR,MK_,metal); TOP=mz[-1]+.49; GT=Wires(MC,14,metal); PW=Tube('pw',40,wirem,10); MCAT=Tube('mc',60,shaft,14); mrk=[Tube('mk',4,gold,14) for _ in(0,1)]; metal.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.22
def rmax(z): x=np.clip((np.abs(z)-1.9)/1.9,0,1); return 1.42+.38*x*x*(3-2*x)
def mesh_(open_z,dz,full=1.):      # everything below open_z (relative to the clot) has sprung open
    def R(z): e=np.clip((open_z-z)/1.6,0,1); e=e*e*(3-2*e)*full; tp=np.clip((TOP+2.6-z)/2.8,0,1); return (.20+(rmax(z)-.20)*e)*np.maximum(.06,tp**.8)
    f=lambda T_,Z:(lambda k:np.stack([k*R(Z)*np.cos(T_),k*R(Z)*np.sin(T_),Z+dz],-1))(squeeze(Z+dz)); RET.set(f(MT,MZ),.047); zz=np.linspace(TOP-.02,TOP+2.6,14); pk=(np.arange(MC)+(0 if (MR-1)%2==0 else .5))*2*np.pi/MC; GT.set(np.stack([f(np.full(14,a),zz) for a in pk]),.040); PW.set(np.stack([np.zeros(40),np.zeros(40),np.linspace(TOP+2.5+dz,TOP+22+dz,40)],1),.075); return R
def mcath(tip): MCAT.set(np.stack([np.zeros(60),np.zeros(60),np.linspace(tip,tip+24,60)],1),np.r_[.27,.30,np.full(58,.30)]); mrk[0].set([(0,0,tip+q) for q in(.10,.22,.36,.48)],.325); mrk[1].set([(0,0,tip+3+q) for q in(0,.12,.24,.36)],.325)
# the wide suction tube
sucm=mat('suc',(.72,.86,1),.10,1,emit=.05,ec=(.5,.8,1),alpha=.30); sucr=mat('sucr',(.20,.45,.95),.2,.8,emit=.15,ec=(.2,.5,1)); a_=np.linspace(0,2*np.pi,49); SU=[Sheet('su',40,49,sucm),Sheet('su',40,49,sucm,True)]; RG=[Tube('rg',49,sucr,10),Tube('rg',49,gold,10),Tube('rg',49,sucr,8)]
def suction(m):
    MOUTH[0]=m; z=np.linspace(m,m+22,40)
    for s,R in zip(SU,(1.56,1.36)): s.set(np.stack([R*np.cos(a_)[None].repeat(40,0),R*np.sin(a_)[None].repeat(40,0),z[:,None].repeat(49,1)],-1))
    for g,(o,r,w_) in zip(RG,((0,1.46,.11),(.62,1.52,.09),(5.2,1.52,.05))): g.set(np.stack([r*np.cos(a_),r*np.sin(a_),np.full(49,m+o)],1),w_)
bump=lambda R:(lambda a,z:R(z)+.05-.36*np.abs(np.cos(MC*a/1.0)*np.cos(np.pi*(z+1.2+3.9*.98)/.98/1.0))**1.5*np.clip((R(z)-.35)/1.0,0,1))
Z0=rg.uniform(0,1,NC)
def cells(t,lo,hi,speed=0.,inside=None,gate=1.,jig=.05):      # cells between lo and hi; speed>0 = upwards
    H=hi-lo; z=lo+((Z0*H+speed)%H); r=cq*(1.70 if inside is None else inside); x,y=r*np.cos(ct),r*np.sin(ct)*np.where(np.sin(ct)<0,.7,1); X=np.stack([x+jig*np.sin(t*3+cr*30),y,z+jig*np.sin(t*2.3+cq*40)],1); fd=np.clip(np.minimum(z-lo,hi-z)/.8,0,1); CELL.set(rot(ce+cw*t*(.35 if speed==0 else 1.4))*np.maximum(1e-4,csz*fd*gate)[:,None,None],X)
def pose(t):
    u=t/T
    if SHOT=='b2':
        p=EV['pull']; suction(6.6); dz=.55*sm(t,p-.45,p)+3.0*sm(t,p-.1,T+.5)+.05*math.sin(t*20)*sm(t,p-.5,p); R=mesh_(99,dz); clot(dz,bump(R),sm(t,p-.4,T)); cells(t,3.0+dz,14,3.2*t); mcath(20); shot(18,2,.6,2.6,17.4,15.6,sm(u)); return dict(clot=(0,-1.2,dz),mouth=(0,-1.5,6.6))
    if SHOT=='b5':
        a,b,c=EV['mesh'],EV['opens'],EV['grabs']; hide(SU,RG); tip=float(np.interp(t,[0,.12,a+.1,b-.05,c-.15,T],[9,7.5,-5.6,-5.6,8.6,12])); z=float(np.interp(t,[b-.05,c-.15],[-5.7,9.5])); mcath(tip); tug=.38*sm(t,c,c+.25)*(1-.4*sm(t,c+.3,c+.6)); mz_=lambda q:q
        if t>a+.05: R=mesh_(z,tug)
        else: R=mesh_(-99,60)
        ch=sm(t,.25,a); clot(tug,(lambda q,zq:np.maximum(.34*np.where(zq>tip-.4,1,.05),bump(R)(q,zq))) if t>a+.05 else (lambda q,zq:.34*np.where(zq>tip-.4,1,.05)+0*q)); cells(t,3.0,13); shot(-16,12,1.6,.2,17.0,14.4,sm(u)); return dict(clot=(0,-1.2,0),mesh=(1.6,-.8,-3.2),tip=(0,0,tip),top=(0,0,5))
    if SHOT in('b6','b7'):
        if SHOT=='b6': s,p=EV['suc'],EV['pull']; m=float(np.interp(t,[0,s+.15],[9.5,4.3])); dz=.38+.25*sm(t,s+.2,s+.5)+2.4*sm(t,p-.35,T+.5)+.03*math.sin(t*26)*sm(t,s,s+.3); on=sm(t,s,s+.25); sp=6.5*max(0,t-s)
        else: m=4.3+8*sm(t,.55,T+.2); dz=2.2+11.5*(max(0,t)/.95)**1.35; on=1; sp=6.5*(t+1.5)
        suction(m); R=mesh_(99,dz); clot(dz,bump(R),.6*on); mcath(max(m+7,dz+TOP+3))
        if SHOT=='b6': cells(t,3.0+dz,14,sp,1.10 if m<6 else None); shot(14,-10,2.2,2.9,17.2,16.0,sm(u))
        else:
            g=sm(t,.42,.75); H=26.; z=13-((Z0*H+9.0*max(0,t-.35)*1.6)%H); lead=13-34*max(0,t-.38); X=np.stack([cq*1.70*np.cos(ct),cq*1.70*np.sin(ct),z],1); CELL.set(rot(ce+cw*t*2)*np.maximum(1e-4,csz*np.where(z>lead,1,0)*np.clip((13-np.abs(z))/1.2,0,1))[:,None,None],X); shot(-10,6,2.9,.6,16.0,17.0,sm(u))
        return dict(clot=(0,-1.2,dz),mouth=(1.5,-.4,m),mid=(0,0,0))
