# inside the cut-open real heart. shots c1 c2 c3 c5b c6 c7 c8 c11 c12 | d2b d6 | e2 e3 e4 e7b e8
for q_ in('base','hcut','dev'): exec(open(f'/tmp/claude-0/s/403302907423/scratchpad/wk3/{q_}.py').read())
S=SHOT; MODE='fourhole' if S[0]=='c' else 'lvot' if S[0]=='d' else 'four' if S in('e3','e4') else 'right'
H=CutHeart(MODE); L=H.LM; BG.inputs['Color'].default_value=(.006,.022,.046,1); sc.cycles.max_bounces=3; LI=hlights(); lp=lambda a,b,u:A3(a,float)*(1-u)+A3(b,float)*u
def orb(az,el,d,tg,l=60): a,e=math.radians(az),math.radians(el); aim((tg[0]+d*math.sin(a)*math.cos(e),tg[1]-d*math.cos(a)*math.cos(e),tg[2]+d*math.sin(e)),tg,l)
def beat(p): p=p%1; return sm(p,0,.16)*(1-sm(p,.34,.56)),sm(p,.80,.90)*(1-sm(p,.95,1.)),2*sm(p,.42,.52)*(1-sm(p,.90,.985))-1
def go(t,bpm,ph,base,amp): x=t*bpm/60+ph; k=math.floor(x); return base*t+amp*(k+sm(x-k,.0,.55))      # distance the blood has moved: a push with every beat
red_=mat('red_',(.66,.008,.008),.22,.7,emit=.28,ec=(1,.05,.03)); blu_=mat('blu_',(.08,.09,.42),.22,.7,emit=.22,ec=(.10,.16,.95)); hot=mat('hot',(1,.85,.35),.4,0,emit=7,ec=(1,.72,.16)); hotb=mat('hotb',(1,1,.9),.4,0,emit=12,ec=(1,.92,.60)); away=A3([0,0,900.])
def ringat(tb,c,ax,r,w,n=65): R=frm(ax,(0,0,1) if abs(ax[1])>.9 else (0,1,0)); a=np.linspace(0,2*np.pi,n); tb.set(np.stack([r*np.cos(a),r*np.sin(a),0*a],1)@R.T+c,w)
if MODE=='fourhole':
    hol=L['hole']; AX=L['holeL']-L['holeR']; AX=AX/np.linalg.norm(AX); RF=frm(AX); at=lambda x:hol+AX*x
    WIDE=S in('c1','c2','c3','c11','c12'); nb=1 if S in('c1','c2') else .6
    SB=Stream('sb',[L['ivct'],(-.85,.22,.22),(-.66,-.04,-.08),L['tric'],(.05,-.12,-.95),(.45,-.1,-1.15)],[.17,.24,.27,.20,.18,.10],int(150*nb),blu_,.040,3); SR=Stream('sr',[(.62,.30,1.30),(.42,.2,1.05),L['mitral'],(.78,.02,-.10),(1.25,-.02,-.80)],[.22,.30,.21,.20,.13],int(150*nb),red_,.040,5); LK=Stream('lk',[(.62,.30,1.42),at(.52),at(.20),hol,at(-.25),at(-.58),(-.66,-.08,-.12),L['tric'],(.05,-.12,-.95)],[.26,.20,.15,.135,.15,.19,.22,.18,.15],int(230*nb),red_,.040,8); GR=Tube('gr',65,mat('gr',(1,.8,.25),.4,0,emit=4,ec=(1,.70,.15)),8)
    if S in('c5b','c6','c7','c8','c11','c12'): OC=Occl(); SHT=Lathe('sht',6,mat('shm',(.12,.30,.62),.25,.7,emit=.05),30); TUB=Tube('tub',150,mat('tubm',(.12,.30,.62),.25,.7,emit=.05),16); CBL=Tube('cbl',40,steel,8)
    if S in('c5b','c6','c7'): RT=spline([(-.95,1.9,-.40),(-.97,1.2,.05),(-.95,.70,.18),(-.86,.22,.14),at(-.52),at(-.28),hol,at(.4),at(.9)],500); rl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(RT,axis=0),axis=1))]); hd=rl[np.argmin(np.linalg.norm(RT-hol,axis=1))]
    def sheath(x):      # tip x units past the middle of the hole
        d=np.linspace(0,hd+x,150); C=np.stack([np.interp(d,rl,RT[:,j]) for j in range(3)],1); TUB.set(C,.073); q=C[-1]-C[-4]; q/=np.linalg.norm(q)+1e-9; SHT.set([(.076,-.05),(.082,-.05),(.084,-.02),(.078,.0),(.060,.0),(.055,-.05)],frm(q),C[-1])
    def nosheath(): TUB.set(np.linspace([0,0,900],[0,0,901],150),1e-4); SHT.set([(1e-4,0)]*6,np.eye(3),away)
    if S=='c8_old':      # new tissue grows from the wall over the plug
        tm=H.M['atr']; nr,na=26,72; TS=[Grid('ts',nr,na+1,tm) for _ in(0,1)]; TW=[Tube('tw',na+1,mat('twm',(1,.45,.32),.3,.6,emit=.9,ec=(1,.25,.12)),8) for _ in(0,1)]; ga=np.linspace(0,2*np.pi,na+1); gn=A3([noise.noise(Vector((math.cos(a)*1.5,math.sin(a)*1.5,2))) for a in ga]); P0=[A3([(.60,.118),(.52,.124),(.465,.150),(.455,.180),(.41,.206),(.30,.255),(.16,.310),(.07,.385),(0.001,.395)]),A3([(.53,-.118),(.45,-.124),(.405,-.150),(.395,-.182),(.35,-.208),(.25,-.258),(.13,-.312),(.07,-.388),(0.001,-.398)])]; P0=[rs(p,60)[0] for p in P0]
        def grow(g):
            for i,(G_,W_,p) in enumerate(zip(TS,TW,P0)):
                f=np.clip(g*(1+.28*gn*(1-g)),0,1); x=np.linspace(0,1,nr)[:,None]*f[None]*59; j=np.clip(x.astype(int),0,58); q=x-j; r=p[j,0]*(1-q)+p[j+1,0]*q; z=p[j,1]*(1-q)+p[j+1,1]*q; X=np.stack([r*np.cos(ga),r*np.sin(ga),z],-1); 
                if i==1: X=X[:,::-1]
                G_.set(X,RF,hol); W_.set((X[-1]@RF.T+hol) if g<.985 else X[-1]*1e-3+away,.012*(1-.6*g))
