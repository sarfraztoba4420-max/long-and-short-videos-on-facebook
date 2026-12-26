# liver cells in their plates beside the blood channels (made from wk2/s_liver.py, turned sideways). EV mode: tox = alcohol becomes acetaldehyde, then harmless acetate | fat0..fat1 = how full of fat at the start and the end, k0,k1 = when it changes | scar = pale fibres between the cells
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); rnd=random.Random(12); MD=EV.get('mode','fat'); TOX=MD=='tox'
cyto=mat('cy',(.66,.25,.17),.36,.55,.5,8,bd=.06,col2=(.56,.18,.13),cs=3.2,alpha=.52); nucm=mat('nu',(.33,.10,.36),.32,.6,.3,10,bd=.03); nol=mat('nl',(.16,.03,.18),.4,.4); fat=mat('fat',(1,.80,.30),.16,.95,emit=.22,ec=(1,.62,.10)); rcell=mat('rc',(.62,.01,.02),.24,.7); pink=mat('fr',(1,.12,.58),.28,.7,emit=.9,ec=(1,.05,.45)); wallm=mat('wl',(.90,.55,.50),.35,.5,alpha=.38); bile=mat('bi',(.30,.55,.12),.35,.6,emit=.12,ec=(.4,.9,.1)); mito=mat('mi',(.80,.42,.20),.4,.4)
S=1.62; CEL=[]      # two plates of cells running up the frame with blood channels between
for pl,x0 in enumerate((-2.55,0,2.55)):
    for i in range(-6,7):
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
NR=92; RB=Batch('r',*disc(20,10,.26),NR,rcell); rz=A3([rnd.uniform(-11,11) for _ in range(NR)]); rr=A3([[rnd.uniform(-.13,.13),rnd.uniform(-.13,.13)] for _ in range(NR)]); ra=A3([[rnd.uniform(0,6.3),rnd.uniform(0,6.3)] for _ in range(NR)])
MITO=A3([CEL[i]+o for i,o,_ in MI]); _b,_f=ball(12,8,1); _b=A3(_b)
def mol(at_):      # atoms of a small molecule as one shape
    V=[];F=[]
    for (x,y,z,r_) in at_: F+=[tuple(k+len(V)*len(_b) for k in f) for f in _f]; V.append(_b*r_+A3([x,y,z]))
    return np.concatenate(V),F
if TOX:
    ETH=mat('eth',(.05,.42,1),.20,.8,emit=1.1,ec=(.03,.40,1)); ACE=mat('ace',(1,.05,.02),.25,.7,emit=1.7,ec=(1,.05,.02)); ACT=mat('act',(.75,1,.80),.3,.6,emit=.55,ec=(.45,1,.60)); NM=150
    sv_,sf_=ball(20,14,1); sv_=A3(sv_); sp=A3([[math.sin(1.1*k+.4)*math.cos(2.4*k),math.sin(1.1*k+.4)*math.sin(2.4*k),math.cos(1.1*k+.4)] for k in range(14)]); sp/=np.linalg.norm(sp,axis=1)[:,None]; q_=(sv_@sp.T).max(1); sv_=sv_*(1+.95*np.clip((q_-.86)/.14,0,1)**1.6)[:,None]
    B1=Batch('eth',*mol([(-.085,0,-.02,.060),(0,0,.035,.060),(.088,0,-.015,.054)]),NM,ETH); B2=Batch('ace',sv_*.105,sf_,NM,ACE); B3=Batch('act',*mol([(-.08,0,-.02,.052),(0,0,.03,.052),(.062,.0,.085,.047),(.070,0,-.035,.047)]),NM,ACT)
    fr_=[i for i in range(NCc) if CEL[i][1]<1]; mc=A3([rnd.choice(fr_) for _ in range(NM)]).astype(int); ms=A3([rnd.random() for _ in range(NM)]); m1=A3([CEL[c]+A3([rnd.uniform(-.60,.60),rnd.uniform(-.62,-.30),rnd.uniform(-.55,.55)]) for c in mc]); sd_=np.where(np.abs(CEL[mc][:,0]+1.275)<np.abs(CEL[mc][:,0]-1.275),-1.275,1.275); m0=np.stack([sd_+A3([rnd.uniform(-.2,.2) for _ in range(NM)]),np.full(NM,-.30),m1[:,2]+A3([rnd.uniform(-2.6,-1.2) for _ in range(NM)])],1); mt_=A3([MITO[int(np.argmin(np.linalg.norm(MITO-p,axis=1)))] for p in m1]); mr=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NM)])
    BZ=Batch('boom',_b*.13,_f,NM,mat('flash',(1,.85,.4),.4,0,emit=3.5,ec=(1,.62,.15),alpha=.55))
