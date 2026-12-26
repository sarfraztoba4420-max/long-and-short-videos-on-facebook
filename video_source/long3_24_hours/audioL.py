# voice, self-made effects and self-made music for the long video -> long.wav
import json,wave,sys,numpy as np
D='/tmp/claude-0/s/403302907423/scratchpad/day/'; sys.path.insert(0,D); SR=48000; ALL=json.load(open(D+'timelineL.json')); T=ALL['total']; N=int(SR*T); S={int(k):v for k,v in ALL['starts'].items()}; I=json.load(open(D+'day/info.json')); Q=json.load(open(D+'shotsL.json')); SH=[(s['name'],s['t0'],s['dur']) for s in ALL['shots']]; B={n:t for n,t,_ in SH}; DU={n:d for n,_,d in SH}; rng=np.random.default_rng(24); pi=np.pi
from words import pick
def w(l,k,j=0): return S[l]+pick(I[l]['words'],k,j)
V=np.zeros(N); F=np.zeros((N,2)); M=np.zeros((N,2)); X=lambda d:np.arange(int(d*SR))/SR; nz=lambda d:rng.standard_normal(int(d*SR)); sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
s_=open('/tmp/claude-0/s/403302907423/scratchpad/wk2/audio.py').read(); exec(s_[s_.index('def rd(p)'):s_.index('for k,s in S.items()')])
for k,s in S.items(): add(V,rd(D+f'day/l{k}.wav'),s)
V=filt(V,70,0,2); V/=np.abs(V).max()/.85
exec(s_[s_.index('# ---- effects'):s_.index("exec(open(W2+'a_'")])
# ---- music: one mood per part of the day
Am,F_,C_,G_=ch(45,'m7'),ch(41,'M7'),ch(48,'M'),ch(43,'M'); Dm,Em,Fm=ch(50,'m7'),ch(40,'m'),ch(41,'M'); CM,AmM=ch(48,'M7'),ch(45,'m')
full=dict(kick=.9,hat=.9,clap=.7,bass=.9,arp=.9,pad=.8,kp=(0,4),br=.25); soft=dict(pad=1.15,arp=.55,hat=.35,br=.15); drive=dict(kick=.9,bass=1,hat=.8,arp=.55,pad=.9,kp=(0,2,4,6),br=.2); night=dict(pad=1.3,arp=.35,br=.08); slow=dict(pad=1.1,arp=.35,kick=.5,bass=.6,kp=(0,),br=.1); up=dict(kick=1,hat=1,clap=.9,bass=1,arp=1.1,pad=.9,kp=(0,4),br=.35)
bed(112,[(0,[Am,F_,C_,G_],full),(B['count'],[Am,F_,C_,G_],dict(full,clap=0)),(B['rw0'],[Am,Am],dict(pad=.8,arp=1.2,hat=1.2,br=.4)),(S[4]-.1,[Dm,Am],soft),(S[7]-.1,[Dm,Am,F_,Em],dict(soft,kick=.45,kp=(0,4))),(w(7,'cut'),[Am,F_,Dm,Em],dict(drive,arp=.7)),(S[11]-.1,[Am,F_,C_,G_],full),(B['syn'],[Dm,Am],night),(B['steal'],[Am,F_,C_,G_],full),(S[18]-.1,[Em,C_,G_,Dm],dict(slow,hat=.5,arp=.7)),(S[20]-.05,[Em,C_,G_,Dm],dict(drive,arp=.8)),(w(20,'sit')-.2,[Em,Am],night),(S[24]-.1,[CM,Am,F_,G_],dict(full,arp=1.2)),(S[28]-.1,[Am,Em],slow),(S[31]-.1,[Dm,Am],night),(S[33]-.1,[Dm,Am],dict(slow,arp=.6)),(S[34]-.1,[Am,F_,C_,G_],full),(S[35]-.1,[Am,Em],dict(drive,arp=.4,br=.1)),(S[37]-.1,[Dm,Am],night),(S[40]-.1,[Am,F_,Dm,Em],dict(slow,arp=.9,hat=.6)),(S[41]-.1,[Am,F_,Dm,Em],dict(drive,arp=.9)),(S[42]-.1,[Dm,Am],night),(S[43]-.1,[F_,G_],soft),(S[44]-.1,[C_,G_,Am,F_],up),(S[49]-.1,[CM,F_],dict(night,arp=.6)),(w(49,'loop')-.1,[C_,G_,Am,F_],up),(S[51]-.1,[F_,C_],soft),(S[52]-.1,[Am,F_,C_,G_],full)],[0,2,3,2,4,3,2,1])
# ---- cuts, chapters, stamps
quiet={'five','inside','sum','b5','trial','steal'}
for n,t,_ in SH[1:]:
    if n[:2] in('rw','rx'): sfx(filt(nz(.30),700,6000)*np.sin(pi*X(.30)/.30)**2*.7,t-.12,.8,rng.choice([-.5,.5])); sfx(np.sin(2*pi*np.cumsum(np.linspace(1500,500,int(.26*SR)))/SR)*np.sin(pi*X(.26)/.26)*.10,t-.05,1)
    else: sfx(whoosh(.62),t-.38,.38 if n in quiet else .62,rng.choice([-.4,.4]))
