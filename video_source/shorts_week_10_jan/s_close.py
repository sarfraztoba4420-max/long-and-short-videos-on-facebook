# close-ups at true size (1 unit = 10 mm). c4 = folded plug in its tube next to a pencil | e6 = whole pacemaker next to a vitamin | e9 = the battery inside
for q_ in('base','dev'): exec(open(f'/tmp/claude-0/s/403302907423/scratchpad/wk3/{q_}.py').read())
S=SHOT; BG.inputs['Color'].default_value=(.006,.022,.046,1); sc.cycles.max_bounces=4; studio(); away=A3([0,0,900.]); lp=lambda a,b,u:A3(a,float)*(1-u)+A3(b,float)*u
def orb(az,el,d,tg,l=50): a,e=math.radians(az),math.radians(el); aim((tg[0]+d*math.sin(a)*math.cos(e),tg[1]-d*math.cos(a)*math.cos(e),tg[2]+d*math.sin(e)),tg,l)
def rotax(R,ax,an): return axr_(ax,an)@R
def axr_(ax,an): ax=A3(ax,float); ax/=np.linalg.norm(ax); K=A3([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(an)*K+(1-math.cos(an))*K@K
L1=light((-5,-7,7),620,3.5,(1,.95,.88)); L2=light((6,-6,-1),260,4,(.70,.84,1)); L3=light((2,7,5),900,3,(.35,.60,1)); L4=light((-6,5,-3),420,3,(.35,.60,1)); L5=light((0,-6,-6),90,3,(1,.8,.6))
if S=='c4':
    OC=Occl(3.33); AX=frm((0,0,-1),(0,1,0)); shb=mat('shb',(.10,.30,.66),.22,.8,emit=.06); shc=mat('shc',(.30,.55,.95),.12,1.,emit=.04,ec=(.3,.6,1),alpha=.20); SH1=Lathe('sh1',2,shb,48); SH2=Lathe('sh2',6,shc,48); BAND=[Lathe('bd',4,mat('bd',(1,.72,.25),.25,.6),48) for _ in(0,1)]; CB=Tube('cb',40,steel,12)
    na,nz=96,110; pa=mat('paint',(.95,.52,.04),.24,.9); wd=mat('wood',(.80,.58,.36),.65,.1,.35,22,bd=.01,col2=(.88,.68,.46),cs=9,stretch=(3,3,.4)); gr=mat('graph',(.045,.045,.05),.35,.4); a=np.arange(na)*2*np.pi/na; hx=.36*math.cos(math.pi/6)/np.cos((a%(math.pi/3))-math.pi/6)*(1+.0*a); z=np.concatenate([np.linspace(0,.36,14),np.linspace(.40,2.6,60),np.linspace(2.8,11,nz-74)]); cone=.018+z*.185; R_=np.minimum(cone[:,None],hx[None]); V=np.stack([R_*np.cos(a),R_*np.sin(a),np.broadcast_to(z[:,None],R_.shape)],2).reshape(-1,3); F=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nz-1) for j in range(na)]; PEN=mesh('pen',V,F,pa); PEN.data.materials.append(wd); PEN.data.materials.append(gr)
    PEN.data.polygons.foreach_set('material_index',[2 if z[i]<.36 else 1 if cone[i]*.5+cone[i+1]*.5<hx[j]*.995 else 0 for i in range(nz-1) for j in range(na)]); PEN.data.update()
if S in('e6','e9'):
    CP=Caps()
if S=='e6':
    boxm=mat('box',(.80,.84,.90),.24,.7); P(boxm)['Metallic'].default_value=.45; hdr=mat('hdr',(.35,.65,1),.1,.9,emit=.25,ec=(.3,.7,1),alpha=.70); a=np.linspace(0,2*np.pi,72,endpoint=False); sq_=lambda e:np.sign(e)*np.abs(e)**.62; ol=np.stack([2.45*sq_(np.cos(a)),0*a,2.25*sq_(np.sin(a))],1); th_=[(-.36,.86),(-.33,.93),(-.26,.975),(-.15,1),(.15,1),(.26,.975),(.33,.93),(.36,.86)]; m=len(th_); n=72; BXV=np.concatenate([ol*A3([q,0,q])+A3([0,y,0]) for y,q in th_]+[A3([[0,-.375,0],[0,.375,0]])]); BXF=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[(m*n,(j+1)%n,j) for j in range(n)]+[(m*n+1,(m-1)*n+j,(m-1)*n+(j+1)%n) for j in range(n)]
    HV=BXV*A3([.80,.92,.30])+A3([-.1,0,2.45]); BX=mesh('box',BXV,BXF,boxm); HD=mesh('hdr',HV,BXF,hdr); ld=mat('lead',(.93,.90,.80),.30,.6); LD=[Tube('ld',70,ld,12) for _ in(0,1)]; LP=[spline([(1.5,q*.12,2.6+q*.1),(2.6,q*.2,3.1+q*.25),(3.4+q*.3,q*.3,4.6),(2.4+q*.4,.2,6.6),(3.2+q*.5,.6,9.5)],70) for q in(-1,1)]
    vit=mat('vit',(.95,.42,.03),.10,1.,emit=.26,ec=(1,.36,.02)); vb,vf=ball(48,30,1); vb=A3(vb); VT=mesh('vit',vb,vf,vit); SEAM=Tube('seam',97,mat('sm',(1,.62,.16),.2,.9,emit=.25,ec=(1,.5,.08)),8)
