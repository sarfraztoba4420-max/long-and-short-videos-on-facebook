# cells, big and glossy. EV m: fat (cell with one oil drop: unlock, cut, leave, shrink, refill) | muscle (fibres pull in fuel) | door (insulin key opens doors for sugar; or jammed) | heme (sugar sticks on a red cell) | burn (oil drop becomes CO2 and water)
MD=EV['m']; CM=EV['cam']; g=np.random.default_rng(EV.get('seed',4))
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
def cubes(n,s=.17,name='sg'): o=rbox((s,)*3,clay('sug','white',.18,.6,emit=.20) if 'sug' not in bpy.data.materials else bpy.data.materials['sug'],.2*s,seg=2); V=A3([v.co[:] for v in o.data.vertices]); F=[tuple(p.vertices) for p in o.data.polygons]; bpy.data.objects.remove(o); return Batch(name,V,F,n,bpy.data.materials['sug'])
def keyV():      # insulin drawn as a purple key
    m=clay('ky','purple',.18,.85,emit=.12); q=np.linspace(0,2*np.pi,40); r=Tube('kr',40,m,12); r.set(np.stack([-.62+.36*np.cos(q),0*q,.36*np.sin(q)],1),.115); sh=lathe([(0,-.30),(.11,-.30),(.11,1.05),(.08,1.10),(0,1.10)],m,18); sh.data.transform(Matrix.Rotation(math.radians(90),4,'Y')); return empty((r.o,sh,rbox((.16,.16,.34),m,.03,(.92,0,-.20)),rbox((.16,.16,.26),m,.03,(.62,0,-.17))))