if MODE=='lvot':
    AV=H.P['aortic_valve']['V']; ac=AV.mean(0); ad=H.P['ascending_aorta']['V'].mean(0)-ac; ad[1]*=.4; ad/=np.linalg.norm(ad); ah=(AV-ac)@ad; RA_=np.linalg.norm((AV-ac)-ah[:,None]*ad,axis=1); Rr=np.percentile(RA_,70); print('valve radius',round(Rr,3),'height',ah.min().round(2),ah.max().round(2),'axis',ad.round(2)); RV=frm(ad)
    JT=Stream('jt',[(.35,.05,-2.0) if False else (-.05,.10,-1.35),(-.05,.05,-.80),ac-ad*.35,ac,ac+ad*.45,ac+ad*1.1,(.95,.05,1.55)],[.20,.20,.16,.05,.13,.22,.20],200,red_,.036,4); bv,bf=ball(10,7,1); bv=A3(bv)*(1+.4*A3([noise.noise(Vector(v)*1.7) for v in ball(10,7,1)[0]]))[:,None]; g=np.random.default_rng(2); ci=g.choice(np.where(ah<np.percentile(ah,75))[0],70); CL=Batch('cl',bv,bf,70,mat('cal2',(.80,.66,.40),.75,.15,.9,14,bd=.02,col2=(.90,.80,.58),cs=9)); cz=(.013+.030*g.random(70)**1.6)[:,None,None]*np.stack([np.linalg.qr(g.normal(size=(3,3)))[0] for _ in range(70)])
    if S=='d6': V_=TV(); CT_=Tube('ct',60,mat('ctm',(.12,.30,.62),.25,.7),14); WR=Tube('wr',60,steel,8); top_=spline([(.95,.10,2.3),(.92,.02,1.7),(.72,0,1.15),ac+ad*.62],60)
