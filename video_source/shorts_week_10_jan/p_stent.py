# poses for the stent Short. shots a1 a5 a6 a7 a8 a9 a11 a12
RF=1.93; op=lambda x:(lambda z:np.clip(np.asarray(x,float)*1.22-.22*(1-np.minimum(1,np.abs(np.asarray(z,float))/SHL)**2),0,1)*(np.abs(np.asarray(z,float))<=SHL+1.5))      # the ends open first
stR=lambda ez:np.where(np.abs(zs)<=SHL+.15,.60+(RF-.60)*ez(zs),.12)      # stent radius along the artery
sparse=lambda z:np.where(z<-3,np.where(cr<.42,1,0),1.)
QS=flow(lambda t:.055*(.5+1.0*pulse(t))); 
if SHOT in('a1',): hide(WI,WT_,RINGS,LINKS,BA,SH,MK)
if SHOT=='a5': hide(RINGS,LINKS,BA,SH,MK)
if SHOT in('a9','a11','a12'): hide(WI,WT_,BA,SH,MK)
if SHOT=='a9':
    ND=620; DR=Batch('drug',*ball(8,6,.046),ND,medm); di=rg.integers(1,NR-1,ND); dk=np.where(rg.random(ND)<.35,rg.choice([0,1,2,3,K-1,K-2,K-3,K-4],ND),rg.integers(0,K//2+3,ND)); dph=rg.random(ND); dl=rg.uniform(.25,1.0,ND); jz=rg.normal(0,.10,(ND,2)); DT,DZ=RT_[di,dk],RZ[di,dk]
if SHOT=='a11':
    NP=520; pv,pf=ball(16,11,1); pv=A3([A3(v)*(1+.42*noise.noise(Vector(v)*2.2)) for v in pv]); PLT=Batch('plt',pv*.17,pf,NP,pltm); pz=np.clip(rg.normal(.2,1.35,NP),-3.4,3.4); pt_=rg.uniform(-.25,np.pi+.25,NP); pd=rg.random(NP)*np.exp(-(pz/2.0)**2); order=pd*.75+rg.random(NP)*.25; ps=rg.uniform(.7,1.25,NP); cl=rg.random(NP); NQ=170; CR_=Batch('stuck',*disc(18,8,.27),NQ,mat('stuckm',(.30,.004,.010),.3,.5)); qz=np.clip(rg.normal(.2,1.05,NQ),-2.6,2.6); qt=rg.uniform(-.1,np.pi+.1,NQ); qd=rg.random(NQ)*.9; qe=rg.uniform(0,6.28,(NQ,3))
wall()
def pose(t):
    u=t/T; b=pulse(t)
    if SHOT=='a1':
        blood(QS(t),t,sparse); k=sm(t,0,1.0); shot(-13,9,1.0,0,17.5-2.0*k,13.6,u,-.1); return dict(gap=(-.45,-.2,0),plq=(1.2,-.2,.3),plq2=(-1.6,-.2,0),top=(0,0,4.5))
    if SHOT=='a5':
        c=EV['cross']; tip=float(np.interp(t,[0,EV['wire']-.1,c-.35,c+.15,c+.75,T],[11.0,7.0,3.6,2.0,-3.2,-8.5])); wire(tip,1.,2.2*math.sin(t*5.5)*np.exp(-((tip-2)/3.)**2)+.4); blood(QS(t),t,sparse); shot(10,-12,2.0,.2,15.6,13.6,sm(u),-.1); return dict(tip=(float(CX(tip)),.1,tip),gap=(-.45,-.2,0),mid=(0,0,3.2))
    if SHOT=='a6':
        z0=op(0); m=EV['mesh']; dz=float(np.interp(t,[0,.25,EV['bal'],m,T-.35,T],[12.5,11,6.8,3.4,0,0])); wire(-13.5); stent(z0,1.,dz); balloon(z0,1.,dz); blood(QS(t)*.7,t,lambda z:sparse(z)*np.where(np.abs(z-dz)<6.2,.0+(cr<.35),1)); s=sm(t,m-.3,T); shot(-12,8,2.6,.2,15.6-.8*s,14.0,sm(u),-.1); return dict(bal=(float(CX(dz+6)),0,dz+6.1),mesh=(float(CX(dz)),-.4,dz+2.0),gap=(-.45,-.2,0))
    if SHOT=='a7':
        x=.10*sm(t,.12,.45)+.62*sm(t,EV['inf']+.15,EV['aside']+.1)+.28*sm(t,EV['aside'],EV['lock']+.25); ez=op(x); c=1.; wall(stR(ez),float(-.47*(1-sm(x,.0,.7))),sm(x,.35,1)); wire(-13.5,1-sm(x,.1,.8)); stent(ez,c); balloon(ez,c,0.); blood(QS(t)*.25,t,lambda z:sparse(z)*(np.abs(z)>6.3)); k=EV['lock']; z=-.10*math.exp(-((t-k)/.10)**2); shot(8,-14,.2,0,15.8+z*4,14.6,sm(u),0); return dict(plq=(1.75,-.2,.2),plq2=(-1.8,-.2,.2),mesh=(0,-1.9,1.5),mid=(0,0,0))
    if SHOT in('a8','a12'):
        o=EV.get('out',-9); f=1-sm(t,.0,.42); wall(stR(op(1)),0.,1.); stent(op(1),1.)
        if SHOT=='a8': dz=float(np.interp(t,[0,.40,EV['stay']+.1],[0,.6,17.5])); ezb=op(f); wire(-13.5+30*sm(t,.45,EV['stay']+.2),0.); balloon(lambda z:np.asarray(ezb(z))*1.0,0.,dz,1. if dz<16 else 0)
        r=EV.get('rush',0) if SHOT=='a8' else -1; q=flow(FLW)(t); g=sm(t,r-.35,r+.35) if SHOT=='a8' else 1; blood(q,t,lambda z:np.where(np.abs(z)<6.5,g+(1-g)*(cr<.25),1.)); 
        if SHOT=='a8': shot(-10,14,0,.4,14.4,16.0,sm(u),0)
        else: shot(16,-6,.4,0,14.2,17.2,sm(u),0)
        return dict(mesh=(0,-1.9,1.5),mid=(0,0,0),out=(0,0,6))
    if SHOT=='a9':
        wall(stR(op(1)),0.,1.); stent(op(1),1.); m=EV['med']; g=sm(t,.15,m); f=(dph+t*.42)%1; bk=np.sin(DT)>.22; sd=~bk; R=np.where(bk,1.90,RF+f*dl*.95); D2=DT+np.where(bk,jz[:,0]*2.6*f,0); X=np.stack([R*np.cos(D2)+np.where(sd,jz[:,0]*f,0),np.where(bk,R*np.sin(D2),-.16-.1*f),DZ+jz[:,1]*f*np.where(bk,4.2,2)],1); front=np.sin(DT)<-.12; k=np.sin(np.pi*np.clip(f*1.02,0,1))**.6*g*np.where(front,0.,1.); DR.set(np.eye(3)[None]*np.maximum(1e-4,k)[:,None,None],X); P(metal)['Emission Color'].default_value=(.25,1,.80,1); P(metal)['Emission Strength'].default_value=.10+.55*g*(.75+.25*math.sin(t*5)); blood(flow(FL2)(t),t,lambda z:(cr<.55)*1.); s=sm(u); a=math.radians(-20+34*s); d=8.6-1.6*s; x=.75*s+.55; aim((x+d*math.sin(a),-d*math.cos(a),.9-.9*s),(x,.5,.25*s),50); return dict(strut=(1.93,0,.55),wall=(2.3,-.15,-.6),mid=(0,1,0))
    if SHOT=='a11':
        wall(stR(op(1)),0.,1.); stent(op(1),1.); g=sm(t,.0,EV['doc']+.1)*1.02; a=np.clip((g-order*.82)/.16,0,1); a=a*a*(3-2*a); lr=lumr(pt_,pz)-.10; R=lr-pd*1.55; X1=np.stack([R*np.cos(pt_),R*np.sin(pt_),pz],1); X0=np.stack([.5*lr*np.cos(pt_*1.3),.5*lr*np.abs(np.sin(pt_)),pz+7.0],1); X=X0*(1-a)[:,None]+X1*a[:,None]; PLT.set(rot(np.stack([cl*6,cl*9,cl],1))*np.maximum(1e-4,ps*np.where(a>.001,1,0))[:,None,None],X); h=np.clip((g-.30-qd*.55)/.14,0,1); R=lumr(qt,qz)-.35-qd*1.3; CR_.set(rot(qe)*np.maximum(1e-4,h)[:,None,None],np.stack([R*np.cos(qt),R*np.sin(qt),qz],1)); q=flow(lambda t:.17*(1-.86*sm(t,.4,EV['doc'])))(t) if False else QC(t); blood(q,t,lambda z:np.where(np.abs(z-.2)<2.2,(cr>g*1.05)*1.,1.)*np.where(z<-2.2,(cr>g*.8)*1.,1.)); shot(-16,10,.6,.2,13.2,10.2,sm(u),0); return dict(clot=(.4,-.2,.2),mid=(0,0,0))
if SHOT=='a8': _r=EV['rush']; FLW=lambda t:.03+.42*sm(t,_r-.45,_r+.15)*(.55+.75*pulse(t))
if SHOT=='a12': FLW=lambda t:.30*(.55+.75*pulse(t))
if SHOT=='a9': FL2=lambda t:.10*(.6+.6*pulse(t))
if SHOT=='a11': _d=EV['doc']; FL3=lambda t:.20*(1-.9*sm(t,.3,_d))*(.6+.6*pulse(t)); QC=flow(FL3)