if MD=='fat':
    NC=EV.get('nc',1); C0=[(0,0,0)] if NC==1 else [(x,y,z) for x,y,z in ((0,0,0),(-2.35,.5,1.05),(2.35,.4,.9),(-2.2,.3,-1.35),(2.25,.5,-1.45),(0,.7,2.35),(0,.7,-2.4),(-4.4,.8,-.2),(4.4,.8,-.4),(-4.3,1,2.3),(4.3,1,2.2),(-4.3,1,-2.6),(4.3,1,-2.8))[:NC]]
    v,f=ball(72,48,1); v=A3(v); no=A3([noise.noise(Vector((p*1.9).tolist())) for p in v]); mem=clay('mem',(.98,.70,.30),.14,.9,alpha=.34); oil=clay('oil',(1,.55,.03),.06,1.,emit=.20); nu=clay('nuc','purple',.25,.7); CE=[]
    for c in C0: CE.append((A3(c),mesh('mem',v,f,mem),mesh('oil',v,f,oil),mesh('nu',*ball(24,16,1),nu)))
    nd=EV.get('nd',90); DQ=g.random((nd,6)); DB=Balls(nd,clay('oils',(1,.62,.05),.08,1.,emit=.22),1.,(14,10)); en=clay('enz','teal',.2,.8,emit=.05); PAC=[]
    def pac(m):      # an enzyme: ball with a mouth
        a=np.radians(np.linspace(32,328,40)); b=np.linspace(-np.pi/2,np.pi/2,16); V=[(math.cos(p)*math.cos(q),math.sin(p),math.cos(p)*math.sin(q)) for q in a for p in b]; F=gridf(40,16)+[tuple(range(16)),tuple(range(39*16,40*16))[::-1]]; return mesh('pac',V,F,m)
    ne=EV.get('ne',6)
    for i in range(ne): PAC.append(pac(en))
    KY=[keyV() for _ in range(EV.get('nk',0))]; LK=None
    if EV.get('lock'): lb=clay('lkb',(1,.62,.02),.18,.9); lk=chrome(); q=np.linspace(0,np.pi,30); sh=Tube('sh',34,lk,12); LK=(empty((rbox((1.15,.46,.95),lb,.13,seg=5),lathe([(0,0),(.13,0),(.13,.02),(0,.02)],clay('hol','dark',.4,.2)))),sh); [setattr(o,'rotation_euler',(math.pi/2,0,0)) or setattr(o,'location',(0,-.235,.05)) for o in LK[0].children if o.name.startswith('la')]
    keyl((0,0,0),1.25,.92)
    def size(t): return float(smk(t,[(a,b) for a,b in EV.get('size',[[0,1.]])]))
    def pose(t):
        s0=size(t); lp_=EV.get('lp',99); R={}
        for i,(c,me_,oi,nn) in enumerate(CE):
            s=s0*(1+.02*math.sin(t*2.2+i)); w=1+.030*np.sin(t*2.6+v[:,0]*3+i)+.05*no*(1+2.4*(1-s)); wr=1-(1-s)*.28*(.5+.5*np.sin(np.arctan2(v[:,2],v[:,0])*11+4*no))*np.clip((1-s)*2.2,0,1); X=v*(1.45*s*w*wr)[:,None]*(A3([1,.96,1])); c_=c*A3([.55+.45*s]*3) if NC>1 and EV.get('pack') else c; setv(me_,X+c_); os_=max(.02,s**1.35*.90*EV.get('oilk',1.)); setv(oi,v*(1.42*os_*(1+.02*np.sin(t*3+v[:,2]*4)))[:,None]+c_+A3([.05,0,.02])); a=math.radians(38+i*70); r=1.33*s*(1+.0); nn.data.transform(Matrix()); nn.location=[float(q) for q in c_+A3([math.cos(a)*r,-.42*s,math.sin(a)*r])]; nn.scale=(.30,.20,.30); nn.rotation_euler=(0,-a,0)
        # enzymes nibble, droplets slip out
        cu=EV.get('cut',99); k=sm(t,cu-.4,cu+.1)
        for i,p in enumerate(PAC): a=i/ne*2*np.pi+.35*math.sin(t*.9+i)+.4; r=(1.42*s0**1.35*.90+.16)+1.1*(1-k); p.location=(r*math.cos(a),-.55,r*math.sin(a)); ch=.5+.5*math.sin(t*13+i*2); p.rotation_euler=(0,-a+math.pi+.0,0); p.scale=(.24*max(k,1e-3),.20*max(k,1e-3),.24*max(k,1e-3)*(1-.18*ch))
        lv=EV.get('lv',99); age=(t-cu)*.62-DQ[:,0]*EV.get('dsp',1.6); on=age>0; u=np.clip(age,0,1.4); a=DQ[:,1]*2*np.pi; r=1.2*s0+u*(3.6)*(.8+.4*DQ[:,2]); X=np.stack([np.cos(a)*r+.10*np.sin(t*4+DQ[:,3]*6),-.75-.5*DQ[:,4],np.sin(a)*r+.10*np.cos(t*3+DQ[:,3]*6)],1)
        if EV.get('refill'): r=5.0*(1-np.clip(u,0,1))+.9; X=np.stack([np.cos(a)*r,-.75-.4*DQ[:,4],np.sin(a)*r],1); on=on&(u<1.02)
        DB.set(X,np.where(on,(.075+.075*DQ[:,5])*np.clip(u*5,0,1),0))
        for i,kk in enumerate(KY): o=EV.get('kout',.6); a=i/len(KY)*2*np.pi+.5; r=2.15+2.8*sm(t,o,o+.9)+.08*math.sin(t*2+i); kk.location=(r*math.cos(a),-.7,r*math.sin(a)); kk.scale=(.42,)*3; kk.rotation_euler=(0,-a+math.pi,.2*math.sin(t*2+i))
        if LK: o=EV['open']; q=sm(t,o,o+.18); z_=sm(t,o+.55,o+.95); LK[0].location=(0,-1.95,-.15); LK[0].scale=(max(1e-3,1-z_),)*3; an=np.linspace(0,np.pi,24); P_=np.concatenate([[[.30,0,0]],np.stack([.30*np.cos(an),0*an,.22+.30*np.sin(an)],1),[[-.30,0,0.]]]); P_=spline(P_,34); P_=(P_-A3([.30,0,0]))@E(0,0,1.9*q).T+A3([.30,0,.18*q]) if q>0 else P_; LK[1].set((P_*(1-z_+1e-3))+A3([0,-1.95,.30-.0*z_]),.075*(1-z_)+1e-4); LK[0].rotation_euler=(0,.12*math.sin(t*30)*sm(t,o-.25,o)*(1-q),0)
        view(t); return dict(cell=(0,-1.4,0),top=(0,-.5,1.7*s0),lock=(0,-2.2,-.1),nuc=(1.05*s0,-1,.85*s0))
