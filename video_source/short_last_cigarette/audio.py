import json,wave,numpy as np
SR=48000; TL=json.load(open('timeline.json')); I=json.load(open('info.json')); D=json.load(open('shots.json')); T=TL['total']; N=int(SR*T); B={n:t for n,t,_ in TL['shots']}; S={int(k):v for k,v in TL['starts'].items()}
w=lambda l,k:S[l]+next(a for x,a,b in I[l]['words'] if k in x)
def rd(p):
    f=wave.open(p); a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(float)/32768; sr=f.getframerate(); return np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a)
V=np.zeros(N);F=np.zeros((N,2));M=np.zeros((N,2)); rng=np.random.default_rng(3)
def add(b,s,t,g=1,pan=0):
    i=int(max(0,t)*SR); j=min(N,i+len(s))
    if j<=i: return
    if b.ndim==1: b[i:j]+=s[:j-i]*g
    else: b[i:j,0]+=s[:j-i]*g*(1-max(0,pan)); b[i:j,1]+=s[:j-i]*g*(1+min(0,pan))
for k,s in S.items(): add(V,rd(f'l{k}.wav'),s)
V/=np.abs(V).max()/.85
x=lambda d:np.arange(int(d*SR))/SR
def lp(n,k): c=np.cumsum(np.concatenate([[0],n])); return (c[k:]-c[:-k])/k
def whoosh(d=.7,up=True):
    n=rng.standard_normal(int(d*SR)+400); a,b=lp(n,120)[:int(d*SR)],lp(n,14)[:int(d*SR)]; u=np.linspace(0,1,len(a)); m=u if up else 1-u; return (a*(1-m)*2.2+b*m*.8)*np.sin(np.pi*u)**2
def thump(f=42,g=1): s=x(.22); return np.sin(2*np.pi*(f*s+1.6*(1-np.exp(-28*s))))*np.exp(-15*s)*g
def boom(): s=x(1.6); return np.sin(2*np.pi*(34*s+3*(1-np.exp(-14*s))))*np.exp(-2.8*s)+.15*lp(rng.standard_normal(len(s)+200),200)[:len(s)]*np.exp(-6*s)*4
def pop(f=620): s=x(.09); return np.sin(2*np.pi*(f*s+f*2.2*s*s))*np.exp(-38*s)
def bell(f): s=x(1.4); return (np.sin(2*np.pi*f*s)+.4*np.sin(2*np.pi*f*2.01*s)*np.exp(-3*s))*np.exp(-3.6*s)*np.minimum(1,s*200)
def tick(): s=x(.03); return lp(rng.standard_normal(len(s)+6),6)[:len(s)]*np.exp(-170*s)*2
# ember crackle, opening and closing
def sizzle(d): 
    n=rng.standard_normal(int(d*SR)+3); h=n[1:]-n[:-1]; h=h[:int(d*SR)]*.05; c=(rng.random(len(h))<14/SR)*rng.random(len(h))*1.5; c=np.convolve(c,np.exp(-np.arange(300)/50)*rng.standard_normal(300),'same'); return h+c*.5
a=sizzle(TL['shots'][0][2]); a*=np.linspace(.6,1.4,len(a)); add(F,a,0,.5); a=sizzle(TL['shots'][-1][2]); a*=np.linspace(1.2,.6,len(a)); add(F,a,B['cigend'],.5)
for n,t,_ in TL['shots'][1:]: add(F,whoosh(),t-.42,1.0,rng.choice([-.4,.4]))
add(F,boom(),B['now'],.55); add(F,boom(),0,.35)
# heartbeats locked to the picture
def bp(t,shot): 
    if shot=='beat': r0,r1,Q=1.6,1.15,D.get('beat',3.4); q=min(t,Q); return r0*q+(r1-r0)*q*q/(2*Q)+max(0,t-Q)*r1
    return 1.1*t
for sh in('beat','risk'):
    d=D[sh]; ts=np.arange(0,d,1/240); p=np.array([bp(t,sh) for t in ts]); 
    for c,g in((.24,1),(.56,.62)):
        for i in np.where(np.diff(np.floor(p-c))>0)[0]: add(F,thump(44 if c<.4 else 52),B[sh]+ts[i],g*(.95 if sh=='beat' else .5))
for i in range(3): add(F,pop(300),B['seats']+D['off']+i*.42,.35); add(F,pop(760+i*90),B['seats']+D['on']+i*.32+.3,.5)
for l,k,f in((5,'24',660),(6,'*days',587),(10,'*years',698.5),(11,'15',784)): add(F,bell(f),w(l,k),.22)
t=w(12,'clock'); 
while t<T-.05: add(F,tick(),t,.9); t+=.25
r=x(1.3); add(F,lp(rng.standard_normal(len(r)+30),30)[:len(r)]*(r/1.3)**3*1.6+np.sin(2*np.pi*(110*r+90*r*r))*(r/1.3)**3*.10,S[10]-1.33); add(F,boom(),S[10],.8)
# bed: tense minor until the answer, then it opens up
def pad(fs,d): s=x(d); e=np.minimum(1,s/.5)*np.minimum(1,(d-s)/.5); return sum(np.sin(2*np.pi*f*s+i)+.35*np.sin(2*np.pi*f*2.003*s)+.15*np.sin(2*np.pi*f*3.01*s) for i,f in enumerate(fs))*e
dark=[[110,164.8,220,261.6],[87.3,174.6,220,261.6],[98,146.8,233.1,293.7],[82.4,164.8,207.7,246.9]]; lite=[[87.3,174.6,261.6,349.2],[98,196,246.9,392],[130.8,196,261.6,329.6],[110,220,261.6,329.6]]
b=60/112; t=0;k=0; brk=S[9]-.1; drop=S[10]
while t<T:
    ch=(dark if t<drop-.3 else lite)[k%4]; d=b*4; add(M,pad(ch,min(d+.45,T-t+.4)),t,.045)
    for q in range(8):
        tt=t+q*b/2
        if brk<tt<drop or tt>=T: continue
        s=x(.22); f=ch[[0,2,1,3,2,3,1,2][q]]*2; add(M,(np.sin(2*np.pi*f*s)+.3*np.sin(4*np.pi*f*s))*np.exp(-15*s),tt,.075,(-.3,.3)[q%2])
        if q%2==0 and tt>B['now']: s=x(.2); add(M,np.sin(2*np.pi*(46*s+2.2*(1-np.exp(-30*s))))*np.exp(-16*s),tt,.32)
        if q%2==1 and tt>B['now']: s=x(.04); add(M,rng.standard_normal(len(s))*np.exp(-120*s),tt,.05)
    t+=d;k+=1
env=np.clip(np.convolve(np.abs(V),np.ones(SR//8)/(SR//8),'same')*7,0,1)
mix=V[:,None]*1.0+M*(1-.5*env)[:,None]*.9+F*(1-.25*env)[:,None]*.75
e=int(.02*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]; mix=np.tanh(mix*1.05)*.9
o=wave.open('mix_raw.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype(np.int16).tobytes()); o.close(); print('audio ok',T)