for l in(4,11,18,24,31,35,37,38,44,45,46,47,48,49):      # the clock spins to the next hour
    for i in range(7): sfx(tick(),S[l]-.10+i*.055,.42,(-.2,.2)[i%2])
    sfx(boom(1.2),S[l]-.02,.42 if l<40 else .22); l>40 and [sfx(bell(f,1.2),S[l]+.02+.07*i,.10) for i,f in enumerate((523,659,784))]
def stamp(t): sfx(boom(),t,.85); sfx(clack(.55),t,.9); sfx(filt(nz(.20),200,2400)*np.exp(-22*X(.20)),t,.55); sfx(np.sin(2*pi*150*X(.35))*np.exp(-10*X(.35)),t,.35)
def ding(t): [sfx(bell(f,1.3),t+.06*i,.16) for i,f in enumerate((784,988,1175))]
for b in(S[10]-.02,S[17]-.02,S[23]-.02,S[30]-.02,w(34,'habit')-.12): stamp(b)
for g in(w(44,'break')-.05,w(45,'none')-.05,w(46,'back')-.05,w(47,'never')-.05,w(48,'nap')+.05): ding(g)
sfx(boom(),0,.55); sfx(beep(1046,4),.12,.30); sfx(crackopen(),B['h2']+.12,.55); sfx(carpass(1.2),B['h5']+.05,.30)
def hb(n,rate,g=.55): beats(lambda t:rate*t,B[n],DU[n],g)
hb('watch',1.15,.62); hb('five',1.15,.5); sfx(riser(1.6,120,420),w(1,'times')-1.6,.40); sfx(bell(880),w(1,'times')+.1,.20); [sfx(pop(520+80*i),w(1,'five')-.05+.13*i,.42,(-.3,.3)[i%2]) for i in range(5)]; [sfx(pop(620+90*i),w(2,'three')+.05*i,.35) for i in range(3)]
# ---- morning
sfx(beep(1046,4),w(4,'alarm')-.10,.42); sfx(beep(1046,4),w(4,'alarm')+.75,.28); hb('gas',1.35,.55); sfx(riser(1.1),w(5,'gas')-.9,.5); hb('risk',1.2,.45); hb('dip',.95,.42); sfx(power(.8,300,90),w(7,'drop')-.1,.35); sfx(boom(),w(7,'cut'),.8); sfx(clack(.6),w(7,'cut'),.6)
hb('extra',1.30,.60); sfx(bell(988),w(8,'5'),.22); [sfx(tick(),t,.30) for t in np.linspace(w(9,'waking')-.1,w(9,'5,000')+.1,26)]; sfx(bell(880),w(9,'5,000')+.12,.22); hb('sum',1.3,.4); sfx(boom(),w(9,'6'),.6)
# ---- energy drink
op=B['can']+Q['can1']['ev']['open']; sfx(crackopen(),op-.02,1.0); sfx(fizz(3),op+.3,.45); te=Q['cub1']['ev']['n']
for i in range(13): sfx(clack(.85+.04*i),B['cubes']+.05+(te-.05)*i/12+.27,.65,rng.uniform(-.4,.4))
sfx(bell(880),w(12,'13')+.05,.18); sfx(boom(),w(12,'more'),.5); sfx(fizz(2.4,40),B['caf'],.30); [sfx(pop(500+90*i),w(13,'caffeine')+i*.2,.28,(-.3,.3)[i%2]) for i in range(5)]; sfx(riser(1.0,160,520),w(13,'brain')-1.0,.45); sfx(bell(659),w(13,'brain'),.20)
for i,t in enumerate(np.linspace(w(14,'builds')-.1,w(14,'tired')+.1,9)): sfx(bell(440*2**(-i/12),.8),t,.10,(-.3,.3)[i%2])
sfx(clack(1.6),w(15,'steals')-.02,.8); sfx(power(.7,520,60),w(15,'steals')+.2,.40); hb('mayo',1.2,.55); sfx(riser(1.2,90,260),w(16,'6')-1.2,.55); sfx(boom(),w(16,'6'),.9); sfx(bell(784),w(16,'6'),.16)
# ---- desk, legs
[sfx(clack(rng.uniform(.9,1.5)),B['desk']+.5+t,.18,rng.uniform(-.4,.4)) for t in np.cumsum(rng.uniform(.09,.22,12))]; sfx(scan(1.0),w(18,'look')-.1,.55); sfx(riser(1.0,140,360),w(19,'climb')-.6,.35); sfx(clack(.7),w(19,'one-way')+.05,.55); sfx(clack(.6),w(19,'valves'),.55); [sfx(squish(),t,.7) for t in(w(19,'pump')-.25,w(19,'pump')+.25)]
for t in(w(20,'step')-.1,w(20,'step')+.75,w(20,'step')+1.6):
    if t<w(20,'sit')-.2: sfx(step(),t,.9); sfx(squish(),t+.03,.8)
