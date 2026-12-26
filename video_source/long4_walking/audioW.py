# voice, self-made effects and self-made music for the walking video -> walk.wav (music runs at walking speed)
import json,wave,sys,os,numpy as np
os.chdir('/tmp/claude-0/s/403302907423/scratchpad/walk'); D='/tmp/claude-0/s/403302907423/scratchpad/walk/'; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/day'); SR=48000; ALL=json.load(open(D+'timelineW.json')); T=ALL['total']; N=int(SR*T); S={int(k):v for k,v in ALL['starts'].items()}; I=json.load(open(D+'walk/info.json')); Q=json.load(open(D+'shots.json')); SH=[(s['name'],s['t0'],s['dur']) for s in ALL['shots']]; B={n:t for n,t,_ in SH}; DU={n:d for n,_,d in SH}; rng=np.random.default_rng(31); pi=np.pi
from words import pick
def w(l,k,j=0): return S[l]+pick(I[l]['words'],k,j)
V=np.zeros(N); F=np.zeros((N,2)); M=np.zeros((N,2)); X=lambda d:np.arange(int(d*SR))/SR; nz=lambda d:rng.standard_normal(int(d*SR)); sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
s_=open('/tmp/claude-0/s/403302907423/scratchpad/wk2/audio.py').read(); exec(s_[s_.index('def rd(p)'):s_.index('for k,s in S.items()')])
for k,s in S.items(): add(V,rd(D+f'walk/l{k}.wav'),s)
V=filt(V,70,0,2); V/=np.abs(V).max()/.85
exec(s_[s_.index('# ---- effects'):s_.index("exec(open(W2+'a_'")])
# ---- music: walking tempo, brighter as the video goes on
Am,F_,C_,G_=ch(45,'m7'),ch(41,'M7'),ch(48,'M'),ch(43,'M'); Dm,Em=ch(50,'m7'),ch(40,'m'); CM=ch(48,'M7')
full=dict(kick=.9,hat=.9,clap=.7,bass=.9,arp=.9,pad=.8,kp=(0,4),br=.25); soft=dict(pad=1.15,arp=.55,hat=.35,br=.15); drive=dict(kick=.9,bass=1,hat=.8,arp=.55,pad=.9,kp=(0,2,4,6),br=.2); night=dict(pad=1.3,arp=.35,br=.08); slow=dict(pad=1.1,arp=.35,kick=.5,bass=.6,kp=(0,),br=.1); up=dict(kick=1,hat=1,clap=.9,bass=1,arp=1.1,pad=.9,kp=(0,4),br=.35)
bed(122.45,[(0,[C_,G_,Am,F_],dict(full,clap=0)),(S[1]-.05,[Am,F_],soft),(B['gl1'],[Am,F_,C_,G_],drive),(S[3]-.1,[Dm,Am],night),(S[4]-.1,[Am,F_,C_,G_],full),(w(4,'Start')-.1,[Am,Am],dict(pad=.9,hat=1.1,br=.3)),(S[5]-.1,[Am,F_,C_,G_],full),(S[6]-.1,[Dm,Am,F_,C_],dict(soft,kick=.45,kp=(0,4))),(S[7]-.1,[Am,F_,C_,G_],drive),(S[9]-.1,[Dm,F_,Am,C_],dict(slow,hat=.5)),(w(10,'nitric')-.1,[Dm,F_],night),(S[11]-.1,[F_,G_,C_,Am],up),(S[12]-.1,[Dm,Am],slow),(S[13]-.1,[Am,F_,C_,G_],dict(full,arp=1.1)),(S[14]-.1,[Am,F_,Dm,Em],drive),(w(15,'But')-.05,[Am,F_,C_,G_],full),(S[16]-.1,[CM,Am,F_,G_],dict(soft,kick=.5,kp=(0,4),bass=.5)),(S[17]-.1,[C_,F_],night),(S[18]-.1,[CM,Am],dict(slow,hat=.4)),(S[19]-.1,[F_,CM],night),(S[20]-.1,[F_,G_],soft),(w(20,'watch')-.06,[C_,G_,Am,F_],up),(S[22]-.1,[Am,F_,C_,G_],dict(full,clap=.4)),(S[24]-.1,[Am,F_,Dm,Em],dict(slow,hat=.5,arp=.6)),(w(24,'Even')-.05,[C_,G_],full),(S[25]-.1,[Dm,Am],night),(w(27,'60')-.1,[CM,Am,F_,G_],dict(soft,kick=.4,kp=(0,4))),(w(27,'A')-.1,[Dm,Am],night),(w(27,'grown')-.1,[C_,G_,Am,F_],up),(S[29]-.1,[C_,F_,G_,C_],dict(full,arp=1.2,hat=1.1)),(S[30]-.1,[Am,F_,C_,G_],drive),(w(30,'That')-.05,[Dm,Am],slow),(S[31]-.1,[C_,G_,Am,F_],up),(S[33]-.1,[Am,Em],night),(S[34]-.1,[F_,G_],dict(soft,hat=.8)),(w(35,'shoes')-.05,[C_,G_,Am,F_],up)],[0,2,3,2,4,3,2,1])
# ---- cuts
quiet={'miss','sc2','one','h2','br2','hip1','wrn'}
for n,t,_ in SH[1:]:
    if n=='gl1': continue
    sfx(whoosh(.62),t-.38,.38 if n in quiet else .60,rng.choice([-.4,.4]))
