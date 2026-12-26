import json,wave,numpy as np
SR=48000; TL=json.load(open('timeline.json')); I=json.load(open('vo/info.json')); st=TL['starts']; T=TL['total']; N=int(SR*T); SH=TL['shots']; B={s['name']:s['start'] for s in SH}; DU={s['name']:s['dur'] for s in SH}; EVT=json.load(open('events.json')); EV=TL['ev']
w=lambda l,k,n=0:st[l]+[a for x,a,b in I[l]['words'] if k.lower() in x.lower()][n]
def rd(p):
    f=wave.open(p); a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(float)/32768; sr=f.getframerate(); return np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a)
V=np.zeros(N);F=np.zeros((N,2));M=np.zeros((N,2)); rng=np.random.default_rng(5)
def add(b,s,t,g=1,pan=0):
    i=int(max(0,t)*SR); j=min(N,i+len(s))
    if j<=i: return
    if b.ndim==1: b[i:j]+=s[:j-i]*g
    else: b[i:j,0]+=s[:j-i]*g*(1-max(0,pan)); b[i:j,1]+=s[:j-i]*g*(1+min(0,pan))
for k,s in st.items(): add(V,rd(f'vo/{k}.wav'),s)
V/=np.abs(V).max()/.85
x=lambda d:np.arange(int(d*SR))/SR
def lp(n,k): c=np.cumsum(np.concatenate([[0],n])); return (c[k:]-c[:-k])/k
def noise(d,k): return lp(rng.standard_normal(int(d*SR)+k),k)[:int(d*SR)]
def whoosh(d=.6,up=True): a,b=noise(d,120),noise(d,14); u=np.linspace(0,1,len(a)); m=u if up else 1-u; return (a*(1-m)*2.2+b*m*.8)*np.sin(np.pi*u)**2
def thump(f=42): s=x(.22); return np.sin(2*np.pi*(f*s+1.6*(1-np.exp(-28*s))))*np.exp(-15*s)
def boom(): s=x(1.6); return np.sin(2*np.pi*(34*s+3*(1-np.exp(-14*s))))*np.exp(-2.8*s)+.15*noise(1.6,200)*np.exp(-6*s)*4
def pop(f=620): s=x(.09); return np.sin(2*np.pi*(f*s+f*2.2*s*s))*np.exp(-38*s)
def bell(f,d=1.4): s=x(d); return (np.sin(2*np.pi*f*s)+.4*np.sin(2*np.pi*f*2.01*s)*np.exp(-3*s))*np.exp(-3.6*s)*np.minimum(1,s*200)
def tk(g=1): s=x(.03); return noise(.03,6)*np.exp(-170*s)*2*g
def ding(): s=x(1.0); return bell(784,1.0)*.8+np.concatenate([np.zeros(int(.09*SR)),bell(1174.7,.91)])[:len(s)]
def wrong(): s=x(.32); return (np.sign(np.sin(2*np.pi*155*s))*.35+np.sin(2*np.pi*147*s))*np.exp(-7*s)*np.minimum(1,s*90)
def beep(f=1040,d=.13): s=x(d); return np.sin(2*np.pi*f*s)*np.minimum(1,np.minimum(s*200,(d-s)*200))
def riser(d): s=x(d); return noise(d,28)*(s/d)**3*1.5+np.sin(2*np.pi*(110*s+90*s*s/d))*(s/d)**3*.10
SEC=[B[n] for n in('w1','f0','n1','body','l1','e1','z1')]
for s in SH[1:]:
    t=s['start']
    if t in SEC: add(F,whoosh(.9),t-.5,1.5); add(F,boom(),t,.45)
    else: add(F,whoosh(.55),t-.32,.55,rng.choice([-.4,.4]))
ALERT={'STAGE 2','STROKE','THE SILENT KILLER','FALSE ALARM','CAN WEAKEN','OVER 180','OVER 120','THE EMERGENCY READING','BURSTS','IGNORE IT'}; GOOD={'NORMAL','GOOD READING','IS NOT FAILURE',"IT'S WORKING",'= 22 MIN A DAY','YOU CAN MOVE IT','NONE IS BEST','LOSE JUST 5%'}
for t,k,s,sz in EVT:
    if s in('CALL 911','CALL','911'): continue
    if s in ALERT: add(F,boom(),t,.55); add(F,wrong(),t,.16)
    elif s in GOOD: add(F,bell(784),t,.17); add(F,bell(1174.7),t+.06,.09)
    elif k=='tag': add(F,pop(760),t,.32,rng.choice([-.3,.3]))
    elif sz>=60: add(F,pop(470),t,.40); add(F,thump(60),t,.22)
    else: add(F,pop(900),t,.20)
