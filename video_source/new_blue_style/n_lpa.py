# EV m: ball (one Lp(a) up close, the tail unfolds at 'tail') | wall (artery wall cut open: they slip between the lining cells and get stuck)
MD=EV['m']; CM=EV['cam']; g=np.random.default_rng(EV.get('seed',4)); exec(open(WD_+'lpakit.py').read())
def view(t): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],smk(t,[(a,b[3]) for a,b in CM]).tolist(),50)
if MD=='ball':
    a,b,c=ldl(True); hm=mesh('H',*a,LMAT['h']); bm2=mesh('B',*b,LMAT['b']); C0=spline(TAILP,60); TT=Tube('T',60,LMAT['t'],12); KJ=np.linspace(4,59,11).astype(int); KR=[mesh('K',*kring(A3([0,0,0]),i,1.12,10,24),LMAT['t']) for i in range(11)]; e=empty((hm,bm2,TT.o,*KR)); keyl((.8,0,0),1.25,.95); nb=EV.get('nb',7); SM=Lpas(nb); Q0=g.random((nb,6)); SX=A3([(-2.6,3.2,2.9),(3.4,3.6,2.5),(-3.0,3.0,-2.6),(3.2,3.4,-3.1),(.4,4.4,4.3),(-.6,4.2,-4.4),(-3.8,4.6,.6)])[:nb]
    def pose(t):
        ta=EV.get('tail',-9); C_=C0.copy(); u=np.linspace(0,1,60); C_[:,2]+=.16*u*np.sin(t*2.6-u*5); C_[:,1]+=.10*u*np.cos(t*2.1-u*4); k=sm(t,ta,ta+.75); C_=C_[0]+(np.stack([np.interp(u*max(k,.02),u,C_[:,j]) for j in range(3)],1)-C_[0]); TT.set(C_,.050 if k>.02 else 1e-4)
        for i,(j,o) in enumerate(zip(KJ,KR)): x=C0[j].copy(); w_=u[j]; x[2]+=.16*w_*math.sin(t*2.6-w_*5); x[1]+=.10*w_*math.cos(t*2.1-w_*4); q=back((t-ta-.08-i*.055)/.30) if ta>-5 else 1.; o.location=[float(v) for v in x]; o.scale=(max(1e-3,q),)*3; o.rotation_euler=(.25*math.sin(t*2+i),.2*math.cos(t*1.7+i),0)
        s=1+.015*math.sin(t*3); e.scale=(s,)*3; e.rotation_euler=(.08*math.sin(t*1.2),math.radians(EV.get('ry',52))+.10*math.sin(t*1.5),math.radians(EV.get('r0',0)+EV.get('rv',9)*t)); e.location=(EV.get('x',0),0,.07*math.sin(t*1.9))
        SM.set(rots(Q0[:,:2]*6+t*.5),SX+.25*np.sin(t*.8+Q0[:,2:5]*6),.42+.18*Q0[:,5],1. if EV.get('bt',1) else 0); view(t); R=E(*e.rotation_euler); L_=A3(e.location); return dict(ball=tuple(R@A3([-.2,-.9,.5])+L_),tail=tuple(R@A3([2.3,-.6,.0])+L_),belt=tuple(R@A3([.6,-.9,.2])+L_))