def walk(n,g=.7,per=.49,ph=.12,t1=None,snow=False):      # footsteps, one per step
    for i in range(int(((t1 or DU[n])-ph)/per)+1):
        t=B[n]+ph+per*i
        if t<B[n]+(t1 or DU[n]): sfx(step(),t,g,(-.15,.15)[i%2]); snow and sfx(filt(nz(.16),900,5000)*np.exp(-16*X(.16))*.6,t,.4,(-.15,.15)[i%2])
def birds(n,k=8,g=.11): [sfx(chirp(),B[n]+t,g,rng.uniform(-.6,.6)) for t in rng.uniform(.1,max(.2,DU[n]-.2),k)]
for n in('pk1','ft1','pk2','crd','fac','sun1','sun2','old1','old3','pk3','pk4','tlk','end','leg1','cal1','se1','se2','se3'): walk(n,.95 if n=='ft1' else .42 if n in('sun2','pk3','fac') else .62)
walk('se4',.6,snow=True); walk('stp',.65,t1=1.1); [walk('tri',.45)]
for n in('pk1','ft1','pk2','crd','fac','old1','old3','se1','pk3','tlk','d1','end'): birds(n,max(2,int(DU[n]*2)))
for n in('st1','st2','st3'):
    p=.56 if n!='st2' else .50
    for i in range(int(DU[n]/p)): sfx(step(),B[n]+.15+p*i,.7,(-.2,.2)[i%2]); sfx(clack(.6),B[n]+.15+p*i,.12)
def hb(n,rate,g=.55): beats(lambda t:rate*t,B[n],DU[n],g)
def minute(l):      # the clock jumps forward
    for i in range(9): sfx(tick(),S[l]-.14+i*.045,.42,(-.2,.2)[i%2])
    sfx(boom(1.2),S[l]-.02,.50); sfx(bell(988,1.0),S[l]+.30,.12)
