# au.py <video> : voice + self-made sound effects + self-made music for the new style, all from timeline.json -> aud/<video>.wav
import sys; VID=sys.argv[1]
_s=open('/tmp/claude-0/s/403302907423/scratchpad/wk3/audio.py').read().replace('scratchpad/wk3/','scratchpad/wk4/').replace("E=ALL['ev']; ",''); i=_s.index("exec(open(W2+'a_'"); HEAD,TAIL=_s[:i],_s[i:].split('\n',1)[1]
exec(HEAD)
def bub(d=.9): return sum((lambda a,k:np.pad(a,(k,int(d*SR)-k-len(a))) if k+len(a)<int(d*SR) else np.zeros(int(d*SR)))(pop(rng.uniform(380,980),rng.uniform(.05,.10))*rng.uniform(.3,.8),int(rng.uniform(0,d-.12)*SR)) for _ in range(11))
def fire(d=1.2): s=X(d); u=s/d; return (filt(nz(d),120,1500)*.8+filt(nz(d),1500,6000)*(rng.random(len(s))<.02)*3)*np.sin(pi*np.minimum(1,u*1.3))**.7
def buzz(d=.34): s=X(d); return np.tanh(3*np.sin(2*pi*128*s)+1.2*np.sin(2*pi*131*s))*np.minimum(1,np.minimum(s*90,(d-s)*50))*.45
def breathe(d=1.25): s=X(d); u=s/d; return filt(nz(d),350,3800)*np.sin(pi*u**.6)**1.3*.9
def zipp(d=.28): s=X(d); u=s/d; return filt(nz(d),1500+0*1,9000)*u**.5*(1-u)**.3*1.2+np.sin(2*pi*(700*s+3800*s*s))*.18*np.sin(pi*u)
def crk(): return crackopen()[:int(.5*SR)]*np.linspace(1,0,int(.5*SR))**.5
for f in ALL['fx'][VID]:
    k,t,g=f['s'],f['t'],f['g']; pan=float(rng.uniform(-.3,.3))
    if k=='fol': sfx(pop(520,.12),t-.12,.5); sfx(whoosh(.4),t-.38,.6); sfx(clack(.7),t,1.); sfx(boom(),t,.55); shimmer(76,(0,4,7,12,16,19),.05,.16,t+.03); [sfx(pop(rng.uniform(500,1200),.05),t+.05+j*.05,.16,rng.uniform(-.6,.6)) for j in range(12)]
    elif k=='shim': shimmer(74,(0,4,7,12,16),.05,.13*g,t)
    elif k=='ticks': [sfx(pop(rng.uniform(500,1100),.05) if j%2 else tick(),t+j*f['d']+rng.uniform(0,.03),.34*g,rng.uniform(-.5,.5)) for j in range(f['n'])]
    elif k=='beats': [(sfx(thump(44),t+j/f['r'],g),sfx(thump(52),t+j/f['r']+.18,g*.6)) for j in range(int(f['d']*f['r']))]
    elif k=='beep': sfx(beep(1046,2,.09,.07),t,g*.5)
    elif k=='heartgap': sfx(filt(nz(1.4),30,120)*np.sin(pi*np.linspace(0,1,int(1.4*SR)))*.6,t,g)
    else: sfx(dict(slurp=slurp,riser=lambda:riser(1.1,100,480),boom=boom,squish=squish,pop=lambda:pop(rng.uniform(520,760),.10),bub=bub,whoosh=lambda:whoosh(.6),power=lambda:power(.8),rumble=lambda:rumble(1.4),bell=lambda:bell(988),clack=clack,zip=zipp,crack=crk,flat=lambda:flat(.9),ting=ting,step=step,fire=fire,zap=zap,buzz=buzz,breath=breathe,thump=thump,tick_=tick)[k](),t,g*(1.6 if k=='tick_' else 1),0 if k in('boom','riser','thump','power') else pan)
KIND=['cut','zoom','cut','whipL','cut','zoom','whipU','cut','whipR']      # same order as the picture cuts in v.py
for i,(n,t,d) in enumerate(SH):
    if i: sfx(whoosh(),t-.42,.75 if KIND[i%9]!='cut' else .26,(-.4,.4)[i%2])
KEY=dict(sock=(45,100,'m'),stand=(50,108,'m'),cut=(43,116,'m'),vein=(48,104,'M'),skip=(47,112,'m'),fat=(45,102,'m'),sugar=(50,98,'m'),key=(45,106,'m'),lpa=(47,102,'m'),stk=(43,112,'m'),cig=(45,104,'m'),slp=(48,96,'m'),nrg=(50,116,'m'),sit=(43,108,'m'),sod=(47,110,'m'),stn=(44,110,'m'),clo=(49,114,'m'),hol=(46,104,'m'),val=(42,108,'m'),pac=(48,112,'m'))[VID]; r0,bpm,md=KEY; c_=lambda n,k:ch(r0+n if r0+n<53 else r0+n-12,k)
prog=[[c_(0,'m7'),c_(8,'M7'),c_(3,'M'),c_(10,'M')],[c_(8,'M7'),c_(10,'M'),c_(0,'m7'),c_(3,'M')],[c_(5,'m7'),c_(8,'M7'),c_(0,'m7'),c_(10,'M')]] if md=='m' else [[c_(0,'M7'),c_(9,'m7'),c_(5,'M7'),c_(7,'M')],[c_(5,'M7'),c_(7,'M'),c_(9,'m7'),c_(0,'M')],[c_(9,'m7'),c_(5,'M7'),c_(0,'M'),c_(7,'M')]]
low=[c_(0,'m'),c_(8,'M7')] if md=='m' else [c_(9,'m7'),c_(5,'M7')]
full=[dict(kick=1,hat=1,clap=.8,bass=1,arp=1,pad=.8,kp=(0,3,4),br=.3),dict(kick=.95,hat=.8,clap=.7,bass=1,arp=.8,pad=.9,kp=(0,4),br=.24),dict(kick=1,hat=1.1,clap=.8,bass=.9,arp=1.1,pad=.7,kp=(0,3,6),br=.34)]
plan=[]
for j,(t,k) in enumerate(ALL['mus'][VID]): plan.append((max(0,t),prog[j%3] if k=='full' else low,full[j%3] if k=='full' else dict(pad=1.25,arp=.55,hat=.55,kick=.5 if k=='hook' else .35,bass=.5,kp=(0,),br=.22)))
bed(bpm,plan,[[0,2,1,3,2,4,3,1],[0,1,2,3,4,3,2,1],[0,3,1,2,4,2,3,1]][len(VID)%3])
if VID in('fat','sugar'): _d=np.ones(N); M*=.92
if VID=='skip':      # the music itself skips when the heart pauses
    tt=np.arange(N)/SR; a,b=S[4]+.1,w(5,'punch')-.03; M*=(1-.80*sm(tt,a,a+.25)*(1-sm(tt,b-.02,b+.02)))[:,None]
exec(TAIL)