if MD=='door':
    # a slab of cell membrane seen from the front: outside (blood) above, inside below. doors = sugar gates, locks = insulin receptors
    ND=EV.get('nd',2); DX=EV.get('dx',[0.] if ND==1 else [-1.75,1.75]); lm1=clay('lh',(.06,.50,.62),.22,.8); lm2=clay('lt',(.85,.80,.55),.35,.5); xs=np.arange(-6.4,6.41,.30); ys=np.arange(0,2.0,.31); P_=A3([(x+(j%2)*.15,y,0) for j,y in enumerate(ys) for x in xs]); keep=np.ones(len(P_),bool)
    for d in DX: keep&=~((np.abs(P_[:,0]-d)<.64)&(P_[:,1]<1.4))
    P_=P_[keep]; HB=Balls(len(P_)*2,lm1,1.,(14,10)); TLs=Batch('tl',[(r*math.cos(a),r*math.sin(a),z) for z,r in((-.19,.045),(.19,.045)) for a in np.linspace(0,2*np.pi,9)[:-1]],[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)],len(P_)*4,lm2)
    dm=clay('dr','purple',.2,.8); DR=[]; rc=clay('rcp',(1,.62,.02),.2,.8)
    for d in DX: DR.append((d,[mesh('dh',np.zeros((1,3)),[],dm) for _ in range(0)],[rbox((.34,.95,1.05),dm,.13,seg=5) for _ in(0,1)],empty((rbox((.62,.5,.52),rc,.12,seg=4),lathe([(0,0),(.10,0),(.10,.02),(0,.02)],clay('hol','dark',.4,.2))))))
    for d,_,_,r in DR: [setattr(o,'rotation_euler',(math.pi/2,0,0)) or setattr(o,'location',(0,-.255,0)) for o in r.children if o.name.startswith('la')]
    KY=[keyV() for _ in DX]; ns=EV.get('ns',70); SQ=g.random((ns,7)); SG=cubes(ns,.24); keyl((0,0,0),1.35,.92); jam=EV.get('jam',0); XM=clay('xx','btn',.2,.7,emit=.25); XS=[empty([rbox((1.0,.16,.20),XM,.06,seg=4),rbox((1.0,.16,.20),XM,.06,seg=4)]) for _ in DX] if jam else []
    for x_ in XS: x_.children[0].rotation_euler=(0,.785,0); x_.children[1].rotation_euler=(0,-.785,0)
    MIT=[clay('mito',(.95,.36,.12),.3,.6)]; MB=Batch('mt',A3(ball(20,12,1)[0])*A3([.55,.25,.25]),ball(20,12)[1],EV.get('nm',7),MIT[0]); mq=g.random((MB.n,4))
    def pose(t):
        wv=lambda x,y:.07*np.sin(x*1.3+t*1.6)+.05*np.sin(y*2+t); z=wv(P_[:,0],P_[:,1]); n=len(P_); X=np.concatenate([P_+np.stack([0*z,0*z,z+.42],1),P_+np.stack([0*z,0*z,z-.42],1)]); HB.set(X,.158); T4=np.concatenate([P_+np.stack([0*z+dx,0*z,z+dz],1) for dx in(-.06,.06) for dz in(.20,-.20)]); TLs.set(np.tile(np.eye(3),(len(T4),1,1)),T4); op=[]
        for i,(d,_,ps,rc_) in enumerate(DR):
            k0=EV['key'][i]; o=sm(t,k0+.45,k0+.75) if not jam else 0; op.append(o); zd=float(wv(d,.4)); sh=(.05*math.sin(t*34)*sm(t,k0+.4,k0+.6)*(1-sm(t,k0+1.3,k0+1.6))) if jam else 0
            for s,p in zip((-1,1),ps): p.location=(d+s*(.175+.30*o)+sh,.42,zd); p.rotation_euler=(0,s*.10*o,0)
            rc_.location=(d+.0,-.32,zd+.62+.0); rc_.scale=(.9,)*3; u=sm(t,k0-.55,k0+.10); K_=KY[i]; tw=sm(t,k0+.15,k0+.42)*(1 if not jam else .22+.12*math.sin(t*30)*(t>k0+.4)); fl=sm(t,k0+1.2,k0+1.7) if jam else 0; K_.location=(d+.80+(1-u)*2.0+fl*1.2,-.55-(1-u)*1.2-fl*1.0,zd+.62+(1-u)*2.4-fl*2.6*fl+fl*1.2); K_.rotation_euler=(1.57*tw,0,0); K_.rotation_euler=Euler((1.45*tw,0,math.radians(168)+(1-u)*1.2+fl*3)); K_.scale=(.56,)*3
            if jam: q=back((t-k0-.75)/.35); XS[i].location=(d,-1.05,zd-.65); XS[i].scale=(max(1e-3,q)*.9,)*3
        a=SQ[:,0]; di=(SQ[:,1]*len(DX)).astype(int)%len(DX); X=np.stack([-6+12*a+.12*np.sin(t*1.7+SQ[:,2]*6)+.35*t*(1 if not jam else .5),-.6+1.6*SQ[:,3],.95+2.4*SQ[:,4]**.8+.10*np.sin(t*2+SQ[:,5]*6)],1); X[:,0]=(X[:,0]+6)%12-6
        if not jam:
            for j,d in enumerate(DX):
                k0=EV['key'][j]; m=(di==j)&(SQ[:,6]<.75); ts=k0+.65+SQ[:,2]*1.9; u=np.clip((t-ts)/.75,0,1); u1=np.clip(u/.45,0,1); u2=np.clip((u-.45)/.55,0,1); G=A3([d,.30,.75]); H_=np.stack([d+(SQ[:,3]-.5)*3.6*u2,.30-.5*u2,-.2-1.9*u2*(.6+.8*SQ[:,4])],1); Y=X*(1-u1)[:,None]+G*u1[:,None]; Y=np.where((u>.45)[:,None],G*(1-np.minimum(1,u2*2))[:,None]+H_*np.minimum(1,u2*2)[:,None],Y); X=np.where((m&(t>ts))[:,None],Y,X)
        else:      # sugar piles up outside
            f=EV.get('pile',1.); X[:,2]=.95+(X[:,2]-.95)*(1-.25*sm(t,.5,3))
        SG.set(rots(SQ[:,2:4]*6+t*1.2),X); mp=np.stack([-5+10*mq[:,0]+.1*np.sin(t+mq[:,1]*6),.2+.9*mq[:,1],-1.4-2.4*mq[:,2]],1); MB.set(rots(np.stack([0*mq[:,0],mq[:,3]*3],1)),mp); view(t); return dict(out=(0,-.5,2.6),inn=(0,-.5,-2.2),d0=(DX[0],-.6,0),d1=(DX[-1],-.6,0),lock=(DX[0],-.8,.62))
