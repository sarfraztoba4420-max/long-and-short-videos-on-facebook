# the outflow valve of the heart, seen from the main artery and from the side. shots d1 d1b d2 d5 d7 d7b d8 d12. radius of the ring = 1 (about 12 mm)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/dev.py').read())
SIDE=SHOT in('d5','d7'); SICK=SHOT in('d1b','d2','d5','d7','d7b','d12'); NEW=SHOT in('d5','d7','d7b','d8','d12'); ALONE=SHOT=='d8'; rng=np.random.default_rng(5); PH=[math.pi/2+.28+i*2*math.pi/3 for i in range(3)]
BG.inputs['Color'].default_value=(.008,.022,.046,1); sc.cycles.max_bounces=3
if ALONE: studio()
if not SIDE and not ALONE: BG.inputs['Color'].default_value=(.075,.004,.004,1); sc.view_settings.exposure=-.80; sc.view_settings.look='AgX - High Contrast'
walli=mat('walli',(.66,.13,.08),.30,.75,.22,5,bd=.05,col2=(.80,.25,.16),cs=3); wallo=mat('wallo',(.62,.12,.09),.4,.4,.3,6,bd=.06,col2=(.74,.24,.17)); cutw=mat('cutw',(.80,.34,.26),.4,.55,.4,9,bd=.03,col2=(.88,.50,.38),cs=6,stretch=(1,1,.4)); musc=mat('musc',(.42,.045,.035),.30,.75,.5,4,bd=.10,col2=(.55,.09,.06),cs=4,stretch=(1.6,1.6,.5)); okl=mat('okl',(.90,.66,.54),.28,.85,.16,10,bd=.02,col2=(.95,.80,.69),cs=4); badl=mat('badl',(.80,.60,.42),.5,.45,.55,9,bd=.05,col2=(.90,.80,.60),cs=6); cal=mat('cal',(.90,.82,.62),.72,.15,.9,16,bd=.05,col2=(.97,.93,.82),cs=9)
P(okl)['Subsurface Weight'].default_value=.0
# ---- the wall: three pockets behind the three flaps, then the main artery
SC=1.22      # height of the top of the pockets
def rw(th,z): pk=sum(np.clip(np.cos((((th-p+np.pi)%(2*np.pi))-np.pi)*1.5),0,1)**.8*(np.abs(((th-p+np.pi)%(2*np.pi))-np.pi)<np.pi/3) for p in PH); b=np.clip((z-.02)/(SC+.12-.02),0,1); return 1.02+.30*pk*np.sin(np.pi*b**.85)**1.1+(.07 if SIDE else .20)*sm_(z,1.2,2.8)+.16*sm_(-z,.2,1.6)
sm_=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
Z0,Z1=(-2.1,3.6) if SIDE else (-1.5,7.5); nz=70 if SIDE else 130; HALF=SIDE; na=97; zz=np.linspace(Z0,Z1,nz)[:,None]; tt=(np.linspace(0,np.pi,na) if HALF else np.linspace(0,2*np.pi,na))[None]      # the side view keeps only the back half (y > 0)
def wallset(push=None):
    r=rw(tt,zz)+.012*np.sin(tt*9+zz*7)
    if push is not None: r=np.maximum(r,push(zz)+.0*tt)
    ro=r+.17+.05*sm_(-zz,.0,.6); c,s_=np.cos(tt),np.sin(tt); return np.stack([r*c,r*s_,zz+0*tt],-1),np.stack([ro*c,ro*s_,zz+0*tt],-1)
if not ALONE:
    WI,WO=Grid('wi',nz,na,walli),Grid('wo',nz,na,wallo); I0,O0=wallset(); WI.set(I0); WO.set(O0); mu=(zz[:-1,0]<-.12); me=WI.o.data; me.materials.append(musc); me.polygons.foreach_set('material_index',np.repeat(mu.astype(np.int32),na-1))
    if HALF: CE=[Grid('ce',nz,5,cutw) for _ in(0,1)]; [g.set(np.stack([I0[:,j]*(1-f)+O0[:,j]*f-A3([0,.02*math.sin(math.pi*f),0]) for f in np.linspace(0,1,5)],1)) for g,j in zip(CE,(0,-1))]
    else: TOP=Grid('top',na,5,cutw); TOP.set(np.stack([I0[-1]*(1-f)+O0[-1]*f+A3([0,0,.05*math.sin(math.pi*f)]) for f in np.linspace(0,1,5)],1))
    ost=mat('ost',(.16,.01,.01),.5,.3); ostr=mat('ostr',(.78,.30,.21),.3,.7)
    for p in PH[:2] if not HALF else [q for q in PH if math.sin(q)>.1][:2]: r_=float(rw(A3(p),A3(.95)))-.015; q=frm((-math.cos(p),-math.sin(p),0),(0,0,1)); o1=Lathe('os',4,ost,28); o1.set([(.0001,.03),(.11,.03),(.13,.018),(.14,0)],q,(r_*math.cos(p),r_*math.sin(p),.98)); o2=Lathe('or',5,ostr,28); o2.set([(.125,0),(.135,.035),(.155,.045),(.18,.03),(.20,-.02)],q,(r_*math.cos(p),r_*math.sin(p),.98))
