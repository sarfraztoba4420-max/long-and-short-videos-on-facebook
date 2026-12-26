# the wall between the two upper chambers, close up. c8 = new tissue covers the plug, c9 = small hole / hole that needs a patch, c10 = the little flap
for q_ in('base','hcut','dev'): exec(open(f'/tmp/claude-0/s/403302907423/scratchpad/wk3/{q_}.py').read())
S=SHOT; BG.inputs['Color'].default_value=(.006,.022,.046,1); sc.cycles.max_bounces=3; lp=lambda a,b,u:A3(a,float)*(1-u)+A3(b,float)*u; away=A3([0,0,900.]); rng=np.random.default_rng(3)
def orb(az,el,d,tg,l=50): a,e=math.radians(az),math.radians(el); aim((tg[0]+d*math.sin(a)*math.cos(e),tg[1]-d*math.cos(a)*math.cos(e),tg[2]+d*math.sin(e)),tg,l)
skinw=mat('skinw',(.58,.125,.085),.26,.85,.24,4.2,bd=.07,col2=(.72,.24,.17),cs=2.6); deep=mat('deep',(.30,.015,.012),.5,.4,emit=.10,ec=(1,.05,.03)); red_=mat('red_',(.66,.008,.008),.22,.7,emit=.28,ec=(1,.05,.03)); blu_=mat('blu_',(.08,.09,.42),.22,.7,emit=.22,ec=(.10,.16,.95)); capm=mat('cap',(.60,.105,.075),.40,.55,.45,9,bd=.030,col2=(.76,.21,.155),cs=7,stretch=(1.7,1,.75))
nz_=lambda x,z,k=1.,s=0.: noise.noise(Vector((x*k+s,z*k-s,.3+s)))
if S in('c8','c9'):
    [light((-2.6,-4.2,3.0),170,1.6,(1,.94,.87)),light((3.4,-3.4,-1.6),62,2.0,(.72,.84,1)),light((.2,-1.7,2.6),26,.8,(1,.88,.78)),light((0,2.2,.3),60,1.2,(1,.30,.20))]
    na,nr=120,46; ga=np.linspace(0,2*np.pi,na+1); W=Grid('wall',nr+8,na+1,skinw); gr=(np.linspace(0,1,nr)**1.7)[:,None]; un=A3([[nz_(6*r*math.cos(a),6*r*math.sin(a),.55) for a in ga] for r in gr[:,0]])
    def wallset(rh,wob=0.):      # round hole of radius rh with a soft rounded edge, then the wall running outwards
        e=rh*(1+wob*(.16*np.sin(2*ga+.6)+.10*np.sin(3*ga+2))); fr=[(-.055,.23),(-.012,.21),(0,.15),(.0,.08),(.012,.030),(.035,.006),(.070,-.004),(.10,0)]; R0=np.stack([e+a for a,b in fr]); Y0=np.stack([b+0*ga for a,b in fr]); r=e[None]+.10+gr*(4.2-.1); rim=.055*np.exp(-((r-1.05)/.20)**2); y=-rim-.075*un*np.clip((r-.45)/.6,0,1)-.045*np.clip((r-1.05)/.5,0,1); R_=np.vstack([R0,r]); Y=np.vstack([Y0,y]); W.set(np.stack([R_*np.cos(ga),Y,R_*np.sin(ga)],-1)); return e
    BK=mesh('bk',[(-6,2.6,-6),(6,2.6,-6),(6,2.6,6),(-6,2.6,6)],[(0,1,2,3)],deep)
