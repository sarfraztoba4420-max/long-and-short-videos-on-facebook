# voice, self-made sound effects and self-made music bed for one Short:  audio.py <video>  -> aud/<video>.wav
import json,wave,sys,numpy as np
W2='/tmp/claude-0/s/403302907423/scratchpad/wk3/'; VID=sys.argv[1]; SR=48000; ALL=json.load(open(W2+'timeline.json')); T=ALL['total'][VID]; N=int(SR*T); E=ALL['ev']; S=dict(enumerate(ALL['starts'][VID])); I=json.load(open(W2+f'{VID}/info.json')); SH=[(s['name'],s['t0'],s['dur']) for s in ALL['shots'] if s['video']==VID]; B={n:t for n,t,_ in SH}; DU={n:d for n,_,d in SH}; rng=np.random.default_rng(len(VID)*7+1); pi=np.pi
def w(l,k,j=0): return S[l]+[a for x,a,b in I[l]['words'] if k.lower() in x.lower()][j]
V=np.zeros(N); F=np.zeros((N,2)); M=np.zeros((N,2)); X=lambda d:np.arange(int(d*SR))/SR; nz=lambda d:rng.standard_normal(int(d*SR)); sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def rd(p):
    f=wave.open(p); a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(float)/32768; sr=f.getframerate(); n=len(a); m=int(n*SR/sr); Y=np.fft.rfft(a); Z=np.zeros(m//2+1,complex); Z[:min(len(Y),len(Z))]=Y[:min(len(Y),len(Z))]; return np.fft.irfft(Z,m)*(m/n)
def filt(x,lo=0,hi=0,k=2):
    f=np.fft.rfftfreq(len(x),1/SR); H=np.ones(len(f))
    if hi: H=H/np.sqrt(1+(f/hi)**(2*k))
    if lo: H=H*(f/lo)**k/np.sqrt(1+(f/lo)**(2*k))
    y=np.fft.irfft(np.fft.rfft(x)*H,len(x)); return y
def add(b,s,t,g=1,pan=0):
    i=int(max(0,t)*SR); j=min(N,i+len(s))
    if j<=i: return
    if b.ndim==1: b[i:j]+=s[:j-i]*g
    elif s.ndim==2: b[i:j]+=s[:j-i]*g
    else: b[i:j,0]+=s[:j-i]*g*(1-max(0,pan)); b[i:j,1]+=s[:j-i]*g*(1+min(0,pan))
def sfx(s,t,g=1,pan=0): add(F,s,t,g,pan)
for k,s in S.items(): add(V,rd(W2+f'{VID}/l{k}.wav'),s)
V=filt(V,70,0,2); V/=np.abs(V).max()/.85
# ---- effects, all synthesised here
def whoosh(d=.7,up=True): u=np.linspace(0,1,int(d*SR)); a,b=filt(nz(d),120,700),filt(nz(d),900,6000); m=u if up else 1-u; return (a*(1-m)*1.5+b*m*.9)*np.sin(pi*u)**2*.5
def thump(f=44,g=1): s=X(.26); return np.sin(2*pi*(f*s+1.6*(1-np.exp(-28*s))))*np.exp(-14*s)*g+filt(nz(.26),60,220)*np.exp(-30*s)*.10*g
def boom(d=1.6): s=X(d); return np.sin(2*pi*(34*s+3*(1-np.exp(-14*s))))*np.exp(-2.8*s)+filt(nz(d),30,160)*np.exp(-6*s)*.35
def pop(f=620,d=.09): s=X(d); return np.sin(2*pi*(f*s+f*2.2*s*s))*np.exp(-38*s*.09/d)
def bell(f,d=1.4): s=X(d); return (np.sin(2*pi*f*s)+.4*np.sin(2*pi*f*2.01*s)*np.exp(-3*s)+.15*np.sin(2*pi*f*3.98*s)*np.exp(-8*s))*np.exp(-3.6*s)*np.minimum(1,s*200)
def tick(): s=X(.03); return filt(nz(.03),1500,7000)*np.exp(-170*s)*1.4
def clack(p=1): s=X(.07); return filt(nz(.07),900*p,5200*p)*np.exp(-75*s)*.9+np.sin(2*pi*430*p*s)*np.exp(-60*s)*.6
def crackopen():
    s=X(2.4); a=filt(nz(2.4),1500,9000)*np.exp(-70*s)*1.1+sum(np.sin(2*pi*f*s)*np.exp(-45*s)*.35 for f in(2130,3390,5170)); q=np.maximum(0,s-.05); b=filt(nz(2.4),2600,13000)*np.exp(-4.6*q)*(1-np.exp(-90*q))*.55; c=(rng.random(len(s))<60/SR)*rng.random(len(s)); z=X(.012); c=np.convolve(c,np.sin(2*pi*5200*z)*np.exp(-420*z),'same')*np.exp(-1.0*q)*.8; return a+b+c
def fizz(d,rate=70): s=X(d); c=(rng.random(len(s))<rate/SR)*rng.random(len(s)); z=X(.01); return np.convolve(c,np.sin(2*pi*5600*z)*np.exp(-450*z),'same')+filt(nz(d),4000,12000)*.02
def beep(f=1046,n=4,on=.075,off=.055): 
    o=[]; s=X(on); b=(np.sin(2*pi*f*s)+.35*np.sin(2*pi*2*f*s)+.2*np.sin(2*pi*3*f*s))*np.minimum(1,np.minimum(s,on-s)*400)
    for _ in range(n): o+=[b,np.zeros(int(off*SR))]
    return np.concatenate(o)*.5
def riser(d,f0=110,f1=300): r=X(d); u=r/d; return filt(nz(d),300,3000)*u**3*.55+np.sin(2*pi*(f0*r+(f1-f0)*r*r/(2*d)))*u**3*.16
def power(d=.8,f0=340,f1=38): s=X(d); u=s/d; f=f0*(f1/f0)**u; return (np.sin(2*pi*np.cumsum(f)/SR)+.4*np.sin(4*pi*np.cumsum(f)/SR))*(1-u)**.7*.7
def switch(): s=X(.12); return filt(nz(.12),700,6000)*(np.exp(-260*s)+.8*np.where(s>.028,np.exp(-260*np.abs(s-.028)),0))*1.6
def step(): s=X(.14); return filt(nz(.14),70,420)*np.exp(-34*s)*1.8+filt(nz(.14),1400,5200)*np.exp(-48*s)*.30
def squish(): s=X(.26); u=s/.26; return filt(nz(.26),180,1000)*np.sin(pi*u)**2*.9+np.sin(2*pi*(150*s-120*s*s))*np.sin(pi*u)*.25
def carpass(d=1.5,f=130): s=X(d); u=(s-d/2)/(d*.16); a=1/(1+u*u); fr=f*(1.10-.20*sm(s,d*.42,d*.58)); return (filt(nz(d),150,1500)*.7+filt(nz(d),1200,5000)*.35*a+.35*np.sin(2*pi*np.cumsum(fr)/SR)+.2*np.sin(4*pi*np.cumsum(fr)/SR))*a
def horn(d=.75): s=X(d); fr=1.03-.09*sm(s,.25,.6); return sum(np.sign(np.sin(2*pi*np.cumsum(f*fr)/SR))*.25 for f in(372,468))*np.minimum(1,s*40)*np.minimum(1,(d-s)*6)
def rumble(d): s=X(d); return (np.sign(np.sin(2*pi*62*s))*.35+filt(nz(d),50,500)*.6)*(.55+.45*np.sin(2*pi*31*s))*np.sin(pi*s/d)**.5
def chirp(): d=.09; s=X(d); f=rng.uniform(3200,4800); return np.sin(2*pi*(f*s+rng.uniform(-9000,14000)*s*s))*np.sin(pi*s/d)**2
def scan(d=.9): s=X(d); u=s/d; return (np.sin(2*pi*(500*s+900*s*s/d))*.18+filt(nz(d),1500,7000)*.18)*np.sin(pi*u)**1.3
def verb(x,d=1.6,wet=.25,lo=250,hi=5000):
    n=int(d*SR); s=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); L=2**int(np.ceil(np.log2(len(x)+n)))
    for c in(0,1): h=filt(rng.standard_normal(n),lo,hi)*np.exp(-5.2*s/d); h/=np.sqrt((h**2).sum()); a=x if x.ndim==1 else x[:,c]; o[:,c]=np.fft.irfft(np.fft.rfft(a,L)*np.fft.rfft(h,L),L)[:len(x)+n]*wet
    return o