# ---- the three natural flaps, with lumps of calcium when they are sick
NL=[Grid('fl',31,15,badl if SICK else okl,.05 if SICK else .022) for _ in PH] if not ALONE else []
if SICK:
    bv,bf=ball(12,9,1); bv=A3(bv); n1=A3([noise.noise(Vector(v)*1.6+Vector((3,1,7))) for v in bv]); n2=A3([noise.noise(Vector(v)*3.7) for v in bv]); bv=bv*(1+.34*n1+.16*n2)[:,None]; NC_=54; CB=[Batch('cal',bv,bf,NC_,cal) for _ in PH]; ci=[(rng.normal(15,6.0,NC_).clip(2,28).astype(int),(1+12*rng.random(NC_)**.9).astype(int)) for _ in PH]; cs=[(.035+.085*rng.random(NC_)**1.6)[:,None,None]*np.stack([np.linalg.qr(rng.normal(size=(3,3)))[0]*A3([1,1.15,.72]) for _ in range(NC_)]) for _ in PH]
OPF=(1.0,.45,.8)      # the sick flaps do not move equally
def flaps(o,push=None,tw=0.):      # push(z): radius the balloon needs
    for i,(g,ph) in enumerate(zip(NL,PH)):
        X=leaf(o*(OPF[i] if SICK else 1),ph,1.0,.02,1.16,.80,bel=.24,back=.010 if SICK else -.006)
        if push is not None: rr=np.linalg.norm(X[...,:2],axis=2); need=push(X[...,2])+.045; k=np.where(rr<need,need/np.maximum(rr,.05),1); q=(X[...,:2]*k[...,None]); a=np.arctan2(q[...,1],q[...,0]); d=((a-ph+np.pi)%(2*np.pi))-np.pi; lim=np.pi/3*.97; a=ph+np.clip(d,-lim,lim); R_=np.maximum(rr,need); X=np.stack([R_*np.cos(a),R_*np.sin(a),X[...,2]],-1)
        g.set(X)
        if SICK: u,v=ci[i]; P_=X[u,v]+g.N[u,v]*(.035 if push is None else .02)*np.sign((g.N[u,v]*A3([0,0,1])).sum(1)+1e-6)[:,None]; CB[i].set(cs[i]*(1 if push is None else 1),P_)
# ---- blood
redc=mat('redc',(.62,.006,.008),.20,.75,emit=.10,ec=(1,.04,.02)); NBL=0 if ALONE else (260 if SIDE else 210); dv,df=disc(16,8,.085)
if NBL: BL=Batch('bl',dv,df,NBL,redc); b0=rng.random(NBL); br=np.sqrt(rng.random(NBL)); ba=rng.random(NBL)*2*np.pi; be=rng.random((NBL,3))*6.28; bw=(rng.random((NBL,3))-.5)*4; bs=.75+.5*rng.random(NBL)
def rot3(e): ca,sa,cb,sb=np.cos(e[:,0]),np.sin(e[:,0]),np.cos(e[:,1]),np.sin(e[:,1]); R=np.zeros((len(e),3,3)); R[:,0,0]=cb; R[:,0,2]=sb; R[:,1,0]=sa*sb; R[:,1,1]=ca; R[:,1,2]=-sa*cb; R[:,2,0]=-ca*sb; R[:,2,1]=sa; R[:,2,2]=ca*cb; return R
def blood(dist,t,rad,z0,z1,keep=None):      # rad(z) = how wide the stream is at height z
    z=z0+((b0+dist*(.8+.4*bs-.4))%1)*(z1-z0); r=rad(z)*br*.93; X=np.stack([r*np.cos(ba+.25*z),r*np.sin(ba+.25*z),z],1); f=np.clip(np.minimum(z-z0,z1-z)/.35,0,1)*bs; 
    if keep is not None: f=f*keep(z)
    BL.set(rot3(be+bw*t)*np.maximum(f,1e-4)[:,None,None],X)