if MD=='muscle':
    mm=clay('mus','mus',.34,.5,.45,3,.05,stretch=(.35,2.2,2.2),col2=(.76,.16,.12),cs=1.6); YZ=[(y*1.02*.98+(k%2)*.0,(z+.5*(y%2))*1.12) for y in range(3) for k,z in enumerate(range(-4,5))]; TB=[]; n=120
    for y,z in YZ: o=Tube('mf',n,mm,22); TB.append((o,y,z))
    ns=EV.get('ns',90); SQ=g.random((ns,7)); kind=EV.get('fuel','fat'); SG=cubes(ns,.20) if kind=='sugar' else Balls(ns,clay('oils',(1,.62,.05),.08,1.,emit=.22),1.,(14,10)); GL=[glow((1,.30,.03)) for _ in range(5)]; cap=Tube('cap',90,clay('cpl',(.90,.10,.06),.18,.8,alpha=.42),16); RB_=Batch('rb',*disc(18,10,.17),26,clay('rbc',(.74,.01,.01),.22,.7)); keyl((0,0,0),1.35,.92)
    def pose(t):
        cz=1.35; w=.5-.5*math.cos(t*2*math.pi*EV.get('hz',1.1)); w=w**1.5; x=np.linspace(-6.5,6.5,n)
        for o,y,z in TB: sh=1+.16*w*np.exp(-(x/3.2)**2); zz=z*sh*.98-.75; band=1+.018*np.sign(np.sin(x*(15*(1+.10*w)))) ; o.set(np.stack([x*(1-.06*w),0*x+y*.92+.45,zz],1),.53*sh*band)
        C=spline([(-6.5,-.75,2.55),(-3,-.8,2.25),(0,-.85,2.45),(3,-.8,2.2),(6.5,-.75,2.5)],90); cap.set(C,.36); q=((np.arange(26)/26+t*.10)%1); i=q*89; j=i.astype(int); RB_.set(rots(np.stack([q*20,q*31+t],1)),C[j]+(C[np.minimum(j+1,89)]-C[j])*(i-j)[:,None])
        T0=SQ[:,0]*2.6-1.2; u=np.clip((t-T0*1.0)*.8%2.2 if False else ((t*.55+SQ[:,0])%1.0)*1.25,0,1.25); u1=np.clip(u,0,1); x0=-5.5+11*SQ[:,1]; tgt=np.stack([x0+.5*(SQ[:,2]-.5),-.62-.0*u,1.0-3.6*SQ[:,3]],1); st=np.stack([x0-1.0,-.95+0*u,2.35+0*u],1); e=u1*u1*(3-2*u1); X=st*(1-e)[:,None]+tgt*e[:,None]; X[:,1]-=.35*np.sin(np.pi*e); sc_=np.where(u>1,np.clip((1.25-u)/.25,0,1),1)*np.clip(u*8,0,1); 
        (SG.set(rots(SQ[:,4:6]*6+t*2)*np.maximum(sc_,1e-5)[:,None,None],X) if kind=='sugar' else SG.set(X,sc_*(.09+.06*SQ[:,4])))
        for i,gl in enumerate(GL): k=max(0,math.sin(t*2.6+i*1.7)); gl((-3.6+1.8*i,-.75,-.4-1.1*((i*2)%3)+.5),1.0,.62*k*k,.2)
        view(t); return dict(m=(0,-1.2,-.5),cap=(0,-1.2,2.4))