if MODE in('four','right'):
    def cond(name,p,n=70): t_=Tube(name,n,hot,8); t_.p=spline(p,n); t_.l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(t_.p,axis=0),axis=1))]); return t_
    PU=[mesh('pu',*ball(14,10,1),hotb) for _ in range(12)]; PUV=A3(ball(14,10,1)[0]); wire_=mat('wire_',(.92,.70,.18),.35,.5,emit=.55,ec=(1,.66,.10)); GLW=[Tube('gl',65,mat(f'gl{i}',(1,.85,.35),.4,0,emit=3.2,ec=(1,.72,.18)),7) for i in range(4)]; SPK=light((0,-9,0),1,.10,(1,.78,.36)); GV=None
    def flash(c,e): c=A3(c); SPK.location=[float(q) for q in c+A3([0,-.30,.05])]; SPK.rotation_euler=(math.pi/2,0,0); SPK.data.energy=max(0,float(e))
    def wavering(g,c,f,on,rmax=.70,ax=(0,1,0)): ringat(g,A3(c)+A3([0,-.02,0]),A3(ax,float),.04+rmax*f,.0085*(1-f)+1e-5) if on and 0<f<1 else g.set(np.linspace(away,away+1,65),1e-4)
    def dot(o,V,c,r): setv(o,V*max(r,1e-5)+(A3(c) if r>1e-4 else away))
if MODE=='four':
    y=-.035; SA=(-1.10,y,.86); AVN=(-.11,y,.14); HB=(.10,y,-.10)
    LINES=dict(n1=([SA,(-.98,y,.98),(-.72,y,.98),(-.45,y,.80),(-.27,y,.52),AVN],0,.42),n2=([SA,(-1.32,y,.55),(-1.44,y,.05),(-1.40,y,-.45)],0,.34),n3=([(-.72,y,.98),(-.42,y,1.18),(0,y,1.45),(.45,y,1.52),(.78,y,1.28)],.12,.40),
        his=([AVN,(-.02,y,.02),HB],.60,.68),lb=([HB,(.42,y,-.32),(.80,y,-.74),(1.18,y,-1.08),(1.44,y,-1.24)],.68,.88),rb=([HB,(.24,y,-.48),(.44,y,-.86),(.66,y,-1.22),(.80,y,-1.44)],.68,.86),
        l2=([(1.44,y,-1.24),(1.62,y,-1.02),(1.62,y,-.60),(1.50,y,-.15),(1.34,y,.22)],.88,1.0),r2=([(.80,y,-1.44),(.50,y,-1.50),(.10,y,-1.45),(-.32,y,-1.34),(-.62,y,-1.18)],.86,1.0),
        b1=([(1.18,y,-1.08),(1.30,y,-1.36),(1.52,y,-1.52)],.86,.98),b2=([(1.62,y,-.80),(1.78,y,-.72),(1.84,y,-.45)],.92,1.0),b3=([(.80,y,-.74),(.86,y,-.98),(.98,y,-1.26)],.80,.95),b4=([(.44,y,-.86),(.58,y,-.98),(.70,y,-1.10)],.80,.93),b5=([(.10,y,-1.45),(.16,y,-1.60),(.30,y,-1.68)],.92,1.0),b6=([(1.56,y,-.35),(1.70,y,-.25),(1.70,y,0)],.95,1.0))
    CN={k:(cond(k,v[0]),v[1],v[2],Tube('w'+k,70,wire_,7)) for k,v in LINES.items()}
    def follow(k,p,H_):      # keep the wires on the moving muscle: same squeeze as the wall
        q=p; h=(q-H.base)@H.ax; w=(lambda x:x*x*(3-2*x))(np.clip((h+.10*H.AL)/(.55*H.AL),0,1))[:,None]; rad=(q-H.base)-h[:,None]*H.ax; lon=h[:,None]*H.ax; X=q-w*((1.25*H_)*rad+(.75*H_)*lon); X[:,1]=q[:,1]; return X
    def wires(ph,v,on=1.,flick=1.):      # ph = how far this beat's spark has run (0..1), then it fades
        for i,(k,(tb,a,b,wr)) in enumerate(CN.items()):
            X=follow(k,tb.p,v); wr.set(X,.0125 if k[0] in 'nhlr' and k not in('l2','r2') else .0085); f=np.clip((ph-a)/(b-a),0,1.6); s=tb.l/tb.l[-1]; g=np.exp(-((s-f*1.12)/.16)**2)*(1 if 0<f<1.12 else 0)*on; lit=(s<f)*np.clip(1-(f-s)*.9,.0,1)*.35*on*(f>0); tb.set(X+A3([0,-.012,0]),np.maximum(1e-5,.046*np.maximum(g,lit)*flick)); hd=X[min(69,int(np.searchsorted(s,min(1,f*1.12))))]; dot(PU[i%12] if i<12 else PU[11],PUV,hd,.055*on*flick if 0<f<.9 else 0)