CY=.80      # one beat
def op(t,t0): p=((t-t0)/CY)%1; return sm(p,0,.13)*(1-sm(p,.42,.56)),p      # opens in 0.1 s, open for a third of the beat
def vol(t,t0,lo=.06,hi=.62): k=math.floor((t-t0)/CY); p=((t-t0)/CY)-k; return (k+sm(p,.02,.52))*hi+lo*t
def orb(az,el,d,tg,l=50): a,e=math.radians(az),math.radians(el); aim((tg[0]+d*math.sin(a)*math.cos(e),tg[1]-d*math.cos(a)*math.cos(e),tg[2]+d*math.sin(e)),tg,l)
if SIDE: [light((-4,-7,4.5),620,3,(1,.94,.88)),light((5.5,-6,-1),260,3.5,(.74,.85,1)),light((2,5,5),520,3,(.45,.65,1)),light((0,-3.5,.8),40,1.0,(1,.88,.78)),light((0,-1.0,3.4),50,.8,(1,.9,.85))]
elif not ALONE: [light((-.55,-.45,4.9),46,.45,(1,.95,.90),(0,0,.6)),light((.62,.30,3.3),17,.35,(.72,.84,1),(-.2,0,.6)),light((-.2,.75,2.5),7,.3,(1,.86,.76),(.1,-.2,.7)),light((0,0,-3.0),120,1.5,(1,.35,.25))]
if ALONE: [light((-5,-5,4),330,3,(1,.95,.90)),light((5,-4,1),170,3,(.72,.84,1)),light((1,5,3),420,2.5,(.45,.68,1))]
V=TV() if NEW else None
if SIDE:
    balm=mat('balm',(.62,.78,.92),.10,.95,alpha=.42); BAL=Lathe('bal',61,balm,48); cath=Lathe('cath',8,mat('cathm',(.10,.22,.42),.28,.7),28); mk=[Lathe('mk',4,gold_,28) for _ in(0,1)]; WR=Tube('wr',60,steel,8); INN_=Tube('inn',20,mat('innm',(.30,.34,.42),.3,.6),12)
    def balloon(z0,e,rin=None):      # z0 = height of the valve's lower end; e = how full
        z=np.linspace(-.62,2.06,61); w=np.clip(np.minimum(z+.62,2.06-z)/.34,0,1)**.55; r=(.14+(.985-.14)*e)*w; r=np.maximum(r,.075); BAL.set(np.stack([r,z+z0],1)); return lambda q:np.interp(q-z0,z,r)
    def rail(z0,on=1.): top=z0+2.06; cath.set([(.10,top-.02),(.155,top+.05),(.175,top+.14),(.175,top+1),(.175,top+2.5),(.175,top+4),(.175,top+6),(.175,top+9)]); [m.set([(.10,z0+q-.02),(.112,z0+q-.02),(.112,z0+q+.05),(.10,z0+q+.05)]) for m,q in zip(mk,(-.02,1.44))]; INN_.set(np.stack([np.zeros(20),np.zeros(20),np.linspace(z0-.95,top+.1,20)],1),np.where(np.linspace(0,1,20)<.12,.05+.35*np.linspace(0,1,20),.088)); q=np.linspace(0,1,60); WR.set(np.stack([.0*q+.55*np.clip(q-.75,0,1)*2*np.sin(q*9),0*q,8-12*q],1),.026)