if MD=='wall':
    keyl((0,-.4,0),1.25,.92); xs=np.arange(-9.6,9.7,1.62); ec=clay('ec',(.93,.36,.28),.24,.75,.10,3,.04); nm=clay('nuc','purple',.25,.7); P_=A3([(x+.81*(j%2)*0,.10+1.55*j,0) for j in range(3) for x in xs]); v,f=ball(30,18,1); v=A3(v); v=np.sign(v)*np.abs(v)**.72; v/=np.abs(v).max(0); EC=Batch('ec',v*A3([.745,.80,.17]),f,len(P_),ec); NC=Batch('nc',A3(ball(20,12,1)[0])*A3([.27,.30,.12]),ball(20,12)[1],len(P_),nm)
    im=clay('inti',(.90,.46,.36),.42,.35,.5,3,.07,col2=(.96,.60,.48),cs=1.6); rbox((20,4.4,2.75),im,.05,(0,2.25,-1.62)); mm=clay('mus','mus',.34,.5,.5,3,.06,stretch=(.35,2.2,2.2),col2=(.76,.16,.12),cs=1.6); rbox((20,4.5,2.6),mm,.05,(0,2.22,-4.42)); x_=np.linspace(-9.8,9.8,160); vtube(np.stack([x_,0*x_-.02,-3.05+.10*np.sin(x_*3.2)],1),.085,clay('lam',(1,.86,.55),.3,.6),160,10); st=clay('str',(1,.84,.74),.4,.4)
    for i in range(26): x0=g.uniform(-9.5,9.5); z0=g.uniform(-2.7,-.45); w_=g.uniform(.7,1.5); vtube([(x0+w_*(k-1.5),-.01-.03*(k%2),z0+g.uniform(-.13,.13)) for k in range(4)],.028,st,30,6)
    n=EV.get('nr',52); RB_=Batch('rb',*disc(24,12,.42),n,clay('rbc',(.74,.010,.010),.22,.7)); RQ=g.random((n,6)); ni=EV.get('ni',9); nf=EV.get('nf',9); LP=Lpas(ni+nf); LQ=g.random((ni+nf,7)); GL=glow((1,.05,.02)); gaps=(xs[:-1]+xs[1:])/2; gaps=gaps[np.abs(gaps)<EV.get('gx',3.1)]; o0=g.permutation(len(gaps)); GX=gaps[o0[np.arange(ni)%len(gaps)]]; TG=[]; k=0
    while len(TG)<ni and k<30000:
        k+=1; i=len(TG); p=A3([GX[i]+g.uniform(-.9,.9),-.40,g.uniform(-2.45,-.85)]); 
        if all(np.linalg.norm(p-q)<(.0 if k>15000 else 0) or np.linalg.norm(p-q)>.88 for q in TG): TG.append(p)
    ni_=len(TG); TG=A3(TG+[away]*(ni-ni_)); ts=EV.get('slip',1.)+np.arange(ni)*EV.get('dt',.22); PA=[spline([(GX[i]-3.0,-.55,1.9+.5*LQ[i,0]),(GX[i]-1.1,-.55,1.15),(GX[i]-.08,-.50,.45),(GX[i],-.48,-.10),tuple(TG[i]*A3([.5,1,1])+A3([GX[i]*.5,0,.25])),tuple(TG[i])],60) for i in range(ni_)]
    def pose(t):
        w=.05*np.sin(t*2.2+P_[:,0]*1.1); sq=np.zeros(len(P_)); X=P_+np.stack([0*w,0*w,w*.35-.10],1); EC.set(np.tile(np.eye(3),(len(P_),1,1)),X); NC.set(np.tile(np.eye(3),(len(P_),1,1)),X+A3([0,-.12,.13])); x=(RQ[:,0]*22+t*EV.get('fl',3.0)*(.8+.4*RQ[:,1]))%22-11; RB_.set(rots(RQ[:,3:5]*6+t*2.2),np.stack([x,.0+2.6*RQ[:,2],1.05+2.7*RQ[:,5]+.1*np.sin(t*2+RQ[:,3]*6)],1))
        XX=np.tile(away,(ni+nf,1)); r=np.full(ni+nf,EV.get('r',.33)); ro=np.stack([LQ[:,0]*0+.3*np.sin(t*1.7+LQ[:,1]*6),LQ[:,2]*.6-.3+.3*np.sin(t*1.3+LQ[:,3]*6)],1); stuck=0
        for i in range(ni_):
            u=(t-ts[i])/1.05; uu=min(1,max(0,u)); uu=uu*uu*(3-2*uu)*.35+uu*.65; q=uu*59; j=min(58,int(q)); XX[i]=PA[i][j]+(PA[i][j+1]-PA[i][j])*(q-j)
            if u<0: XX[i]=PA[i][0]+A3([u*2.4,0,.15*math.sin(t*2+i)])
            else: stuck+=float(min(1,u))/ni
            if u>=1: XX[i]=XX[i]+.02*A3([math.sin(t*3+i),0,math.cos(t*2.6+i)]); ro[i]+=.05*math.sin(t*9+i)
        k=np.arange(nf); x=(LQ[ni:,0]*20+t*2.5*(.8+.4*LQ[ni:,1]))%20-10; XX[ni:]=np.stack([x,-.3+.5*LQ[ni:,4],1.25+2.6*LQ[ni:,5]],1); LP.set(rots(ro),XX,r); GL((0,-.6,-1.5),3.0,.26*float(stuck)*(.75+.25*math.sin(t*6)),.6); view(t); return dict(in_=tuple(TG[0]),mid=(0,-.5,-1.5),gap=(float(GX[0]),-.6,.1),flow=(0,0,2.2))
run(pose)