if MD=='scar':
    scm=mat('scar',(.93,.86,.74),.55,.25,.5,14,bd=.03,emit=.10,ec=(1,.90,.72)); SC=[]
    for k in range(46):
        x0=(-1.275,1.275,-3.8,3.8)[k%4 if k%9 else 0]+rnd.uniform(-.34,.34); y0=rnd.uniform(-.92,-.40); q=Tube('sc',46,scm,8); ph=rnd.uniform(0,6.3); fz=rnd.uniform(.6,1.4); q.set([(x0+.22*math.sin(z*fz+ph)+.09*math.sin(z*2.7+ph*2),y0+.12*math.cos(z*1.3+ph),z) for z in np.linspace(-10,10,46)],rnd.uniform(.035,.085)); SC.append((q,rnd.random()))
    for k in range(26):
        z0=rnd.uniform(-7,7); q=Tube('sc',30,scm,8); ph=rnd.uniform(0,6.3); q.set([(x,-.86+.13*math.sin(x*1.9+ph),z0+.30*math.sin(x*1.2+ph)+.10*x) for x in np.linspace(-3.6,3.6,30)],rnd.uniform(.028,.06)); SC.append((q,rnd.random()))
light((-6,-9,8),950,4,(1,.95,.9)); light((7,-7,-3),420,5,(1,.80,.65)); light((2,-4,-9),260,4,(1,.8,.7),(0,0,-4)); light((3,8,5),900,4,(.5,.65,1)); BG.inputs['Color'].default_value=(.030,.008,.006,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.3; sc.cycles.transparent_max_bounces=7
cell0=fr_[int(np.argmin([np.linalg.norm(CEL[c]-A3([0,.2,.8])) for c in fr_]))] if TOX else 0
def pose(t):
    u=t/T; f0,f1=EV.get('fat0',.0),EV.get('fat1',.0); g=f0+(f1-f0)*sm(t,EV.get('k0',.3),EV.get('k1',T-.3)); k=np.clip((g*1.55-fq*.55)/1.0,0,1)**.7; pulse=1+.05*np.sin(t*6+fq*20); FB.set(np.eye(3)[None]*(np.maximum(1e-4,fr*k*pulse*1.18))[:,None,None],fi)
    dmg=sm(t,EV['damage']-.05,EV['damage']+.35)*(1-.75*sm(t,EV['races'],EV['races']+1.6)) if 'damage' in EV else 0; sh=.030*dmg*np.sin(t*31+np.arange(NCc)*1.7)
    NB.set(np.repeat((np.eye(3)*.235)[None],NCc,0),CEL+off*(1+.5*g)+np.stack([sh,0*sh,sh],1)); n2.set(np.repeat((np.eye(3)*.075)[None],NCc,0),CEL+off*(1+.5*g)+A3([.05,-.19,.05]))
    z=(rz+t*2.6+11)%22-11; sd=np.where(np.arange(NR)%2,1.275,-1.275); RB.set(A3([E(ra[j,0]+z[j],ra[j,1]+t,0) for j in range(NR)]),np.stack([sd+rr[:,0]+.05*np.sin(z*1.3+sd),-.05+rr[:,1],z],-1))
    r=dict(cell=(0,-.6,0),blood=(-1.275,-.4,1.6),fat=fi[int(np.argmin(np.linalg.norm(fi-A3([0,-.3,.6]),axis=1)))])
    if TOX:      # each molecule: rides in from the blood, turns toxic inside the cell, then is broken down in a mitochondrion
        a0,a1,a2=EV.get('t_in',-1),EV['toxic'],EV.get('races',99); en=np.clip((t-a0-ms*1.5)/.9,0,1); en=en*en*(3-2*en); tx=t-(a1-.25+ms*1.1); ok=t-(a2+.10+((ms*7)%1)*2.2); jit=.035*np.stack([np.sin(t*7+mr[:,0]),np.cos(t*6+mr[:,1]),np.sin(t*8+mr[:,2])],1); hit=np.clip((t-EV.get('damage',99))/.5,0,1)*(1-np.clip(ok/.3+1,0,1)); nu_=CEL[mc]+off[mc]+A3([0,-.12,0]); go=.42*hit*(.5+.5*np.sin(t*5+ms*20)); P1=m0*(1-en[:,None])+m1*en[:,None]+jit; P1=P1*(1-go[:,None])+nu_*go[:,None]; kk=np.clip(ok/.45+1,0,1); kk=kk*kk*(3-2*kk); P1=P1*(1-kk[:,None])+(mt_+A3([0,-.10,0]))*kk[:,None]; out=np.clip(ok/1.2,0,1); P3=mt_*(1-out[:,None])+(mt_+A3([0,-.45,.5]))*out[:,None]+jit
        R_=A3([E(mr[i,0]+t*1.3,mr[i,1]+t,mr[i,2]) for i in range(NM)]); s1=np.where(tx<0,1.45,1e-4)*np.clip((t-a0)/.3+ms,0,1); s2=np.where((tx>=0)&(ok<0),np.clip(tx/.22,0,1)*(1.25+.18*np.sin(t*9+ms*30))*(1+.35*dmg),1e-4); s3=np.where(ok>=0,np.clip(ok/.2,0,1)*(1-np.clip((ok-1.1)/.6,0,1))*1.3,1e-4); fl=np.maximum(np.clip(1-np.abs(tx-.08)/.16,0,1),np.clip(1-np.abs(ok-.05)/.16,0,1)*.8); fl=np.where((tx>-.1)|(ok>-.15),fl,0)
        B1.set(R_*np.maximum(1e-4,s1)[:,None,None],P1); B2.set(R_*np.maximum(1e-4,s2)[:,None,None],P1); B3.set(R_*np.maximum(1e-4,s3)[:,None,None],P3); BZ.set(np.eye(3)[None]*np.maximum(1e-4,fl*1.35)[:,None,None],np.where((ok>-.15)[:,None],mt_+A3([0,-.12,0]),P1)); P(cyto)['Emission Color'].default_value=(1,.05,.02,1); P(cyto)['Emission Strength'].default_value=.10*dmg*(1+.4*math.sin(t*9)); P(mito)['Emission Color'].default_value=(1,.62,.20,1); P(mito)['Emission Strength'].default_value=.9*sm(t,a2-.1,a2+.4)
        near=lambda msk,c:(lambda D:tuple(P1[int(np.argmin(D))]))(np.linalg.norm(P1-A3(c),axis=1)+np.where(msk,0,99)); r|=dict(eth=near(tx<-.1,(0,-.4,-.6)) if (tx<-.1).any() else (0,-.6,0),ace=near((tx>.1)&(ok<-.1),(0,-.4,.7)) if ((tx>.1)&(ok<-.1)).any() else (0,-.6,0),act=tuple(P3[int(np.argmin(np.linalg.norm(P3-A3([0,-.4,0]),axis=1)+np.where((ok>.1)&(ok<1.),0,99)))]),nuc=tuple(CEL[cell0]+off[cell0]))
    if MD=='scar':
        q=sm(t,EV['scars']-.35,EV['scars']+.75)
        for b_,s_ in SC: b_.o.scale=(1,1,1); b_.o.hide_render=False
        P(scm)['Emission Strength'].default_value=.05+.75*sm(t,EV['scars']-.1,EV['scars']+.25)*(1-.55*sm(t,EV['scars']+.8,EV['scars']+1.6)); r|=dict(scar=(-1.275,-.9,.9))
    P(fat)['Emission Strength'].default_value=.18+.30*sm(t,EV.get('k0',.3)-.25,EV.get('k0',.3)+.1)
    keys([(a,b,c_,d,tuple(g_),h) for a,b,c_,d,g_,h in EV['cam']],t); return r
run(pose)