# opening: monitor beeps, then the reading lands
tt=.02
while tt<w('h1','148')-.08: add(F,beep(900+260*tt,.045),tt,.15); add(F,tk(),tt,.7); tt+=max(.055,.16-.055*tt)
add(F,boom(),0,.5); add(F,riser(.9),w('h1','148')-.95,.8); add(F,boom(),w('h1','148')-.05,.8); [add(F,beep(1040,.16),w('h1','148')+q,.20) for q in(0,.22)]
for j in range(5): add(F,pop(420+j*60),w('h3','five')+.2+j*.13,.4)
q=w('h4','seconds')+.25
for i in range(3): add(F,bell(660),q+i,.24); [add(F,tk(),q+i+z/4,1.0) for z in range(4)]
add(F,bell(990),q+3.0,.26)
for j in range(6): add(F,pop(420+j*60),w('h6','all')-.1+j*.11,.4)
t=w('h8','call')-.05; add(F,boom(),t,.8); [add(F,beep(960 if i%2 else 760,.16),t+i*.18,.16) for i in range(6)]
# heartbeats locked to the pulse on screen (1.15 beats a second, squeeze at phase .18)
def beats(n,g,hr=1.15,off=.18,t0=0,t1=None):
    d=t1 or DU[n]; k=0
    while True:
        u=(k+off)/hr; k+=1
        if u>d: break
        if u>=t0: add(F,thump(44),B[n]+u,g); add(F,thump(54),B[n]+u+.30,g*.6)
beats('pulse',.85); beats('burst',.9,t0=EV['burst']['at']); beats('osc',.8); beats('thick',.6); beats('heart',.7); beats('body',.6); beats('body2',.6)
# cuff: pump, silence, hiss, blood jets
s=x(EV['slab3']['shut']+.4); add(F,(np.sign(np.sin(2*np.pi*58*s))*.3+noise(len(s)/SR,8)*.8)*(.6+.4*np.sin(2*np.pi*11*s))*np.minimum(1,s*6)*np.minimum(1,(s[-1]-s)*8),B['slab3'],.22)
d=B['burst']+DU['burst']-st['c3']; s=x(d); add(F,noise(d,5)*np.minimum(1,s*4)*np.minimum(1,(d-s)*3),st['c3'],.16); add(F,whoosh(.8),B['burst']+EV['burst']['at']-.3,1.6)
# fixing game: ding each time a mistake is fixed and the number falls
FT=[w('f1','Bare')+.35,w('f2','level')+.1,w('f3','Uncross')+.35,w('f4','Sit')+.35,w('f5','chatting')+.35,w('f6','go')+.35]
[add(F,tk(),B['l10']+.15+z*.075,.8) for z in range(14)]; add(F,whoosh(.4),B['f2']+6.75-.24,.9); add(F,thump(60),B['f2']+6.78,.5)
for j,q in enumerate(FT):
    add(F,ding(),q,.34); [add(F,tk(),q+z*.05,.8) for z in range(8)]
    n=f'f{j+1}'; add(F,wrong(),B[n]+.12,.17)