sfx(power(.9),w(20,'quiet')-.35,.6); sfx(rumble(1.6)*.5,w(21,'slows')-.1,.18); sfx(filt(nz(1.2),200,900)*np.sin(pi*X(1.2)/1.2)*.3,w(21,'leaks')-.1,.5); sfx(pop(420),w(21,'socks'),.45); sfx(boom(),w(22,'3'),.5)
# ---- soda
sfx(crackopen(),B['soda']+.35,.8); sfx(fizz(2.6),B['soda']+.6,.40); [sfx(clack(.8+.05*i),w(24,'10')-.05+.055*i,.5,rng.uniform(-.4,.4)) for i in range(10)]; sfx(squish(),w(25,'stomach'),.55); sfx(squish(),w(25,'small'),.5); [sfx(pop(560+60*i),w(25,'millions')+.12*i,.25,(-.3,.3)[i%2]) for i in range(6)]
sfx(clack(1.5),w(26,'splits'),.6); sfx(riser(1.8,150,600),w(26,'peaks')-1.8,.40); sfx(bell(880),w(26,'peaks')+.02,.24); sfx(scan(.8),w(27,'pancreas')-.1,.35); [sfx(pop(700+70*i),w(27,'insulin')+.1*i,.28) for i in range(4)]; sfx(clack(1.3),w(27,'key')+.1,.7); sfx(bell(1047),w(27,'lets'),.16)
sfx(power(.7,480,90),w(28,'worse')-.05,.45); sfx(clack(.5),w(28,'worse'),.6); sfx(scan(.8),w(29,'liver')-.2,.35); [sfx(squish(),w(29,'turns')+.28*i,.4) for i in range(4)]
# ---- afternoon and evening
sfx(boom(),w(31,'wall'),1.0); sfx(clack(.4),w(31,'wall'),.9); [sfx(tick(),B['clock']+.5*i,.30,(-.2,.2)[i%2]) for i in range(int(DU['clock']*2))]; sfx(power(1.0,360,150),w(32,'dip')-.1,.3); [sfx(bell(440*2**(-i/12),.8),t,.10) for i,t in enumerate(np.linspace(w(33,'never'),w(33,'seat'),7))]; sfx(clack(1.6),w(33,'seat'),.6)
o2=w(34,'open')+.10; sfx(crackopen(),o2,.95); sfx(fizz(2.2),o2+.3,.4)
sfx(filt(nz(DU['drive']),60,420)*.14*np.minimum(1,X(DU['drive'])*2),B['drive'],1); [sfx(carpass(1.5,rng.uniform(110,150)),B['drive']+t,.42,rng.choice([-.5,-.3])) for t in(1.6,Q['road1']['ev']['four']-.75,Q['road1']['ev']['limit']-.35)]; sfx(horn(.6),B['drive']+Q['road1']['ev']['four']+.05,.26); sfx(boom(),w(36,'legal')-.05,.75)
[sfx(tick(),B['half']+.15+t,.45) for t in np.linspace(0,1.6,9)]; sfx(bell(587),w(37,'half')+.1,.18); [sfx(tick(),B['mid']+1.4+.5*i,.32,(-.2,.2)[i%2]) for i in range(5)]; hb('buzz',1.5,.35); sfx(scan(1.2),B['buzz'],.35); sfx(riser(.9,200,600),w(38,'12')-.2,.25); sfx(bell(523),w(38,'before'),.15); sfx(boom(),w(38,'disrupted'),.55); sfx(beep(1046,4),B['tom']+.05,.35); sfx(crackopen(),B['reach']+.35,.75)
# ---- the loop
one=w(40,'one'); sfx(riser(1.4),one-1.4,.6); sfx(boom(),one,1.0); [sfx(pop(480+70*i),t-.05,.42) for i,t in enumerate((w(41,'Short'),w(41,'tired'),w(41,'sit'),w(41,'sugar'),w(41,'caffeine')))]; sfx(clack(.6),w(41,'steals'),.7); sfx(boom(),w(41,'steals'),.6); hb('years0',1.1,.45); [sfx(boom(1.0),w(42,k)-.05,.5) for k in('high','type')]; sfx(boom(),w(42,'heart',1)-.05,.7); hb('years',1.0,.35)
bz=w(43,'break'); [sfx(bell(f,1.4),bz+.05*i,.15) for i,f in enumerate((523,659,784,1047))]; sfx(clack(1.8),bz,.7)
# ---- take two
[sfx(chirp(),B['good1']+t,.12,rng.uniform(-.6,.6)) for t in rng.uniform(.3,DU['good1']-.3,14)]; sfx(filt(nz(2.0),500,2600)*np.sin(pi*X(2.0)/2.0)*.35*(1+.4*np.sin(2*pi*9*X(2.0))),B['good2']+.1,.6); sfx(pop(300),w(45,'plain'),.35)
for i in range(int(DU['good3']/.49)): sfx(step(),B['good3']+.15+.49*i,.75)
for i in range(4): sfx(squish(),B['pump2']+.25+.85*i,.6)
sfx(power(.9,700,300),w(46,'cut'),.3); sfx(bell(988),w(46,'58'),.20); [sfx(pop(760-40*i),w(47,'10')-.05+.10*i,.36) for i in range(10)]; sfx(power(.4,240,90),w(48,'No'),.6)
for i in range(int(DU['walk']/.52)): sfx(step(),B['walk']+.1+.52*i,.6)
[sfx(chirp(),B['walk']+t,.12,rng.uniform(-.6,.6)) for t in rng.uniform(.1,DU['walk'],8)]; beats(cum(lambda t:1.15-.25*min(1,t/4),DU['good5']),B['good5'],DU['good5'],.5); bz=w(49,'broken')-.05; [sfx(bell(f,1.8),bz+.06*i,.16) for i,f in enumerate((523,659,784,1047))]; sfx(clack(1.8),bz,.6)
[sfx(tick(),B['pick']+i/7,.4) for i in range(int((w(50,'pick')-B['pick'])*7))]; ding(w(50,'pick')); [sfx(pop(440+60*i),w(52,'Comment')-.05+.10*i,.42) for i in range(6)]; hb('cta',1.1,.42); sfx(pop(900),w(52,'send'),.4); sfx(riser(1.3),T-1.35,.35)
MG,FG=.80,.60
env=np.clip(np.convolve(np.abs(V),np.ones(SR//8)/(SR//8),'same')*7,0,1); F+=verb(F,1.2,.16)[:N]; M+=verb(M,2.0,.22)[:N]; mix=V[:,None]+M*(1-.50*env)[:,None]*MG+F*(1-.32*env)[:,None]*FG
e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]**.7; mix[:200]*=np.linspace(0,1,200)[:,None]; mix=np.tanh(mix*1.05)*.9
o=wave.open(D+'long.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype(np.int16).tobytes()); o.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); v=env>.5; print('ok',round(T,2),'voice',r(V[v]).round(1),'music under voice',r((M*(1-.50*env)[:,None]*MG)[v]).round(1),'fx',r((F*(1-.32*env)[:,None]*FG)[v]).round(1))
