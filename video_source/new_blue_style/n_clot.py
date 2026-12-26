# a clot in a vessel. EV m: free (sits on the wall, breaks loose at 'go', rides away) | jam (the vessel narrows, it gets stuck at 'jam')
MD=EV['m']; EV.setdefault('L',12. if MD=='free' else 7.); _v=open(WD_+'n_vessel.py').read(); exec(_v[:_v.index("if MD in('leak'")]); g=np.random.default_rng(EV.get('seed',4))
class Clot:
    def __init__(s,r=.6,n=70):
        P_=[]; k=0
        while len(P_)<n and k<40000:
            k+=1; p=g.normal(size=3); p=p/np.linalg.norm(p)*g.random()**.4*(r-.12); 
            if all(np.linalg.norm(p-q)>.185 for q in P_): P_.append(p)
        s.P=A3(P_)*A3([1.25,1,.95]); s.r=r; n=len(P_); s.n=n; s.e=g.random((n,2))*6.28; s.c=RB(n,clay('rcl',(.42,.004,.012),.24,.7),.25); v,f=ball(40,26,1); v=A3(v); s.k=mesh('core',v*A3([1.25,1,.95])*(r*.80)*(1+.14*A3([noise.noise(Vector((p*2.3).tolist())) for p in v]))[:,None],f,clay('cor_',(.30,.003,.010),.3,.6)); s.F=[]
        fm=clay('fib',(.98,.80,.30),.30,.6,emit=.25)
        for i in range(26): a=g.normal(size=3); a/=np.linalg.norm(a); b=g.normal(size=3); b-=a*(a@b); b/=np.linalg.norm(b); q=np.linspace(0,g.uniform(1.2,2.6),22); s.F.append((Tube('fb',22,fm,6),(np.cos(q)[:,None]*a+np.sin(q)[:,None]*b)*A3([1.25,1,.95])*(r*1.03+.03*np.sin(q*7+i))[:,None]))
        m=12; s.pt=Plate(m,.13); d=g.normal(size=(m,3)); d/=np.linalg.norm(d,axis=1)[:,None]; s.D=d*A3([1.25,1,.95])*r*1.02; s.pe=g.random((m,2))*6
    def set(s,L,R,sx=(1,1,1),k=1.): M_=R@np.diag(sx)*k; L=A3(L,float); s.c.set(np.einsum('ij,njk->nik',R,rots(s.e))*k,s.P@M_.T+L); s.pt.set(s.D@M_.T+L,s.pe,1.,k); [t.set(c@M_.T+L,.024*k) for t,c in s.F]; s.k.matrix_world=Matrix.Translation(Vector(L.tolist()))@Matrix(M_.tolist()).to_4x4()
GL=glow((1,.05,.02)); n=EV.get('n',90 if MD=='jam' else 130); D=fx(n,.70,1.); R_=RB(n); keyl((0,0,0),1.1,.92)
if MD=='free':
    V=Ves(1.02,.36,nx=220); CT=Clot(EV.get('r',.52)); GO=EV.get('go',99)
    def pose(t):
        a=max(0,t-GO); xc=EV.get('x0',-.2)+(1.5*a*a if a<.7 else .735+2.1*(a-.7)); zc=-.42+.40*sm(a,0,.6); V.set(lambda x,q:1.02+.03*math.sin(t*6.5)); sh=.03*math.sin(t*17)*sm(t,GO-.7,GO)*(a==0); CT.set((xc+sh,-.28,zc+.02*math.sin(t*4)),E(0,-.10*math.sin(t*5)*(a==0)+2.0*a,0.),k=1+.02*math.sin(t*6)); adv=t*2.0; x,Rt=flow(D,adv); d=np.sqrt(((x-xc)/1.02)**2+((D['z']-zc)/.80)**2); z=D['z']+np.where(d<1,np.where(D['z']>=zc,1,-1)*(1-d)*.55,0); z=np.clip(z,-.72,.72); hid=(np.hypot(D['y']+.28,z-zc)<.62)&(np.abs(x-xc)<.75); R_.set(Rt,np.where(hid[:,None],away,np.stack([x,D['y'],z],1))); GL((xc,-.6,zc),1.25,.34*(.6+.4*math.sin(t*6.5)),.8)
        o=EV.get('follow',.85)*(xc-EV.get('x0',-.2)); orb(*[float(smk(t,[(p,b[i]) for p,b in CM])) for i in range(3)],(smk(t,[(p,b[3]) for p,b in CM])+A3([o,0,0])).tolist(),50); return dict(clot=(xc,-.7,zc+.1))
if MD=='jam':
    V=Ves(1.02,.36); JT=EV['jam']; CT=Clot(.66); attrmix(V.M['inn'],'pale',(.55,.42,.55)); rf=lambda x:1.02-.50*ss(x,-1.6,2.3); XJ=.25; J=EV.get('x0',-4.6)
    def pose(t):
        u=min(1,max(0,t/JT)); xc=J+(XJ-J)*(u**.85); a=max(0,t-JT); sh=math.exp(-a*7)*.10*math.sin(a*42) if a>0 else 0; k=sm(a,0,.9); V.set(lambda x,q:rf(x)*(1+.025*math.sin(t*6.5)*(x<XJ))+.10*k*np.exp(-((x+1.6)/1.5)**2)); seta(V.i,'pale',(k*ss(V.X,XJ-.1,XJ+.9)).ravel()); fr=float(rf(xc)); CT.set((xc+sh,-.10,0),E(.6*xc,0,0)@E(0,xc*.9*(u<1)+XJ*.9*(u>=1),0) if False else np.eye(3),(1.0/ max(.8,fr)**.5,min(1,fr/.72),min(1,fr/.72)))
        adv=min(t,JT)*2.4; x0=(D['x0']+adv*D['v']+7)%14-7; up=x0<xc; 
        if a>0: lim=XJ-.95; x=np.where(up,lim-(lim-x0)*(1-.45*sm(a,0,1.4)),x0+a*3.2*D['v'])
        else: x=x0
        f=rf(x); hid=(np.abs(x-xc)<.95)&(a<=0)|(x>6.9)|((~up)&(a>0)&(x<XJ+.9)&(a<.1)); R_.set(flow(D,adv+a*.2)[1],np.where(hid[:,None],away,np.stack([x,D['y']*f,D['z']*f],1))); GL((xc,-.6,0),1.7,.50*k*(.7+.3*math.sin(t*8)),.8); view(t); return dict(clot=(xc,-.7,.1),nar=(1.9,-.4,.6),past=(3.,-.5,0))
run(pose)