if S=='e9':
    for l,q in CP.p[:4]: 
        m=l.o.data.materials[0].copy(); l.o.data.materials[0]=m
    SHM=[l.o.data.materials[0] for l,q in CP.p[:4]]; cell=mat('cell',(.10,.12,.15),.4,.5); CEL=Lathe('cell',6,cell,48); capm=mat('capm',(.85,.88,.92),.2,.6); P(capm)['Metallic'].default_value=1.; CAP=[Lathe('cp',5,capm,48) for _ in(0,1)]; SEG=[]; 
    for i in range(5): m=mat(f'seg{i}',(.05,.25,.12),.3,.6,emit=.02,ec=(.12,1,.42)); SEG.append((Lathe('sg',6,m,48),m))
    pcb=mat('pcb',(.02,.24,.12),.4,.5); PCB=mesh('pcb',[(x*.07,y*.012,z) for z in(-.28,-.125) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],pcb,False); PV=A3([v.co[:] for v in PCB.data.vertices]); CHP=[mesh('ch',[(x*w_,y*.02,z*h_) for z in(-1,1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mt,False) for w_,h_,mt in((.030,.026,dark),(.018,.014,gold_),(.022,.012,dark))]; CV=[A3([v.co[:] for v in o.data.vertices]) for o in CHP]; GL=light((0,-2,0),1,1.2,(.2,1,.5))
def pose(t):
    u=t/T; LB={}
    if S=='c4':
        f=EV['fix']; th,pe=EV['thin'],EV['pencil']; zc=float(np.interp(t,[0,.10,.55,1.05,1.75,T],[-1.60,-1.55,-.55,.70,2.10,2.30])); q2=1-sm(t,.10,.66); q1=1-sm(t,.48,1.06); x0=-.62*sm(t,1.2,pe-.1); c=A3([x0,0,zc]); sz=1-.52*(1-(q1+q2)/2); OC.set(q1,q2,AX*A3([1,1,sz]),c)
        OC_=OC; far,near=(x_*sz for x_ in OC.end(q1,q2)); zt=.30+.0*t; ro,ri=.235,.205; SH1.set([(ro,3.6),(ro,14)],c=(x0,0,0)); SH2.set([(ri,3.6),(ri,zt+.02),(ri+.008,zt),(ro-.005,zt),(ro,zt+.03),(ro,3.6)],c=(x0,0,0)); [b.set([(ro*1.0,z_),(ro*1.045,z_+.02),(ro*1.045,z_+.12),(ro*1.0,z_+.14)],c=(x0,0,0)) for b,z_ in zip(BAND,(3.5,zt+.10))]; nz_=zc-near; CB.set(np.linspace([x0,0,nz_+.02],[x0,0,max(14.,nz_+1)],40),.045)
        s=sm(t,pe-.62,pe+.02); PEN.location=(.62+5.5*(1-s),-.10*(1-s),.30); PEN.rotation_euler=(0,.35*(1-s),.4+.5*(1-s)); d=lp([11.6],[8.4],sm(t,.7,pe))[0]-.7*sm(t,pe,T); orb(-16+30*sm(u),6-3*u,d,(.02*sm(t,1.5,pe),0,lp([.15],[1.55],sm(t,.5,pe-.2))[0]))
        z_=2.6; LB.update(tl=(x0-ro,0,z_),tr=(x0+ro,0,z_),pl=(.62-.36,0,z_+.6),pr=(.62+.36,0,z_+.6),plug=(x0,0,zc),tip=(x0,0,zt))
    if S=='e6':
        th,wh,vi=EV['this'],EV['whole'],EV['vit']; k=sm(t,th-.42,th+.10); a_=.35*math.sin(t*1.7)-.25; Rb=axr_((0,0,1),a_-1.1*k)@axr_((0,1,0),-.10+.25*k); off=A3([-7.5*k**1.5,1.5*k,1.4*k]); sc_=1.-.35*k; [setv(o,(V*sc_)@Rb.T+off+A3([0,0,-.55*(1-k)])) for o,V in((BX,BXV),(HD,HV))]; [l.set((P_*sc_)@Rb.T+off+A3([0,0,-.55*(1-k)]),.10*sc_) for l,P_ in zip(LD,LP)]
        e=sm(t,th-.62,th+.0); sp=(1-e)*7+1.0*(t-th)*(1-sm(t,vi-.7,vi))+.0; pk=sm(t,vi-.55,vi-.05); ax_=A3([math.sin(.55-.55*pk),-.25*(1-pk),math.cos(.55-.55*pk)]); ax_=ax_/np.linalg.norm(ax_); R=frm(ax_,(0,1,0)); c=A3([5.5*(1-e)-.62*pk,-1.0*(1-e),-2.6*(1-e)+.05]); CP.set(R,c+ax_*1.30,2.6,hk=1.,spin=sp)
        for l,q in CP.p: pass
        v=sm(t,vi-.50,vi+.05); vc=A3([.72+5.2*(1-v),-.2*(1-v),.02+.9*(1-v)]); vr=axr_((0,1,0),1.6*(1-v))@axr_((0,0,1),.4*t); X=vb.copy(); zz=X[:,2]; X=np.stack([X[:,0]*.44,X[:,1]*.44,np.sign(zz)*np.abs(zz)**.80*1.22],1); rr=np.clip(1-np.abs(zz)**2.6,0,1)**.5/np.maximum(np.sqrt(np.clip(1-zz**2,1e-9,1)),1e-6); X[:,:2]*=np.where(np.abs(zz)<.999,rr,0)[:,None]*1.; setv(VT,X@vr.T+vc); g=np.linspace(0,2*np.pi,97); sx=np.sign(np.sin(g))*np.abs(np.sin(g))**.80*1.22; sr=.44*np.clip(1-np.abs(np.sin(g))**2.6,0,1)**.5*np.sign(np.cos(g)); SEAM.set(np.stack([sr*1.003,0*g,sx*1.003],1)@vr.T+vc,.016)
        d=float(np.interp(t,[0,th-.3,th+.25,vi-.6,vi+.1,T],[13.6,12.6,7.0,5.6,6.6,6.1])); orb(-12+22*sm(u),5-2*u,d,(0,0,lp([.9],[0],k)[0])); LB.update(cap=c,ct=c+A3([0,0,1.32]),cb=c-A3([0,0,1.32]),vit=vc,vt=vc+A3([0,0,1.22]),box=off+A3([0,0,0]))
    if S=='e9':
        fv=EV['five']; ax_=A3([.42,-.12,.90]); ax_/=np.linalg.norm(ax_); R=frm(ax_,(0,1,0))@axr_((0,0,1),.5+.45*t); k_=2.6; c=ax_*1.30+A3([0,0,.1]); CP.set(R,c,k_,hk=1.,spin=0.); o=sm(t,.02,.46); 
        for m in SHM: P(m)['Alpha'].default_value=1-.80*o
        CEL.set([(0,-.32*k_),(.098*k_,-.32*k_),(.102*k_,-.33*k_),(.102*k_,-.88*k_),(.098*k_,-.89*k_),(0,-.89*k_)],R,c); [q.set([(0,z_*k_),(.106*k_,z_*k_),(.108*k_,(z_+.008)*k_),(.106*k_,(z_+.022)*k_),(0,(z_+.022)*k_)],R,c) for q,z_ in zip(CAP,(-.325,-.905))]
        for i,(l,m) in enumerate(SEG): z0=-.875+i*.107; on=sm(t,.30+i*.17,.48+i*.17); l.set([(.103*k_,z0*k_),(.111*k_,(z0+.006)*k_),(.113*k_,(z0+.02)*k_),(.113*k_,(z0+.075)*k_),(.111*k_,(z0+.089)*k_),(.103*k_,(z0+.095)*k_)],R,c); P(m)['Emission Strength'].default_value=.03+on*(.62+.16*math.sin(t*6-i*.9))
        setv(PCB,(PV*k_)@R.T+c); [setv(o_,((V+A3(q))*k_)@R.T+c) for o_,V,q in zip(CHP,CV,((-.02,-.028,-.215),(.035,-.026,-.155),(.03,-.028,-.25)))]; GL.location=[float(x) for x in c+R@A3([0,0,-.6*k_])+A3([0,-1.4,0])]; GL.rotation_euler=(math.pi/2,0,0); GL.data.energy=16*sm(t,.3,1.2); orb(-20+32*sm(u),8-6*u,lp([5.7],[4.5],sm(u))[0],(0,0,.08)); LB.update(bat=c+R@A3([0,0,-.6*k_]),top=c,bot=c+R@A3([0,0,-1.0*k_]))
    return LB
run(pose)