if S=='c8':
    FL_=.46; PC=A3([0,.030,0]); OC=Occl(); RF=frm((0,1,0),(0,0,1))*A3([1,1,FL_]); wallset(.218); OC.set(1,1,RF,PC); nr2,na2=78,264; g2=np.linspace(0,2*np.pi,na2+1); newt=mat('newt',(.74,.255,.19),.24,.9,.10,9,bd=.02,col2=(.84,.38,.30),cs=4,alpha=.90); TS=Grid('ts',nr2,na2+1,newt); TW=Tube('tw',na2+1,mat('twm',(.98,.50,.40),.25,.7,emit=.30,ec=(1,.25,.14)),10)
    gn=A3([nz_(1.5*math.cos(a),1.5*math.sin(a),1.,2)+.5*nz_(4*math.cos(a),4*math.sin(a),1.,5) for a in g2]); rr_,zz_=OC.prof(1,1); nf=int(np.argmin(np.abs(np.arange(len(rr_))-len(rr_)*.70))); nf=nf+int(np.argmax(rr_[nf:])); RN=rr_[nf:][::-1]; ZN=zz_[nf:][::-1]; TWN=(OC.th[0]-OC.th[0][0])[nf:][::-1]; YF=lambda r:PC[1]+FL_*np.interp(r,RN,ZN)      # near face of the plug: height for each distance from the middle
    r0=np.r_[np.linspace(.485,.40,14),np.linspace(.394,.001,64)]; yb=np.where(r0>.385,np.interp(r0,[.385,.40,.415,.435,.46,.475,.485],[YF(.384)-.004,YF(.384)+.004,YF(.384)+.016,-.022,-.010,.000,.014]),np.minimum(YF(np.maximum(r0,.05)),PC[1]-FL_*.395*(r0<.040))); yb=np.convolve(np.pad(yb,2,'edge'),[.1,.2,.4,.2,.1],'valid')-.012
    def grow(g):
        f=np.clip(g*(1+.34*gn*(1-g)**.6),0,1); x=np.linspace(0,1,nr2)[:,None]*f[None]*(nr2-1); j=np.clip(x.astype(int),0,nr2-2); q=x-j; r=r0[j]*(1-q)+r0[j+1]*q; y=yb[j]*(1-q)+yb[j+1]*q
        rel=0
        for sg in(1,-1): tw=np.interp(r,RN,TWN)*sg; k=(g2[None]-tw+np.pi/OC.N)%(2*np.pi/OC.N)-np.pi/OC.N; rel=np.maximum(rel,np.exp(-(k*r/.0085)**2))
        y=y-.0075*rel*np.clip((.388-r)/.03,0,1)*np.clip((r-.05)/.04,0,1); X=np.stack([r*np.cos(g2),y,r*np.sin(g2)],-1); TS.set(X); TW.set(X[-1] if g<.985 else X[-1]*1e-3+away,.0085*(1-.5*g))
if S=='c9':
    NC=150; CB=Batch('c',*disc(14,7,.046),NC,red_); c0=rng.random(NC); ca=rng.random(NC)*2*np.pi; cr=np.sqrt(rng.random(NC)); ce=rng.random((NC,3))*6.28; cw=(rng.random((NC,3))-.5)*4; PT=Lathe('patch',12,mat('patch',(.90,.84,.72),.7,.1,.35,46,bd=.008,col2=(.95,.91,.82),cs=9),64); NS=26; ST=[Tube('st',12,mat('stm',(.04,.10,.42),.3,.6),7) for _ in range(NS)]
    def rot3(e): c,s_,cb,sb=np.cos(e[:,0]),np.sin(e[:,0]),np.cos(e[:,1]),np.sin(e[:,1]); R=np.zeros((len(e),3,3)); R[:,0,0]=cb; R[:,0,2]=sb; R[:,1,0]=s_*sb; R[:,1,1]=c; R[:,1,2]=-s_*cb; R[:,2,0]=-c*sb; R[:,2,1]=s_; R[:,2,2]=c*cb; return R
