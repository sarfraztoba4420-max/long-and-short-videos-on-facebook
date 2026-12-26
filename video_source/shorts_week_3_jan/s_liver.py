# liver cells in their plates beside the blood channels (sinusoids); fat droplets grow inside the cells
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(12)
cyto=mat('cy',(.66,.25,.17),.36,.55,.5,8,bd=.06,col2=(.56,.18,.13),cs=3.2,alpha=.52); nucm=mat('nu',(.33,.10,.36),.32,.6,.3,10,bd=.03); nol=mat('nl',(.16,.03,.18),.4,.4); fat=mat('fat',(1,.80,.30),.16,.95,emit=.22,ec=(1,.62,.10)); rcell=mat('rc',(.62,.01,.02),.24,.7); pink=mat('fr',(1,.12,.58),.28,.7,emit=.9,ec=(1,.05,.45)); wallm=mat('wl',(.90,.55,.50),.35,.5,alpha=.38); bile=mat('bi',(.30,.55,.12),.35,.6,emit=.12,ec=(.4,.9,.1)); mito=mat('mi',(.80,.42,.20),.4,.4)
S=1.62; CEL=[]      # two plates of cells running up the frame with blood channels between
for pl,x0 in enumerate((-2.55,0,2.55)):
    for i in range(-5,6):
        for d in range(2): CEL.append(A3([x0+rnd.uniform(-.06,.06),.2+d*S*1.02,i*S+(S/2 if (pl+d)%2 else 0)+rnd.uniform(-.05,.05)]))
CEL=A3(CEL); NCc=len(CEL)
def hepa(c,seed):      # rounded many-sided cell
    V,F=ball(28,18,1); V=A3(V); V=np.sign(V)*np.abs(V)**.66; n=A3([noise.noise(Vector((p*1.3+seed).tolist())) for p in V])[:,None]; X=V*A3([.93,.86,.80])*(1+.10*n); return mesh('hp',X+c,F,cyto)
[hepa(c,i*1.7) for i,c in enumerate(CEL)]; v,f=ball(18,12,1); NB=Batch('nu',v,f,NCc,nucm); off=A3([[rnd.uniform(-.16,.16),-.18,rnd.uniform(-.14,.14)] for _ in range(NCc)]); n2=Batch('nl',v,f,NCc,nol)
MI=[(i,A3([rnd.uniform(-.62,.62),rnd.uniform(-.55,.05),rnd.uniform(-.55,.55)]),rnd.uniform(0,6.3)) for i in range(NCc) if CEL[i][1]<1 for _ in range(9)]; mb=Batch('mt',A3(ball(10,7,1)[0])*A3([.11,.05,.05]),ball(10,7)[1],len(MI),mito); mb.set(A3([E(0,a,a*.5) for _,_,a in MI]),A3([CEL[i]+o for i,o,_ in MI]))
FD=[]
for i in range(NCc):
    pts=[]; 
    for _ in range(26):
        if len(pts)>=(11 if CEL[i][1]<1 else 5): break
        o=A3([rnd.uniform(-.60,.60),rnd.uniform(-.52,-.05),rnd.uniform(-.52,.52)]); r=rnd.uniform(.10,.27)
        if np.linalg.norm((o-off[i])*A3([1,.4,1]))<r+.26 or any(np.linalg.norm(o-p)<(r+q)*.93 for p,q in pts): continue
        pts.append((o,r))
    FD+=[(i,o,r,rnd.random()) for o,r in pts]
FB=Batch('fat',*ball(18,12,1),len(FD),fat); fi=A3([CEL[i]+o for i,o,_,_ in FD]); fr=A3([r for *_,r,_ in FD]); fq=A3([q for *_,q in FD])
for x in(-1.275,1.275):      # sinusoid lining with its gaps
    t_=Tube('si',60,wallm,20); t_.set([(x+.05*math.sin(z*1.3+x),-.05,z) for z in np.linspace(-10,10,60)],.42)
for x in(-2.55,0,2.55): t_=Tube('bi',60,bile,8); t_.set([(x+.04*math.sin(z*3),.98,z) for z in np.linspace(-10,10,60)],.075)
NR=74; RB=Batch('r',*disc(20,10,.26),NR,rcell); rz=A3([rnd.uniform(-9,9) for _ in range(NR)]); rr=A3([[rnd.uniform(-.13,.13),rnd.uniform(-.13,.13)] for _ in range(NR)]); ra=A3([[rnd.uniform(0,6.3),rnd.uniform(0,6.3)] for _ in range(NR)]); NP=90; PB=Batch('f',*ball(10,7,.062),NP,pink); pz=A3([rnd.uniform(-8,8) for _ in range(NP)]); pq=A3([rnd.random() for _ in range(NP)]); pa=A3([rnd.uniform(0,6.3) for _ in range(NP)])
light((-6,-9,8),950,4,(1,.95,.9)); light((7,-7,-3),420,5,(1,.80,.65)); light((2,-4,-9),260,4,(1,.8,.7),(0,0,-4)); light((3,8,5),900,4,(.5,.65,1)); BG.inputs['Color'].default_value=(.030,.008,.006,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.3; sc.cycles.transparent_max_bounces=7
def pose(t):
    u=t/T; g=sm(t,.25,T-.05); k=np.clip((g*1.25-fq*.55)/.70,0,1)**.7; pulse=1+.05*np.sin(t*6+fq*20); FB.set(np.eye(3)[None]*(np.maximum(1e-4,fr*k*pulse*1.18))[:,None,None],fi)
    NB.set(np.repeat((np.eye(3)*.235)[None],NCc,0),CEL+off*(1+.5*g)); n2.set(np.repeat((np.eye(3)*.075)[None],NCc,0),CEL+off*(1+.5*g)+A3([.05,-.19,.05]))
    z=(rz+t*2.6+10)%20-10; sd=np.where(np.arange(NR)%2,1.275,-1.275); RB.set(A3([E(ra[j,0]+z[j],ra[j,1]+t,0) for j in range(NR)]),np.stack([sd+rr[:,0]+.05*np.sin(z*1.3+sd),-.05+rr[:,1],z],-1))
    zz=(pz+t*1.7+10)%20-10; s2=np.where(np.arange(NP)%2,1.275,-1.275); into=np.clip((t*.55-pq*1.2)/.35,0,1); dx=np.where(pq*7%1<.5,1,-1)*into*.95; PB.set(np.eye(3)[None]*np.where(into>.98,1e-4,1.)[:,None,None],np.stack([s2+.2*np.cos(pa)*(1-into)+dx,-.22-.2*np.sin(pa)*(1-into)*.5-.25*into,zz],-1))
    P(fat)['Emission Strength'].default_value=.18+.45*sm(t,EV['fat']-.25,EV['fat']+.1); a=math.radians(-18+30*u); r=15.0-5.6*sm(u); aim((r*math.sin(a),-r*math.cos(a),.9-.5*u),(.0,.1,.25)); return dict(fat=fi[int(np.argmin(np.linalg.norm(fi-A3([0,-.3,.6]),axis=1)))],cell=(0,-.6,0),blood=(-1.275,-.4,1.6))
run(pose)
