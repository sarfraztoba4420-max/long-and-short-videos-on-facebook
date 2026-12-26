# see-through person (HuBMAP atlas): e4 caffeine rides the neck arteries to the brain; e9 half of the caffeine is still in the blood hours later
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); import re; rnd=random.Random(17); K=10.0
src=open(BPD+'organs.py').read(); exec(src[src.index('def load('):src.index('def weld(')]); HEAD=SHOT=='e4'
V,F=max(load('v1.3/models/VH_M_Skin.glb').values(),key=lambda q:len(q[0])); zc=.36 if HEAD else -.10; keep=V[:,2]>zc; F=[f for f in F if all(keep[i] for i in f)]; SKIN=glass('skin',(.10,.50,1),.60,.22,.014); mesh('skin',V*K,F,SKIN)
VS=load('v1.4/models/3d-vh-m-blood-vasculature.glb',(lambda n:bool(re.search('aortic_arch|brachiocephalic|carotid|subclavian|jugular',n))) if HEAD else (lambda n:not re.search('retinal|ciliary|ophthal|opthal|rectal|puden|coronary|marginal|cardiac|circumflex|diagonal|descending_artery|sinus',n)))
art=mat('art',(.75,.02,.03),.3,.5,emit=.45,ec=(1,.05,.04)); vei=mat('vei',(.05,.10,.45),.3,.5,emit=.22,ec=(.1,.25,1)); 
def join(it,m,name):
    VV=[];FF=[];k=0
    for v,f in it: VV.append(v*K); FF+=[tuple(i+k for i in g) for g in f]; k+=len(v)
    return mesh(name,np.concatenate(VV),FF,m)
isA=lambda n:bool(re.search('arter|aort|carot|trunk',n)) and not re.search('pulmonary',n); isV=lambda n:bool(re.search('vein|cava',n)) and not re.search('pulmonary',n)
join([q for n,q in VS.items() if isA(n)],art,'arteries'); QV=[q for n,q in VS.items() if isV(n)]; QV and join(QV,vei,'veins')
B=load('v2.0/models/3d-vh-m-allen-brain.glb',lambda n:'gyr' in n or 'cereb' in n or 'pons' in n or 'lobule' in n or 'cune' in n or 'pole' in n or 'operc' in n or 'medulla' in n); bmt=mat('brain',(.86,.50,.46),.36,.6,emit=.05,ec=(.45,1,.10),alpha=.62 if HEAD else 1); join(B.values(),bmt,'brain'); BV=np.concatenate([v for v,_ in B.values()])*K
em=mat('eye',(.95,.95,.95),.15,.9,emit=.4); ec_=A3([.0365,-.083,.810])*K; irm=mat('iris',(.05,.15,.30),.2,.8,emit=.3)
for s in(1,-1): mesh('e',A3(ball(20,14,.115)[0])+ec_*A3([s,1,1]),ball(20,14)[1],em); mesh('ir',A3(ball(16,10,.062)[0])*A3([1,.35,1])+ec_*A3([s,1,1])+A3([0,-.10,0]),ball(16,10)[1],irm)
caf=mat('caf',(.55,1,.08),.25,.6,emit=1.6,ec=(.40,1,.03)); M_=lambda P_:A3(P_)*K; mir=lambda P_:A3(P_)*A3([-1,1,1])
if HEAD:      # arteries above the atlas model: internal carotid through the skull base to the circle at the base of the brain, its branches, and the vertebral pair
    CCA=[(.013,-.019,.587),(.020,-.022,.606),(.026,-.025,.624),(.029,-.028,.643),(.030,-.029,.661),(.031,-.030,.683)]; ICA=[(.031,-.030,.683),(.034,-.022,.705),(.034,-.012,.735),(.029,-.007,.765),(.018,-.011,.785),(.010,-.022,.797),(.0095,-.031,.803),(.012,-.024,.812)]; MCA=[(.012,-.024,.812),(.024,-.025,.815),(.035,-.022,.820)]
    MB=[MCA[-1:]+q for q in([(.042,-.024,.835),(.050,-.036,.850),(.052,-.045,.868),(.044,-.044,.885)],[(.043,-.010,.834),(.055,-.004,.848),(.060,.002,.868),(.050,.004,.890)],[(.043,.004,.830),(.058,.020,.842),(.061,.034,.862),(.048,.040,.884)],[(.044,.010,.822),(.060,.026,.826),(.056,.052,.838)])]
    ACA=[(.012,-.024,.812),(.005,-.034,.819),(.0022,-.046,.834),(.0022,-.044,.856),(.0022,-.020,.872),(.0022,.012,.876),(.0022,.036,.866)]; VA=[(.0225,-.008,.600),(.017,.002,.620),(.018,.008,.660),(.019,.012,.710),(.022,.018,.742),(.013,.018,.752),(.006,-.002,.764),(.0005,-.0125,.780)]; BA=[(.0005,-.0125,.780),(.0,-.0145,.794),(.0,-.0135,.807)]; PCA=[BA[-1],(.012,-.009,.812),(.021,.010,.815),(.019,.044,.816),(.012,.070,.828)]; ECA=[(.031,-.030,.683),(.040,-.038,.708),(.054,-.022,.745),(.068,-.018,.785),(.074,-.014,.830)]
    RT=[]
    for sd in(0,1):
        q=mir if sd else A3
        for C,r0,r1 in([(ICA,.030,.021),(MCA,.019,.015),(ACA,.014,.009),(VA,.019,.017),(PCA,.014,.009),(ECA,.020,.009)]+[(m,.013,.007) for m in MB]+([(CCA[1:],.036,.032)] if sd else [])): t_=Tube('a',60,art,12); t_.set(spline(M_(q(C)),60),np.linspace(r0,r1,60))
        base_=CCA+ICA[1:]; RT+=[spline(M_(q(base_+MCA[1:]+m[1:])),140) for m in MB]+[spline(M_(q(base_+ACA[1:])),140),spline(M_(q(VA+BA[1:]+PCA[1:])),140)]
    t_=Tube('b',30,art,12); t_.set(spline(M_(BA),30),.021); NP=300; pr=[rnd.randrange(len(RT)) for _ in range(NP)]; pq=A3([rnd.random() for _ in range(NP)]); jt=A3([[rnd.gauss(0,1) for _ in range(3)] for _ in range(NP)]); PB=Batch('c',*ball(8,6,.024),NP,caf); NG=420; gl=BV[[rnd.randrange(len(BV)) for _ in range(NG)]]; gl=gl*.93+A3([0,0,8.3])*.07; GB=Batch('g',*ball(8,6,.020),NG,caf); gq=A3([rnd.random() for _ in range(NG)]); gd=np.linalg.norm(gl-A3([0,-.2,8.15]),axis=1); gd=gd/gd.max()