def pose(t):
    u=t/T; LB={}
    if SHOT=='d1': o,p=op(t,EV['open']-CY*2); flaps(o,tw=t); blood(vol(t,EV['open'],.05,.55),t,lambda z:np.where(z<.9,.80,.78+.10*z),-1.5,3.4,lambda z:np.where((z>.4)&(z<1.6),np.clip(o*2.2-.2,0,1),1)*(z<2.9)); orb(-26+34*u,79-2*u,4.75-.70*sm(u),(.0,.0,.62),38); LB.update(c=(0,0,.85),edge=(.5*math.cos(PH[0]),.5*math.sin(PH[0]),.95))
    if SHOT=='d1b': o,p=op(t,EV['barely']-CY*2); flaps(.15*o+.010*math.sin(t*40)*o); blood(vol(t,EV['barely'],.02,.40),t,lambda z:np.where(z<.55,.80,np.clip(.16+.10*(z-.9),.16,.7)),-1.5,3.4,lambda z:np.where((z>.35)&(z<1.5),np.clip(o*2.2-.2,0,1),1)*np.where(z>.6,(b0<.24),1)*(z<2.9)); orb(8+24*u,77-1*u,4.05-.55*u,(0,.0,.72),38); LB.update(c=(0,0,.85))
    if SHOT=='d2': o,p=op(t,EV['stiff']-CY*2); flaps(.13*o); blood(vol(t,0,.02,.3),t,lambda z:np.where(z<.55,.80,.18),-1.5,3.0,lambda z:np.where((z>.35)&(z<1.5),np.clip(o*2.2-.2,0,1),1)*np.where(z>.6,(b0<.16),1)*(z<2.4)); orb(-52+66*u,66+5*math.sin(math.pi*u),2.35-.35*sm(u),(.03,.03,.80),36); LB.update(cal=(.42*math.cos(PH[0]),.42*math.sin(PH[0]),.92),cal2=(.45*math.cos(PH[2]),.45*math.sin(PH[2]),.9))
    if SHOT=='d5':
        i_=EV['inside']; z0=float(np.interp(t,[0,EV['fold']+.55,i_-.5,i_+.25,T],[2.15,1.95,.75,-.30,-.30])); z0=sum(float(np.interp(max(0,t+k*.09),[0,EV['fold']+.55,i_-.5,i_+.25,T],[2.15,1.95,.75,-.30,-.30])) for k in(-2,-1,0,1,2))/5; o,p=op(t,.2); push=balloon(z0,0.); rail(z0); V.set(0.,1,c=(0,0,z0),k=.98); rp=lambda q:np.where((q>z0-.6)&(q<z0+2.0),.32,.10); flaps(.16*o,rp); blood(vol(t,.2,.03,.22),t,lambda z:np.where(z<.45,.85,np.clip(.45+.2*(z-1.2),.45,.95)),-2.0,3.5,lambda z:np.where((z>.2)&(z<1.4),0,1)); s=sm(t,.4,i_); orb(-30+46*sm(u),12-6*u,lerp_(7.0,6.6,s),(0,0,lerp_(2.35,.72,s))); LB.update(valve=(0,-.30,z0+.7),old=(.75,.2,.55))
    if SHOT=='d7':
        a_,b_=EV['up'],EV['aside']; e=sm(t,a_-.05,a_+.95)*(1-sm(t,b_-.10,b_+.32)); ev=sm(t,a_-.05,a_+.95); up=2.6*sm(t,b_+.35,T+.25); z0=-.30; push=balloon(z0+up,e); rail(z0+up); en=.965*ev; ff=lambda z:.27+.73*(en*(1-.10*(1-ev)*np.cos(z*2.3))+0*z); V.set(ev,.0 if ev<.9 else op(t,b_+.75)[0]*sm(t,b_+.6,b_+.8),c=(0,0,z0),k=1.0,rf=ff); pr=lambda q:np.where((q>z0)&(q<z0+1.36),.985*ff(q-z0)+.03,np.where((q>=z0+1.36)&(q<z0+2.0),push(q),0)); flaps(.22,pr); fl=1-sm(t,a_,a_+.4)+sm(t,b_+.7,b_+.95); blood(vol(t,.2,.03,.22)+.9*max(0,t-b_-.7),t,lambda z:np.where(z<.45,.85,.80),-2.0,3.5,lambda z:np.where((z>-.8)&(z<1.7),fl if t>b_+.6 else 0,1)*np.where((z>-.6)&(z<2.6)&(e>.05),0,1)); orb(14-34*sm(u),6+16*sm(u),6.6-.7*sm(u),(0,0,.72+.15*u)); LB.update(valve=(0,-.9*ev,.5),old=(1.12,.1,.85))
    if SHOT in('d7b','d12'):
        t0=EV['work']-CY*2 if SHOT=='d7b' else .25-CY; o,p=op(t,t0); z0=-.22; ff=lambda z:.955+0*z; V.set(1.,o,c=(0,0,z0),rf=ff); flaps(.22,lambda q:np.where((q>z0)&(q<z0+1.40),.99,0)); blood(vol(t,t0,.05,.55),t,lambda z:np.where(z<.9,.72,.74+.10*z),-1.5,3.6,lambda z:np.where((z>.2)&(z<1.6),np.clip(o*2.2-.2,0,1),1)*(z<2.9))
        if SHOT=='d7b': orb(-30+34*u,78-2*u,4.5-.6*sm(u),(0,.0,.70),38)
        else: orb(20-70*u,77+3*u,3.9+1.0*sm(u),(0,.0,.70),38)
        LB.update(c=(0,0,.8),old=(1.08*math.cos(PH[0]),1.08*math.sin(PH[0]),1.0))
    if SHOT=='d8': o,p=op(t,.35); V.set(1.,o*.96,k=1.); orb(-35+80*u,30-4*u,5.5-.6*sm(u),(0,0,.60)); LB.update(leaf=(.35,-.3,.85),leaf2=(-.35,-.2,.85))
    return LB
lerp_=lambda a,b,u:a+(b-a)*u
run(pose)
