# voice, self-made effects and self-made music for a long video:  audioL.py dry|age  -> <v>/<v>.wav
import json,wave,sys,os,numpy as np
R_='/tmp/claude-0/s/403302907423/scratchpad/'; D=R_+'lng/'; os.chdir(D); sys.path.insert(0,R_+'day'); VID=sys.argv[1]; SR=48000; ALL=json.load(open(D+VID+'/timeline.json')); T=ALL['total']; N=int(SR*T); st=ALL['starts']; S={int(k):v for k,v in (st.items() if isinstance(st,dict) else enumerate(st))}; I=json.load(open(D+VID+'/info.json')); Q=json.load(open(D+'shots.json')); SH=[(s['name'],s['t0'],s['dur']) for s in ALL['shots']]; B={n:t for n,t,_ in SH}; DU={n:d for n,_,d in SH}; rng=np.random.default_rng(len(VID)*13+5+(VID=='age')); pi=np.pi
from words import pick
def w(l,k,j=0): return S[l]+pick(I[l]['words'],k,j)
V=np.zeros(N); F=np.zeros((N,2)); M=np.zeros((N,2)); X=lambda d:np.arange(int(d*SR))/SR; nz=lambda d:rng.standard_normal(int(d*SR)); sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
s_=open(R_+'wk3/audio.py').read(); exec(s_[s_.index('def rd(p)'):s_.index('for k,s in S.items()')])
for k,s in S.items(): add(V,rd(D+f'{VID}/l{k}.wav'),s)
V=filt(V,70,0,2); V/=np.abs(V).max()/.85
exec(s_[s_.index('# ---- effects'):s_.index("exec(open(W2+'a_'")])
# ---- small helpers for both videos
Am,F_,C_,G_,Dm,Em,CM=ch(45,'m7'),ch(41,'M7'),ch(48,'M'),ch(43,'M'),ch(50,'m7'),ch(40,'m'),ch(48,'M7')
full=dict(kick=.9,hat=.9,clap=.7,bass=.9,arp=.9,pad=.8,kp=(0,4),br=.25); soft=dict(pad=1.15,arp=.55,hat=.35,br=.15); drive=dict(kick=.9,bass=1,hat=.8,arp=.55,pad=.9,kp=(0,2,4,6),br=.2); night=dict(pad=1.3,arp=.35,br=.08); slow=dict(pad=1.1,arp=.35,kick=.5,bass=.6,kp=(0,),br=.1); up=dict(kick=1,hat=1,clap=.9,bass=1,arp=1.1,pad=.9,kp=(0,4),br=.35); hush=dict(pad=.55,arp=.15,br=.05)
def swipes(skip=(),quiet=()):
    for n,t,_ in SH[1:]:
        if n not in skip: sfx(whoosh(.62),t-.38,.36 if n in quiet else .58,rng.choice([-.4,.4]))
def birds(n,k=8,g=.11): [sfx(chirp(),B[n]+t,g,rng.uniform(-.6,.6)) for t in rng.uniform(.1,max(.2,DU[n]-.2),k)]
def hb(n,rate,g=.55): beats(lambda t:rate*t,B[n],DU[n],g)
def ding(t,g=.15): [sfx(bell(f,1.3),t+.06*i,g) for i,f in enumerate((784,988,1175))]
def no(t): sfx(clack(.5),t,.75); sfx(power(.35,220,80),t,.45)
def P(t,f=560,g=.45,pan=0): sfx(pop(f),t-.05,g,pan)
def drip(f=900): s=X(.16); return np.sin(2*pi*(f*s+2600*s*s))*np.exp(-26*s)*.8
def glug(): s=X(.22); return np.sin(2*pi*(190*s+420*s*s))*np.sin(pi*s/.22)*.7+filt(nz(.22),200,900)*np.sin(pi*s/.22)*.25
def pour(d=1.0): s=X(d); return (filt(nz(d),500,3800)*.4+np.sin(2*pi*(420*s+260*s*s/d+6*np.sin(2*pi*9*s)))*.10)*np.sin(pi*s/d)**.5
def page(t): sfx(whoosh(.30),t-.12,.45); sfx(clack(1.3),t,.55)      # calendar page
def ticks(a,b,n,g=.34): [sfx(tick(),t,g,(-.2,.2)[i%2]) for i,t in enumerate(np.linspace(a,b,n))]
def crowd(t,d=2.4,g=.5):      # soft cheer made of filtered noise and claps
    s=X(d); u=s/d; sfx(np.stack([filt(nz(d),500,2600),filt(nz(d),500,2600)],1)*((np.minimum(1,u*5)*(1-u)**.8*(1+.25*np.sin(2*pi*5.3*s)))[:,None])*.16,t,g); [sfx(clap(),t+x,.13*g*2,rng.uniform(-.7,.7)) for x in rng.uniform(.05,d*.8,46)]
exec(open(D+'a_'+VID+'.py').read())
env=np.clip(np.convolve(np.abs(V),np.ones(SR//8)/(SR//8),'same')*7,0,1); F+=verb(F,1.2,.16)[:N]; M+=verb(M,2.0,.22)[:N]; mix=V[:,None]+M*(1-.50*env)[:,None]*MG+F*(1-.32*env)[:,None]*FG
e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]**.7; mix[:200]*=np.linspace(0,1,200)[:,None]; mix=np.tanh(mix*1.05)*.9
o=wave.open(D+f'{VID}/{VID}.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype(np.int16).tobytes()); o.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); v=env>.5; print('ok',VID,round(T,2),'voice',r(V[v]).round(1),'music under voice',r((M*(1-.50*env)[:,None]*MG)[v]).round(1),'fx',r((F*(1-.32*env)[:,None]*FG)[v]).round(1),'peak',np.abs(mix).max().round(2))