def ding(t,g=.15): [sfx(bell(f,1.3),t+.06*i,g) for i,f in enumerate((784,988,1175))]
def no(t): sfx(clack(.5),t,.75); sfx(power(.35,220,80),t,.45)
# ---- hook
sfx(boom(),0,.5); sfx(bell(784),w(0,'30')-.05,.16); no(w(0,'No')-.02); no(w(0,'No',1)-.02); ding(w(0,'shoes')-.05)
sw=w(1,'switch'); sfx(riser(1.0,140,520),sw-1.0,.45); sfx(scan(1.1),sw-.05,.75); sfx(boom(),w(1,'inside'),.6); hb('gl1',1.6,.50)
[sfx(pop(480+90*i),w(2,k)-.05,.50,(-.3,.3)[i%2]) for i,k in enumerate(('heart','arteries','muscles','brain'))]; sfx(riser(.9,160,480),w(2,'change')-.9,.40)
sfx(boom(),w(3,'year')-.05,.55); sfx(scan(1.4),w(3,'brain')-.15,.55); sfx(bell(659),w(3,'scan'),.16); [sfx(pop(520+50*i),w(4,'More')-.03+.09*i,.34,(-.3,.3)[i%2]) for i in range(6)]
sfx(clack(1.4),w(4,'clock')-.02,.9); [sfx(tick(),w(4,'clock')+.12*i,.45,(-.2,.2)[i%2]) for i in range(5)]
# ---- the half hour
for l in(5,9,12,14,17): minute(l)
beats(lambda t:1.2*t+.12*t*t,B['hr1'],DU['hr1'],.75); hb('sh1',2.0,.32); sfx(bell(659),w(6,'fifth')-.03,.18); sfx(riser(1.3,120,380),w(6,'more')-1.3,.45); sfx(boom(),w(6,'more'),.5)
sfx(filt(nz(2.2),120,900)*np.sin(pi*X(2.2)/2.2)*.5,w(7,'open')-.2,.55); sfx(scan(.8),w(7,'open')-.1,.35); [sfx(squish(),B['cal1']+.25+.49*i,.62) for i in range(int(DU['cal1']/.49))]; sfx(riser(1.2,140,360),w(8,'up')-1.0,.32)
sfx(filt(nz(3.0),150,1100)*np.sin(pi*X(3.0)/3.0)*.45,w(9,'faster')-.3,.5); sfx(bell(523),w(10,'feel'),.14); [sfx(pop(620+45*i),w(10,'release')+.13*i,.28,(-.4,.4)[i%2]) for i in range(9)]; sfx(bell(784),w(10,'nitric')-.03,.14); sfx(power(1.3,420,140),w(10,'Relax')-.05,.35); [sfx(bell(f,1.8),w(10,'Relax')+.07*i,.12) for i,f in enumerate((392,523,659))]; ding(w(11,'widen')-.05,.12)
sfx(power(.9,300,150),w(12,'sleepy')-.1,.25); [sfx(bell(f,1.0),w(12,'change')-.10+.06*i,.13) for i,f in enumerate((523,659,784,1047))]
sfx(pop(560),w(13,'10')-.05,.45); sfx(bell(880),w(13,'energized')-.05,.18); sfx(pop(420),w(13,'50')-.05,.45); sfx(crackopen(),w(13,'can')-.12,.75); sfx(fizz(1.4),w(13,'can')+.15,.35)
[sfx(pop(540+60*(i%5)),w(14,'pulling')+.14*i,.26,(-.4,.4)[i%2]) for i in range(13)]; sfx(clack(1.5),w(15,'unlock')-.05,.75); sfx(bell(1047),w(15,'door')-.02,.14); [sfx(clack(1.1+.12*i),w(15,'open')-.10+.12*i,.6,(-.3,.3)[i%2]) for i in range(5)]; no(w(15,'No')-.02); ding(w(15,'needed')+.02,.12)
sfx(bell(784),w(16,'after')-.04,.15); sfx(power(1.1,620,240),w(16,'lowered')-.1,.30); sfx(bell(988),w(16,'17')-.04,.20); sfx(bell(1047,2.0),w(17,'done')-.05,.22); [sfx(bell(f,1.6),w(17,'done')+.09*i,.12) for i,f in enumerate((784,1047,1319))]; hb('bp1',1.15,.42)
sfx(power(1.0,480,190),w(18,'5')-.15,.38); sfx(boom(),w(18,'5')-.05,.55); [sfx(tick(),w(18,'hours')-.3+.11*i,.30,(-.2,.2)[i%2]) for i in range(7)]; [sfx(tick(),B['slp']+.4+.5*i,.26,(-.2,.2)[i%2]) for i in range(int(DU['slp']*2)-1)]; sfx(bell(587),w(19,'sleep')-.04,.13); sfx(bell(698),w(19,'less')-.04,.13); sfx(filt(nz(2.0),900,4000)*np.sin(pi*X(2.0)/2.0)*.10,B['se4']-.3,.5)
# ---- days, months, a year
sfx(boom(),B['gl3']+.05,.6); [sfx(pop(440+60*i),w(21,'3')-.05+.16*i,.40) for i in range(3)]; [sfx(pop(600+30*i),w(21,'walk')+.32*i,.36,(-.3,.3)[i%2]) for i in range(5)]; ding(w(21,'never')-.05,.12)
sfx(boom(),S[22]-.05,.75); hb('hb1',1.15,.6); hb('hb2',1.15,.35); hb('hb3',1.1,.55); hb('hb4',1.05,.45); sfx(power(1.0,460,180),w(22,'dropped')-.1,.38); sfx(bell(988),w(22,'4')-.04,.20); sfx(power(1.0,420,200),w(22,'slowed')-.1,.32); sfx(bell(988),w(22,'3')-.04,.20); [sfx(tick(),t,.30) for t in np.linspace(S[23]+.1,w(23,'4,000')+.55,26)]; sfx(bell(880),w(23,'4,000')+.55,.22)
sfx(clack(.45),B['sc1']+.55,.95); sfx(boom(.8),B['sc1']+.55,.35); [sfx(tick(),B['sc1']+.62+.07*i,.35) for i in range(9)]; sfx(boom(),w(24,'deep')-.05,.55); sfx(power(2.6,360,170),w(24,'shrank')-.1,.30); sfx(bell(988),w(24,'6')-.04,.20); sfx(clack(.5),w(24,"didn't")-.05,.55)
sfx(boom(),S[25]-.05,.8); sfx(scan(1.5),B['br2']+.35,.65); sfx(scan(1.0),B['hip1']+.2,.35); sfx(bell(659),w(26,'hippocampus')-.03,.18); sfx(power(1.2,400,140),w(26,'shrinks')-.1,.45)
[sfx(pop(520+40*i),w(27,'40')-.05+.14*i,.32) for i in range(3)]; sfx(boom(),w(27,'A')-.02,.5); sfx(power(1.0,420,130),w(27,'shrunk')-.1,.50); sfx(clack(.5),w(27,'1')-.05,.45); sfx(riser(1.2,180,620),w(27,'grown')-1.2,.45); ding(w(27,'grown')-.03,.18); sfx(bell(1319),w(27,'2')-.03,.15)
# ---- how much, how fast
tt=Q['ped']['ev']['ten']; [sfx(tick(),B['ped']+t,.36,(-.2,.2)[i%2]) for i,t in enumerate(tt*(1-(1-np.linspace(.05,1,30))**1.6))]; sfx(bell(1047,1.6),B['ped']+tt,.28); sfx(clack(1.6),B['ped']+tt,.8); no(w(29,'No')-.05); sfx(boom(),w(29,'No')-.05,.7); sfx(bell(523),w(29,'1960s')-.04,.14)
sfx(pop(560),w(30,'7,000')-.05,.45); sfx(power(1.2,460,170),w(30,'47')-.25,.40); sfx(boom(),w(30,'47')-.05,.6); sfx(bell(988),w(30,'47')-.02,.2); sfx(pop(380),w(30,'2,000')-.05,.45); sfx(power(.8,300,200),w(30,"can't")-.1,.25)
[sfx(pop(520+110*i),w(31,'three')-.05+.42*i,.48,(-.4,0,.4)[i]) for i in range(3)]; [sfx(bell(784+130*i),w(31,'three')+.42*i,.10,(-.4,0,.4)[i]) for i in range(3)]; ding(w(31,'one')-.04,.13); ding(w(32,'talk')-.04,.15); no(w(32,"can't")-.02)
sfx(rumble(1.6)*.5,S[33]-.05,.25); [sfx(beep(660,2),w(33,'warning')-.05+.32*i,.26) for i in range(3)]; hb('wrn',1.85,.60); sfx(boom(),w(33,'chest')-.05,.6); sfx(boom(),w(33,'stop')-.05,.9); sfx(clack(.4),w(33,'stop')-.05,.8)
z=w(34,'zero'); [sfx(tick(),t,.42,(-.2,.2)[i%2]) for i,t in enumerate(np.linspace(w(34,'clock')-.1,z,16))]; sfx(np.sin(2*pi*np.cumsum(np.linspace(400,1400,int(.8*SR)))/SR)*np.sin(pi*X(.8)/.8)*.08,z-.8,1); sfx(boom(),z,.7); ding(w(34,'your')-.05,.17)
for i in range(6):
    t=B['d1']+Q['d1']['ev']['go']+.38+.49*i
    if t<B['end']: sfx(step(),t,.95,(-.15,.15)[i%2])
[sfx(pop(440+60*i),w(35,'comment')-.05+.10*i,.42) for i in range(6)]; sfx(bell(1047,1.6),w(35,'DAY')-.03,.20); sfx(pop(900),w(35,'send'),.4); sfx(riser(1.3),T-1.4,.32)
MG,FG=.80,.60
env=np.clip(np.convolve(np.abs(V),np.ones(SR//8)/(SR//8),'same')*7,0,1); F+=verb(F,1.2,.16)[:N]; M+=verb(M,2.0,.22)[:N]; mix=V[:,None]+M*(1-.50*env)[:,None]*MG+F*(1-.32*env)[:,None]*FG
e=int(.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]**.7; mix[:200]*=np.linspace(0,1,200)[:,None]; mix=np.tanh(mix*1.05)*.9
o=wave.open(D+'walk.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype(np.int16).tobytes()); o.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); v=env>.5; print('ok',round(T,2),'voice',r(V[v]).round(1),'music under voice',r((M*(1-.50*env)[:,None]*MG)[v]).round(1),'fx',r((F*(1-.32*env)[:,None]*FG)[v]).round(1))