# ---- extra sounds for the 'how doctors fix it' week
def inflate(d=.8): s=X(d); u=s/d; return (filt(nz(d),500,5200)*.55*np.sin(pi*np.minimum(1,u*1.05))**.7*(.4+.6*u)+np.sin(2*pi*(70*s+110*s*s/d))*.5*u)*np.minimum(1,(d-s)*30)
def suction(d=1.2): s=X(d); u=s/d; return (filt(nz(d),250,2200)*(.6+.4*np.sin(2*pi*(17*s+9*s*s)))+filt(nz(d),1800,7000)*.25*u)*np.sin(pi*np.minimum(1,u*1.02))**.6*(.35+.65*u)*.9
def slurp(): s=X(.34); u=s/.34; return filt(nz(.34),300,2600)*np.sin(pi*u)**1.5*.9+np.sin(2*pi*(180*s+900*s*s))*np.sin(pi*u)*.35
def ting(f=2400,g=1): s=X(.9); return sum(np.sin(2*pi*f*r*s)*np.exp(-(9+6*i)*s)*q for i,(r,q) in enumerate(((1,.5),(1.52,.35),(2.17,.25),(2.93,.15))))*np.minimum(1,s*900)*g
def zap(d=.32): s=X(d); return (filt(nz(d),1800,9000)*(rng.random(len(s))<.25)*2.2+np.sin(2*pi*(2600*s-3200*s*s))*.35)*np.exp(-11*s)+np.sin(2*pi*70*s)*np.exp(-16*s)*.5
def flat(d,f=932): s=X(d); return (np.sin(2*pi*f*s)+.25*np.sin(4*pi*f*s))*np.minimum(1,np.minimum(s*60,(d-s)*40))*.22
def shimmer(root=72,steps=(0,4,7,12,16),gap=.055,g=.12,t0=0.):      # bright little run upwards
    for i,k in enumerate(steps): sfx(bell(n2(root+k),1.1),t0+i*gap,g,(-.35,.35)[i%2])