else:
    km=mat('kid',(.55,.16,.09),.35,.5,emit=.15,ec=(1,.25,.08)); lvm=mat('liv',(.48,.10,.06),.35,.6,emit=.05,ec=(.5,1,.1)); hm=mat('hrt',(.62,.05,.05),.35,.5,emit=.2,ec=(1,.08,.05)); H=load('v1.3/models/VH_M_Heart.glb',lambda n:'ventricle' in n or 'atrium' in n); HO=join(H.values(),hm,'heart'); hv=np.concatenate([v for v,_ in H.values()])*K; hc=hv.mean(0); kd={}; [kd.update(load(f'v1.3/models/VH_M_Kidney_{s}.glb',lambda n:'capsule' in n)) for s in 'LR']; join(kd.values(),km,'kid'); LO=load('v1.3/models/VH_M_Liver.glb'); join(LO.values(),lvm,'liver'); lc=np.concatenate([v for v,_ in LO.values()]).mean(0)*K
    pool=[(v*K,n) for n,(v,_) in VS.items() if isA(n) or isV(n)]; sz=A3([len(v)**.5*(np.ptp(v,axis=0).max()+.3) for v,_ in pool]); NP=760; seg=[]
    for i in range(NP):
        v,_=pool[rnd.choices(range(len(pool)),sz)[0]]; a=v[rnd.randrange(len(v))]; d=np.linalg.norm(v-a,axis=1); c=np.where((d>.25)&(d<.65))[0]; b=v[c[rnd.randrange(len(c))]] if len(c) else a; m=lambda p:(v[np.argsort(np.linalg.norm(v-p,axis=1))[:14]].mean(0)); seg.append((m(a),m(b)))
    sa,sb=A3([s[0] for s in seg]),A3([s[1] for s in seg]); pq=A3([rnd.random() for _ in range(NP)]); gone=A3([rnd.random() for _ in range(NP)]); PB=Batch('c',*ball(8,6,.040),NP,caf)
light((-6,-10,14),900,5,(1,.93,.88),(0,0,7 if HEAD else 5)); light((7,-6,3),300,5,(.4,.65,1),(0,0,6)); light((0,8,10),700,5,(.3,.55,1),(0,0,7)); BG.inputs['Color'].default_value=(.002,.010,.018,1); sc.cycles.transparent_max_bounces=12
def pose(t):
    u=t/T
    if HEAD:
        fr=np.interp(t,[0,EV['brain'],T],[.16,.88,1.25]); f=fr-pq**1.1*np.interp(t,[0,.9,T],[.20,.75,.95]); X=A3([RT[pr[i]][int(np.clip(f[i],0,1)*139)] for i in range(NP)])+jt*.012; k=np.where((f<=0)|(f>=1),1e-4,1.0)*(1+.25*np.sin(t*12+pq*20)); PB.set(np.eye(3)[None]*k[:,None,None],X)
        g=sm(t,EV['brain']-.1,T-.35); gk=np.clip((g*1.25-gd)/.25,0,1)*(.65+.35*np.sin(t*9+gq*30)); GB.set(np.eye(3)[None]*np.maximum(1e-4,gk)[:,None,None],gl); P(bmt)['Emission Strength'].default_value=.03+.17*g*(1+.3*math.sin(t*13)); e=sm(t,0,1.7); a=math.radians(-34+30*u); r=8.0-.9*e; z=6.75+1.30*e; aim((r*math.sin(a),-r*math.cos(a),z+.2),(0,-.08,z),50); return dict(brain=(0,-.3,8.7),neck=(.31,-.30,6.7),mid=(0,0,8.2))
    p=wave(t*1.2); f=(t*.75+pq)%1; X=sa*(1-f)[:,None]+sb*f[:,None]; g=np.interp(t,[0,.55,EV['nine']],[0,0,.5]); k=np.sin(np.pi*f)**.5*np.clip((gone-g)/.03,0,1); PB.set(np.eye(3)[None]*np.maximum(1e-4,k)[:,None,None],X); setv(HO,hc+(hv-hc)*(1-.07*p)); P(lvm)['Emission Strength'].default_value=.05+.35*sm(t,.5,1.4)*(.8+.2*math.sin(t*6)); a=math.radians(-24+40*u); r=14.9-1.0*sm(u); aim((r*math.sin(a),-r*math.cos(a),6.0),(0,0,5.15),50); return dict(liver=lc,chest=(0,-.8,6.0),head=(0,0,9.1))
run(pose)