if MODE=='right':
    SA=A3([-1.04,-.03,1.02])
    if S in('e7b','e8'):
        C_=Caps(); from mathutils.bvhtree import BVHTree; T_=[BVHTree.FromPolygons(H.P[k]['V'].tolist(),[tuple(p.vertices) for p in H.P[k]['o'].data.polygons]) for k in('heart_right_ventricle','interventricular_septum')]
        def wallat(x,z): return min([h[0][1] for h in (b.ray_cast(Vector((x,.03,z)),Vector((0,1,0)),3.) for b in T_) if h[0] is not None] or [.4])
        for x_ in(.9,1.1,1.3): print('back wall depth',x_,[round(wallat(x_,z_),2) for z_ in(.4,.2,0,-.2,-.4)])
        tz=float(os.environ.get('TZ','.02')); tx=float(os.environ.get('TX','1.22')); tip=A3([tx,wallat(tx,tz)-.075,tz]); cax=A3([.72,.52,-.18]); cax/=np.linalg.norm(cax); CR=frm(cax,(0,0,1)); CK=.80; print('tip',tip.round(2)); shm=mat('shm',(.12,.30,.62),.25,.7,emit=.05); TUB=Tube('tub',150,shm,16); CUP=Lathe('cup',6,shm,30); RT=spline([(-1.25,.10,-1.9),(-1.10,.10,-1.2),(-.98,.06,-.6),(-.72,0,-.14),(-.25,-.06,.05),(.20,-.06,.10),tip-cax*CK*1.05-A3([0,.0,0]),tip],500); rl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(RT,axis=0),axis=1))]); RG=[Tube('rg',65,mat(f'rg{i}',(1,.85,.35),.4,0,emit=3,ec=(1,.72,.18),alpha=.8),7) for i in range(3)]