def fol(t0,tap): sfx(pop(520,.12),t0,.5); sfx(whoosh(.35),t0-.2,.35); sfx(clack(1.5),t0+tap,.75); shimmer(76,(0,4,7,12),.05,.13,t0+tap+.02)
# ---- music: pad, pluck, bass, light drums; each Short has its own key, tempo and pattern
def pad(fs,d,bright=.25):
    s=X(d); e=np.minimum(1,s/.6)*np.minimum(1,(d-s)/.6); o=np.zeros((len(s),2))
    for i,f in enumerate(fs):
        for c,dt in((0,-.0021),(1,.0021)): p=2*pi*f*(1+dt)*s+i*1.7; o[:,c]+=np.sin(p)+.38*np.sin(2*p+.4)+bright*np.sin(3*p)+bright*.5*np.sin(4*p+1)
    return o*(e*(1+.10*np.sin(2*pi*.23*s)))[:,None]
def pluck(f,d=.5,b=.35,dec=7): s=X(d); return sum(b**(k-1)*np.sin(2*pi*f*k*s)*np.exp(-(dec+3.0*k)*s) for k in range(1,6))*np.minimum(1,s*500)
def bass(f,d=.3): s=X(d); return np.tanh(1.6*(np.sin(2*pi*f*s)+.25*np.sin(4*pi*f*s)))*np.exp(-5*s)*np.minimum(1,np.minimum(s*200,(d-s)*60))
def kick(): s=X(.24); return np.sin(2*pi*(46*s+2.6*(1-np.exp(-34*s))))*np.exp(-14*s)
def hat(d=.045): s=X(d); return filt(nz(d),6500,0)*np.exp(-s/d*5)*.8
def clap(): s=X(.16); return filt(nz(.16),900,5000)*(np.exp(-90*s)+.7*np.where(s>.012,np.exp(-28*(s-.012)),0))*.8
n2=lambda n:440*2**((n-69)/12)
def ch(root,kind): return [n2(root+i) for i in dict(m=(0,7,12,15),M=(0,7,12,16),m7=(0,7,10,15),M7=(0,7,11,16),s=(0,7,12,14))[kind]]
def bed(bpm,plan,arp,arpg=.07,padg=.042):      # plan: list of (start time, chords, dict(kick=,hat=,clap=,bass=,arp=,pad=))
    b=60/bpm; t=0; k=0
    while t<T:
        sec=[p for p in plan if p[0]<=t+.05][-1]; q=[p[0] for p in plan if p[0]>t+.05]; o=sec[2]; c=sec[1][k%len(sec[1])]; d=4*b; add(M,pad(c,min(d+.6,T-t+.6),o.get('br',.2)),t,padg*o.get('pad',1))
        for i in range(8):
            tt=t+i*b/2
            if tt>=T: break
            sc=[p for p in plan if p[0]<=tt+.02][-1]; o=sc[2]; cc=sc[1][k%len(sc[1])]
            if o.get('arp',1): add(M,pluck(cc[arp[i%len(arp)]%4]*2*(2 if arp[i%len(arp)]>3 else 1),.55,o.get('br',.2)+.15),tt,arpg*o.get('arp',1),(-.35,.35)[i%2])
            if o.get('bass') and i in o.get('bp',(0,3,4,6)): add(M,bass(cc[0]/2 if cc[0]>98 else cc[0],.30),tt,.15*o['bass'])
            if o.get('kick') and i in o.get('kp',(0,4)): add(M,kick(),tt,.34*o['kick'])
            if o.get('clap') and i in(2,6): add(M,clap(),tt,.10*o['clap'],.1)
            if o.get('hat') and i%2==1: add(M,hat(),tt,.05*o['hat'],-.2)
        t+=d; k+=1