for k in('coffee','cigar','exercise'): add(F,pop(500),w('f8',k)-.1,.4); add(F,wrong(),w('f8',k)+.02,.10)
for z in range(10): add(F,tk(),w('f8','Sit')+z*.13,.7)
for z in range(2): add(F,beep(1300,.09),w('f8','two')+z*.75,.16)
s=x(1.0); add(F,riser(1.0),w('f9','134')-1.05,.6); add(F,ding(),w('f9','134')-.05,.32)
for z in range(int((w('f9','New')-w('f9','Same')-.5)/.1)): add(F,tk(),w('f9','Same')+.4+z*.1,.6)
# brain, retina, emergency
add(F,whoosh(.5,False),w('d4','burst')-.05,1.3); add(F,riser(1.2),w('d7','silent')-1.25,.7)
for z in range(int(DU['e1']/1.0)): add(F,beep(880,.12),B['e1']+.2+z,.12)
q=st['e3']+.35; [add(F,tk(),q+z*.125,1.0) for z in range(int((B['e3']+DU['e3']-q)/.125))]
q=w('e4','call')-.1; add(F,riser(1.6),q-1.6,.9); add(F,boom(),q,1.0); [add(F,beep(960 if i%2 else 720,.17),q+i*.18,.20) for i in range(8)]
for k in('chest','shortness','back','numbness','change','trouble'): add(F,pop(380),w('e4',k)-.1,.5); add(F,thump(50),w('e4',k)-.1,.5)
for k in('Back','Feet','Arm','5','Then'): add(F,bell(784),w('z1',k)-.05,.20)
for j in range(6): add(F,pop(420+j*60),st['z2']+.25+j*.20,.32)
add(F,pop(300),I['z3']['dur']+st['z3']-.6,.6); add(F,bell(1046.5),I['z3']['dur']+st['z3']-.6,.18)
for j in range(7): add(F,pop(520+j*50),w('l6','week')+j*.09,.25); add(F,tk(),w('l6','22')-.1+j*.10,.8)
# ---------------------------------------------------------------- music: each chapter gets its own mood
def pad(fs,d): s=x(d); e=np.minimum(1,s/.5)*np.minimum(1,(d-s)/.5); return sum(np.sin(2*np.pi*f*s+i)+.35*np.sin(2*np.pi*f*2.003*s)+.15*np.sin(2*np.pi*f*3.01*s) for i,f in enumerate(fs))*e
dark=[[110,164.8,220,261.6],[87.3,174.6,220,261.6],[98,146.8,233.1,293.7],[82.4,164.8,207.7,246.9]]; lite=[[87.3,174.6,261.6,349.2],[98,196,246.9,392],[130.8,196,261.6,329.6],[110,220,261.6,329.6]]; play=[[130.8,196,329.6,392],[110,220,261.6,329.6],[87.3,174.6,261.6,440],[98,196,293.7,392]]
MOOD=[(0,dark,112,'full'),(B['w1'],lite,100,'soft'),(B['f0'],play,116,'full'),(B['n1'],lite,104,'soft'),(B['body'],dark,92,'soft'),(B['l1'],play,112,'full'),(B['e1'],dark,120,'pulse'),(B['z1'],play,116,'full'),(T+1,)]
QUIET=[(w('h4','seconds')+.2,w('h4','seconds')+3.3),(st['c2']+1.0,B['burst']+EV['burst']['at']-.1),(w('d7','silent')-.6,w('d7','silent')+.1),(w('e4','call')-.6,w('e4','call')),(w('f9','134')-.6,w('f9','134')-.05)]
q_=lambda t:any(a<t<b for a,b in QUIET)
for m,(t0,ch,bpm,kind) in enumerate(MOOD[:-1]):
    t1=MOOD[m+1][0]; b=60/bpm; t=t0; k=0
    while t<min(t1,T)-.05:
        c=ch[k%4]; d=b*4; L=min(d+.45,t1-t+.25,T-t); add(M,pad(c,L),t,.040)
        for q in range(8):
            tt=t+q*b/2
            if tt>=min(t1,T)-.05 or q_(tt): continue
            v=[0,2,1,3,2,3,1,2] if (k//4)%2==0 else [3,1,2,0,3,2,1,3]; s=x(.24); f=c[v[q]]*2*(2 if kind=='full' and q%4==3 and k%2 else 1); add(M,(np.sin(2*np.pi*f*s)+.3*np.sin(4*np.pi*f*s))*np.exp(-15*s),tt,.070,(-.3,.3)[q%2])
            if q%2==0 and (kind!='soft' or q%4==0): s=x(.2); add(M,np.sin(2*np.pi*(46*s+2.2*(1-np.exp(-30*s))))*np.exp(-16*s),tt,.30 if kind!='soft' else .22)
            if q%2==1: s=x(.04); add(M,rng.standard_normal(len(s))*np.exp(-120*s),tt,.045 if kind!='soft' else .025)
            if kind=='full' and q in(2,6): s=x(.12); add(M,rng.standard_normal(len(s))*np.exp(-38*s)*.5+np.sin(2*np.pi*190*s)*np.exp(-40*s),tt,.07)
            if kind=='pulse' or kind=='full': s=x(.16); add(M,np.sin(2*np.pi*c[0]*s)*np.exp(-13*s),tt,.11)
        t+=d;k+=1
env=np.clip(np.convolve(np.abs(V),np.ones(SR//8)/(SR//8),'same')*7,0,1)
mix=V[:,None]*1.0+M*(1-.55*env)[:,None]*.66+F*(1-.30*env)[:,None]*.62
e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]; mix=np.tanh(mix*1.05)*.9
o=wave.open('mix_raw.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype(np.int16).tobytes()); o.close()
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); on=env>.5; print('audio ok',T,'voice',round(r(V[on]),1),'music under voice',round(r((M*(1-.55*env)[:,None]*.66)[on]),1),'fx under voice',round(r((F*(1-.30*env)[:,None]*.62)[on]),1),'peak',np.abs(mix).max())