def pose(t):
    u=t/T; LB={k:v for k,v in L.items()}; bpm=74; bp=t*bpm/60+.86
    if MODE=='fourhole':
        k_=.55 if not WIDE else 1.; v,a,o=beat(bp); ex=None; st=1.
        if S=='c3':
            st=0.; nr_=A3([-.798,0,-.603]); gk=.03+.46*sm(t,EV['years']-.2,EV['st']+.75)
            def ex(name,X,q): h=(X-hol)@nr_; hh=np.clip(h,0,None); return X+(gk*hh**2/(hh+.30))[:,None]*nr_
        H.pose(.15*v*k_,.05*a*k_,o,ex); flow_=go(t,bpm,.86,.35,.62)
        if S=='c3': warp=lambda X:X
        SB.set(flow_,t); SR.set(flow_+.3,t); lk=1.
        if S=='c1': s=sm(t,.10,EV['hole']+1.15); orb(-10+16*sm(u)+4*math.sin(t*1.3),4,float(np.interp(s,[0,1],[10.6,3.7]))-.5*sm(t,1.6,T),lp((.22,0,-.42),hol+A3([.02,0,-.18]),s)); ringat(GR,hol,AX,.262+.012*math.sin(t*7),.012*sm(t,.25,.6)+1e-4)
        if S=='c2': orb(9-20*sm(u),5-3*u,lp([5.0],[6.3],sm(u))[0],lp(hol+A3([.10,0,-.10]),(-.20,0,.12),sm(u))); ringat(GR,hol,AX,.262,1e-4)
        if S=='c3': orb(-7+12*sm(u),3,11.2+.3*u,(.02,0,-.50)); ringat(GR,hol,AX,.262,1e-4); lk=1.
        LK.set(go(t,bpm,.62,.75,1.15),t,gain=lk if S in('c1','c2','c3') else (1. if S in('c5b','c6') else 1-sm(t,EV.get('this',0)-.3,EV.get('this',0)+.5) if S=='c7' else 1e-3),vis=None)
        if S=='c5b': h_,th=EV['heart'],EV['thr']; x=float(np.interp(t,[0,h_,th-.15,th+.45,T],[-1.75,-.95,-.42,.50,.62])); sheath(x); OC.set(0,0,RF,away); CBL.set(np.linspace(away,away+1,40),1e-4); orb(-24+36*sm(u),2+6*u,lp([7.0],[4.4],sm(u))[0],lp((-.55,0,.10),hol,sm(u))); ringat(GR,hol,AX,.262,.010*(1-sm(t,th-.1,th+.2))+1e-4); LB.update(tip=at(max(-.6,x)))
        if S in('c6','c7'):
            if S=='c6': q1=sm(t,EV['opens']-.35,EV['opens']+.55); q2=0.; z0=.50*(1-sm(t,EV['far']-.05,EV['far']+.60)); x=.62-.62*sm(t,.05,EV['opens']+.3)*1.0+0*z0; x=z0+.06+.10*(1-q1); e=sm(u); orb(16+24*e,9+16*e,4.2-.55*e,at(.08+.12*(1-e)))
            else: q1=1.; q2=sm(t,EV['sec']+.10,EV['this']+.05); z0=0.; x=.06-.62*sm(t,EV['sec']-.15,EV['this']-.1)-1.5*sm(t,EV['seal']-.35,T+.2); e=sm(t,.0,EV['this']+.2); orb(40-74*e,25-37*e,3.65+.35*sm(t,1.4,T),at(.20-.34*e))
            OC.set(q1,q2,RF,at(z0)); sheath(x); en=OC.end(q1,q2)[1]; rel=sm(t,EV['seal']-.45,EV['seal']-.1) if S=='c7' else 0; c0=at(z0+en-.09-rel*.35); CBL.set(np.linspace(c0,c0-AX*.55*(1-.3*rel)+A3([-.10,.05,-.22])*(.3+rel),40),.016); ringat(GR,hol,AX,.262 if S=='c6' else .5*sm(t,EV.get('seal',9)-.1,T)+.45,(1e-4 if S=='c6' or t<EV['seal']-.1 else .012*(1-sm(t,EV['seal'],T+.3)))+1e-4); LB.update(far=at(.16)+RF[:,0]*.3,near=at(-.16),plug=at(-.3))
        if S=='c8_old': OC.set(1,1,RF,hol); nosheath(); CBL.set(np.linspace(away,away+1,40),1e-4); g=sm(t,.25,T-.45); grow(max(.02,g)); orb(-36+26*sm(u),-12+10*sm(u),3.75-.35*sm(u),at(-.10)); ringat(GR,hol,AX,.3,1e-4); LB.update(ti=at(-.18)+RF[:,0]*.42)
        if S in('c11','c12'):
            OC.set(1,1,RF,hol); nosheath(); CBL.set(np.linspace(away,away+1,40),1e-4)
            if S=='c11': orb(14-26*sm(u),4,4.6+4.6*sm(u),lp(hol,(.15,0,-.35),sm(u)))
            else: orb(-30+48*sm(u),-6+12*sm(u),3.6+6.2*sm(t,.6,3.4),lp(at(-.1),(.18,0,-.45),sm(t,.6,3.4)))
            ringat(GR,hol,AX,.3,1e-4)
    if MODE=='lvot':
        if S=='d2b': p=t*80/60+.82; v,a,o=beat(p); H.pose(.19*v,.04*a,o); JT.set(go(t,80,.82,.10,1.15),t,gain=1.); orb(-8+14*u,2,8.4-1.7*sm(u),(.12,0,-.75)); 
        else:
            f_=EV['fast']; r1=72/60; r2=185/60; x=t*r1 if t<f_-.35 else (f_-.35)*r1+(t-f_+.35)*r2; ph=x+.5; k=sm(t,f_-.4,f_-.1); v,a,o=beat(ph); H.pose(.16*v*(1-k)+.035*k*(.5+.5*math.sin(2*math.pi*ph)),.05*a*(1-k),o*(1-k)+.12*k*math.sin(2*math.pi*ph)); dd=go(t,72,.5,.10,1.0) if t<f_-.35 else go(f_-.35,72,.5,.10,1.0)+.16*(t-f_+.35); JT.set(dd,t); z=-.30; V_.set(0.,1,R=RV,c=ac+ad*z*Rr,k=Rr*.94); C=np.vstack([top_,[ac+ad*.35,ac+ad*.0,ac-ad*.62]]); C=spline(C[::6],60); CT_.set(C,np.interp(np.arange(60),[0,40,46,59],[.052,.052,.030,.022])); q=np.linspace(0,1,60); WR.set(spline([ac-ad*.5,ac-ad*.95,(-.15,.05,-1.35),(-.02,.08,-1.62),(.10,.05,-1.40),(-.02,.03,-1.28)],60),.010); orb(-14+24*sm(u),3-2*u,7.6-1.9*sm(u),lp((.18,0,-.62),(.10,0,-.35),sm(u))); LB.update(new=ac)
        X=np.zeros((len(AV),3),np.float32); H.P['aortic_valve']['o'].data.vertices.foreach_get('co',X.ravel()); Xv=np.empty(len(AV)*3,np.float32); H.P['aortic_valve']['o'].data.vertices.foreach_get('co',Xv); Xv=Xv.reshape(-1,3); CL.set(cz,Xv[ci]); LB.update(valve=ac,lv=(-.1,0,-1.2))
    if S in('e2','e7b','e8'):
        if S=='e2': sp=EV['spark']; bp=(t-sp)/.82-.14; 
        elif S=='e8': m_=EV['miss']; bp=(t/.80+.55) if t<m_-.30 else None
        else: bp=t/.8+.5
        if bp is None: q=t-EV['spark']; v,a,o=(beat(.0+q/.80) if q>.10 else (0,0,.4)); act=q
        else: v,a,o=beat(bp); act=None
        H.pose(.15*v,.07*a,o)
        if S=='e2':
            q=((t-sp)%.82) if t>=sp else (t+.82-(sp%.82))%.82; k=math.exp(-((q)/.16)**2)+.0; s=sm(t,.1,sp); on=1 if t>.05 else 0; dot(PU[0],PUV,SA,(.030+.035*k)); 
            flash(SA,13*k+1.5);
            for i,g in enumerate(GLW): f=q/.60-i*.17; wavering(g,SA,f,1)
            for i in range(1,12): dot(PU[i],PUV,SA,0)
            orb(-16+22*sm(u),3+2*u,lp([9.8],[4.3],sm(t,.15,sp+.45))[0],lp((.25,0,.35),SA+A3([.16,0,-.10]),sm(t,.15,sp+.45))); LB.update(sa=SA)
        else:
            [wavering(g,SA,0,0) for g in GLW]; [dot(p,PUV,SA,0) for p in PU]; flash(tip,0)
            if S=='e7b': hk=EV['hook']; x=float(np.interp(t,[0,hk+.18,T],[1.0,1.0,1.0])); s=sm(t,-.6,hk+.12); back=.55*(1-s); C_.set(CR,tip-cax*back,CK,hk=sm(t,hk-.02,hk+.42)); d=np.linspace(0,rl[-1]-CK*(.30+back+.75*sm(t,hk+.3,T+.1)),150); C=np.stack([np.interp(d,rl,RT[:,j]) for j in range(3)],1); TUB.set(C,.128); q=C[-1]-C[-4]; q/=np.linalg.norm(q); CUP.set([(.128,-.02),(.133,-.02),(.133,.0),(.115,.004),(.105,-.02),(.105,-.05)],frm(q),C[-1]); [g.set(np.linspace(away,away+1,65),1e-4) for g in RG]; orb(-10+22*u,6+8*u,lp([6.2],[3.9],sm(u))[0],lp((.55,.1,.1),tip-cax*.30,sm(u)))
            else:
                C_.set(CR,tip,CK,1.); TUB.set(np.linspace(away,away+1,150),1e-4); CUP.set([(1e-4,0)]*6,np.eye(3),away)
                if act is None: q=((bp-.02)%1)*.80; [ringat(g,tip-cax*.02,cax,(.16+.62*f),.0075*(1-f)+1e-4) if 0<(f:=1-(q/.42+i*.18))<1 else g.set(np.linspace(away,away+1,65),1e-4) for i,g in enumerate(RG)]      # rings run inwards: it is listening
                else: [ringat(g,tip-cax*.02,cax,(.12+1.05*f),.014*(1-f)+1e-4) if 0<(f:=act/.45-i*.16)<1 else g.set(np.linspace(away,away+1,65),1e-4) for i,g in enumerate(RG)]; dot(PU[0],PUV,tip-cax*.02,.075*math.exp(-(max(0,act)/.16)**2) if act>0 else 0); flash(tip-cax*.1,30*math.exp(-(max(0,act)/.20)**2) if act>0 else 0)
                orb(12-26*sm(u),13-5*u,4.1-.55*sm(u),tip-cax*.32+A3([0,0,-.05]))
            LB.update(cap=tip-cax*CK*.5,tip=tip)
    if MODE=='four':
        if S=='e3': w_=EV['wire']; q=EV['sq']; t0=q-.62; P=[t0-1.55,t0]; cur=max([p for p in P if t>=p],default=None); ph=-1 if cur is None else (t-cur)/.70; bq=None if cur is None else (t-cur-.66)/.85; v,a,o=beat(bq) if bq is not None and 0<=bq<1 else (0,0,.7); a=0 if cur is None else sm(t,cur+.10,cur+.24)*(1-sm(t,cur+.42,cur+.58)); H.pose(.16*v,.07*a,o); wires(ph,.16*v,1. if 0<=ph<1.35 else 0.); [wavering(g,SA,(t-cur)/.45-i*.17 if cur is not None else -1,1,.45) for i,g in enumerate(GLW)]; flash(SA,14*math.exp(-((t-cur)/.18)**2) if cur is not None else 0); orb(-10+18*sm(u),2+2*u,11.4-1.2*sm(u),lp((.20,0,-.42),(.20,0,-.42),u)); LB.update(sa=SA,av=AVN)
        else:
            sk,sl,pa,fa=EV['skip'],EV['slow'],EV['pause'],EV['fail']; B=[-.25,.50,1.25,2.75,4.9]; cur=max([p for p in B if t>=p],default=None); ph=(t-cur)/.70 if cur is not None else -1; bad=sm(t,fa-.1,fa+.2); fl=1 if bad<.5 else (.25+.75*(math.sin(t*61)>-.2)*(math.sin(t*37+1)>-.4)); stop_=ph>.62 and cur==2.75; ph=min(ph,.62+.0*ph) if stop_ else ph; bq=(t-cur-.60)/.85 if cur is not None and cur!=2.75 else None
            v,a,o=beat(bq) if bq is not None and 0<=bq<1 else (0,0,.5); 
            if cur==2.75: q=(t-3.02)/1.5; v,a,o=(beat(q*.7) if 0<q<.5 else (0,0,.5)); v*=.6
            H.pose(.16*v,.04*a,o); wires(ph,.16*v,1. if 0<=ph<1.35 else 0.,fl); [wavering(g,SA,(t-cur)/.45-i*.17 if cur is not None else -1,1,.45) for i,g in enumerate(GLW)]; flash(HB,(16*math.exp(-((t-3.30)/.10)**2)+9*math.exp(-((t-fa)/.12)**2)) ); orb(8-18*sm(u),4-2*u,10.7+.4*math.sin(3.1*u)-.9*u,(.20,0,-.42)); LB.update(sa=SA,av=AVN,cut=HB)
    return LB
run(pose)