def beats(f,t0,d,g=.6,echo=1):      # f(t)=beats so far; lub at .24, dub at .56 of each beat, as in the picture
    ts=np.arange(0,d,1/240); p=np.array([f(t) for t in ts])
    for c,q in((.24,1),(.56,.62)):
        for i in np.where(np.diff(np.floor(p-c))>0)[0]: sfx(thump(44 if c<.4 else 52),t0+ts[i],g*q)
def cum(rate,d): v=np.concatenate([[0],np.cumsum([rate(i/240)/240 for i in range(int(d*240)+240)])]); return lambda t:v[int(t*240)]
def cuts(soft=()):
    for n,t,_ in SH[1:]: sfx(whoosh(),t-.42,.85 if n not in soft else .4,rng.choice([-.4,.4]))
exec(open(W2+'a_'+VID+'.py').read())
MG,FG=dict(energy=(.74,.68),sleep=(.85,.56),sit=(.80,.70)).get(VID,(.85,.62))
# ---- mix: music and effects duck under the voice
env=np.clip(np.convolve(np.abs(V),np.ones(SR//8)/(SR//8),'same')*7,0,1); F+=verb(F,1.2,.16)[:N]; M+=verb(M,2.0,.22)[:N]; mix=V[:,None]+M*(1-.50*env)[:,None]*MG+F*(1-.30*env)[:,None]*FG
e=int(.015*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]; mix[:e//3]*=np.linspace(0,1,e//3)[:,None]; mix=np.tanh(mix*1.05)*.9
o=wave.open(W2+f'aud/{VID}.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype(np.int16).tobytes()); o.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); v=env>.5; print(VID,'ok',round(T,2),'voice',r(V[v]).round(1),'music under voice',r((M*(1-.50*env)[:,None]*MG)[v]).round(1),'fx',r((F*(1-.30*env)[:,None]*FG)[v]).round(1))