if S=='c10':      # the wall seen from the side, cut open: right chamber on the left, left chamber on the right
    [light((-3.4,-5.0,3.6),330,2.2,(1,.94,.87)),light((4.0,-4.2,-1.0),130,2.4,(.72,.84,1)),light((1.2,4.0,2.4),240,2.0,(.45,.65,1)),light((.4,-2.4,.4),22,.8,(1,.88,.78))]
    class Slab:      # an outline in x,z pulled back in depth, with a lighter cut face in front
        def __init__(s,n,m,dep=2.6,q=9,fo=.002): s.n,s.q,s.dep,s.fo=n,q,dep,fo; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(q-1) for j in range(n)]; s.o=mesh('sl',[(0,0,0)]*(q*n),F,m); s.c=mesh('slc',[(0,0,0)]*n,[tuple(range(n))],capm,False)
        def set(s,P_): P_=A3(P_,float); y=np.linspace(0,s.dep,s.q); X=np.stack([np.stack([P_[:,0]+.05*np.sin(yy*2.2+P_[:,1]*2),0*P_[:,0]+yy,P_[:,1]+.04*np.sin(yy*1.7)*(1-abs(0))],1) for yy in y]); X[0,:,0]=P_[:,0]; X[0,:,2]=P_[:,1]; setv(s.o,X.reshape(-1,3)); setv(s.c,np.stack([P_[:,0],0*P_[:,0]-s.fo,P_[:,1]],1))
    def outline(C,w,n=46):      # thick line C (points x,z) with half widths w and round ends
        C=spline(np.c_[A3(C,float),np.zeros(len(C))],n)[:,:2]; w=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w); d=np.gradient(C,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; N=np.stack([-d[:,1],d[:,0]],1); a=np.linspace(0,np.pi,11)[1:-1]; e=C[-1]+w[-1]*(np.cos(a)[:,None]*N[-1]+np.sin(a)[:,None]*d[-1]); return np.vstack([C+N*w[:,None],e,(C-N*w[:,None])[::-1]])
    n_=46*2+9; UP=Slab(n_,skinw); LO=Slab(n_,skinw); FL=Slab(n_,mat('flapm',(.74,.27,.20),.26,.85,.18,5,bd=.03,col2=(.84,.42,.32),cs=3),fo=.001); UP.fo=LO.fo=.014; mesh('bkL',[(-9,2.75,-7),(.12,2.75,-7),(.12,2.75,7),(-9,2.75,7)],[(0,1,2,3)],mat('bkL',(.02,.03,.12),.8,0,emit=.55,ec=(.035,.045,.20)),False); mesh('bkR',[(.12,2.75,-7),(9,2.75,-7),(9,2.75,7),(.12,2.75,7)],[(0,1,2,3)],mat('bkR',(.12,.01,.01),.8,0,emit=.55,ec=(.24,.016,.014)),False); NC=120; CB=Batch('cr',*disc(14,7,.050),NC,red_); CB2=Batch('cb',*disc(14,7,.050),NC,blu_); p1=rng.random((NC,6)); p2=rng.random((NC,6)); PASS=Batch('ps',*disc(14,7,.046),12,blu_)
    def rot3(e): c,s_,cb,sb=np.cos(e[:,0]),np.sin(e[:,0]),np.cos(e[:,1]),np.sin(e[:,1]); R=np.zeros((len(e),3,3)); R[:,0,0]=cb; R[:,0,2]=sb; R[:,1,0]=s_*sb; R[:,1,1]=c; R[:,1,2]=-s_*cb; R[:,2,0]=-c*sb; R[:,2,1]=s_; R[:,2,2]=c*cb; return R
def pose(t):
    u=t/T; LB={}
    if S=='c8': g=sm(t,.15,T-.35)*.72+.28*sm(t,1.0,T-.25); grow(max(.03,min(1,g))); orb(-26+40*sm(u),9-13*u,3.15-.75*sm(u),(0,-.03,0)); LB.update(mid=(0,-.25,0),edge=(.42*math.cos(2.4),-.08,.42*math.sin(2.4)))
    if S=='c9':
        a,b=EV['small'],EV['others']; b=b-.10; r=float(np.interp(t,[0,a-.25,a+.20,b,b+.35,T],[.235,.235,.075,.070,.52,.52])); e=wallset(r,sm(t,b,b+.3)); big=sm(t,b,b+.3); on=sm(t,b+.42,b+.80); x=c0+t*.62; k=x-np.floor(x); d=-1.9*k+1.1; spr=np.clip(-d,0,2); rr=cr*(r*.82+.10*spr); X=np.stack([rr*np.cos(ca),d,rr*np.sin(ca)-.55*spr**1.7],1); s_=np.clip(np.minimum(k,1-k)/.16,0,1)*(c0*7%1<np.interp(r,[.05,.24,.52],[.12,.62,1.]))*np.where((d<.12)&(on>.55),0,1); CB.set(rot3(ce+cw*t)*np.maximum(s_,1e-4)[:,None,None],X)
        PT.set([(1e-4 if i==0 else .64*x_,.055+.95*(1-on)*1.4-.030*math.sin(math.pi*min(1,x_*1.0))*0+.018*(1-x_**2)) for i,x_ in enumerate(np.linspace(0,1,9))]+[(.645,.045+.95*(1-on)*1.4),(.640,.030+.95*(1-on)*1.4),(.60,.028+.95*(1-on)*1.4)],frm((0,-1,0),(0,0,1)),(0,0,0) if t>b+.30 else away)
        for i,s1 in enumerate(ST): h=b+.72+i*.020; q=sm(t,h,h+.06); aa=2*np.pi*i/NS+.1; w_=np.linspace(-1,1,12); rq=.625+.095*w_; C=np.stack([rq*math.cos(aa+.0)-0*w_+.03*w_*-math.sin(aa),-.030-.085*(1-w_**2),rq*math.sin(aa)+.03*w_*math.cos(aa)],1); s1.set(C if q>0 else C+away,.0115*max(q,1e-3))
        orb(18-34*sm(u)+5*math.sin(t*1.1),6-7*u,float(np.interp(t,[0,a-.3,a+.35,b,b+.4,T],[3.5,3.2,2.35,2.25,4.0,3.6])),(0,0,-.02)); LB.update(hole=(0,-.02,0),edge=(.60,-.10,.10))
    if S=='c10':
        fl,nv=EV['flap'],EV['never']; o=.055+.30*(sm(t,fl-.10,fl+.45)*(1-sm(t,fl+1.35,fl+1.9)))+.012*math.sin(t*7.5); UP.set(outline([(-.12,3.6),(-.10,2.2),(-.11,1.0),(-.13,.12)],[.26,.25,.24,.19])); LO.set(outline([(.06,-4.2),(.03,-2.6),(.02,-1.7),(.05,-1.12)],[.27,.26,.23,.13])); FL.set(outline([(.05,-1.45),(.10,-.95),(.20+o*.30,-.35),(.21+o*.95,.35),(.21+o*1.55,1.02)],[.075,.07,.062,.055,.045])); 
        def cloud(B,p,x0,x1,dirx,vz):
            z=((p[:,2]+t*vz*(.7+.6*p[:,3]))%1)*5.2-2.6; x=x0+(x1-x0)*p[:,0]+.05*np.sin(t*2+p[:,4]*6); y=-.35+2.2*p[:,1]; s_=np.clip((2.6-np.abs(z))/.5,0,1)*(.8+.4*p[:,5]); B.set(rot3(p[:,3:6]*6.28+t*(p[:,3:6]-.5)*4)*s_[:,None,None],np.stack([x,y,z],1))
        cloud(CB,p1,.85,2.2,1,-.10); cloud(CB2,p2,-2.1,-.62,-1,-.10); k=np.clip((t-fl-.12-np.arange(12)*.085)/.85,0,1); path=spline([(-.75,.35,-1.0),(-.10,.35,-.42),(.115,.35,-.05),(.20,.35,.45),(.42,.35,1.02),(.95,.35,1.35)],100); i=(k*99).astype(int); s_=np.clip(np.minimum(k,1-k)/.12,0,1); PASS.set(rot3(np.arange(36).reshape(12,3)*1.3+t*2)*np.maximum(s_*.9,1e-4)[:,None,None],path[i]+np.stack([0*k,.5*np.sin(np.arange(12)*2.4),0*k],1)); orb(-20+36*sm(u),8-5*u,float(np.interp(sm(u),[0,.45,1],[6.8,5.0,4.7])),(.08,.35,.10)); LB.update(flap=(.30+o,0,.65),tip=(.22+o*1.5,0,1.0),ra=(-1.1,0,1.4),la=(1.15,0,1.6))
    return LB
run(pose)