if MD=='heme':
    v,f=disc(90,40,2.3); D_=mesh('rbc',v,f,clay('rbc',(.72,.012,.012),.20,.8)); ns=EV.get('ns',46); SQ=g.random((ns,7)); SG=cubes(ns,.26); keyl((0,0,0),1.2,.92); VV=A3(v); r=np.linalg.norm(VV[:,:2],axis=1); up=(VV[:,2]>0); ix=[]; k=0; oth=RB2=Batch('rb',*disc(26,14,1.0),7,bpy.data.materials['rbc']); oq=g.random((7,5))
    from mathutils.bvhtree import BVHTree
    nn=vnorm(VV,A3(f)); nn*=np.sign((nn*VV*A3([0,0,1])).sum(1).mean()); cand=np.where(up&(r>.35)&(r<2.15))[0]; 
    while len(ix)<ns and k<9000:
        k+=1; i=int(g.choice(cand)); 
        if all(np.linalg.norm(VV[i]-VV[j])>.34 for j in ix): ix.append(i)
    ns=len(ix); SQ=SQ[:ns]; SG=cubes(ns,.26); ix=A3(ix)
    def pose(t):
        T_=E(math.radians(62)+.05*math.sin(t*1.3),math.radians(12)+.05*math.sin(t*1.1),t*.28); setv(D_,VV@T_.T); P1=(VV[ix]+nn[ix]*.10)@T_.T; ts=EV.get('t0',.2)+SQ[:,0]*EV.get('td',2.4); u=np.clip((t-ts+.7)/.7,0,1); e=u*u*(3-2*u); d=np.stack([(SQ[:,1]-.5)*9,-3.5-1.5*SQ[:,2],(SQ[:,3]-.5)*9],1); X=d*(1-e)[:,None]+P1*e[:,None]; SG.set((rots(SQ[:,4:6]*6*(1-e)[:,None]+t*2*(1-e)[:,None])@np.tile(T_,(ns,1,1)))*np.maximum(np.clip(u*6,0,1),1e-5)[:,None,None],X); oth.set(rots(oq[:,:2]*6+t*.5),np.stack([-7+14*((oq[:,2]+t*.03)%1),3.5+3*oq[:,3],-4+8*oq[:,4]],1)); view(t); return dict(c=(0,-1,0),top=(0,-1,2.0))
run(pose)
