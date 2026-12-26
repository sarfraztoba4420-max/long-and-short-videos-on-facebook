# builds timelineL.json (line starts + every cut, tied to spoken words) and shotsL.json (what has to be rendered, with matching events)
import json,sys
FPS=24; I=json.load(open('day/info.json')); N=len(I)
GAP={3:.40,10:.42,17:.42,23:.42,30:.42,34:.40,36:.34,39:.36,42:.34,43:.36,49:.30,50:.22,51:.30}; S={}; t=.22
for i in range(N): S[i]=t; t+=I[i]['dur']+GAP.get(i,.15)
S[52]+=0; T=round((S[52]+I[52]['dur']+1.15)*FPS)/FPS
from words import pick
def w(l,k,j=0): return S[l]+pick(I[l]['words'],k,j)
def we(l,k,j=0): return S[l]+pick(I[l]['words'],k,j,True)
q=lambda t:round(t*FPS)/FPS
R=[]      # shots in order
def A(n,t0,src,**o): R.append(dict(name=n,t0=q(t0),src=src,**o))
RW=dict(grade=(.80,.92,1.18))      # cold look for the "rewind" pieces
# ---- hook
A('h1',0,'d:bed1',z=(1.0,1.05),tr='none'); A('h2',w(0,'normal')-.06,'d:can1',off=.25,z=(1.02,1.10),tr='whipL'); A('h3',w(0,'Nobody')-.05,'d:desk1',z=(1.0,1.06),tr='whipL'); A('h4',w(0,'sick')-.05,'d:soda1',z=(1.0,1.08),tr='whipL'); A('h5',w(0,'Nobody',1)-.05,'d:road1',off=.3,tr='whipL')
A('watch',S[1]-.08,'d:hrt1',tr='zoom'); A('five',w(1,'and')-.05,'d:hrt1',cont=1,z=(1.0,1.10),cx=.36,tr='cut')
A('count',S[2]-.10,'b:body',tr='zoom',rate=.9,z=(1.0,1.06)); A('inside',S[3]-.06,'b:body2',tr='cut',rate=.95,z=(1.0,1.22),cx=.51,cy=.72)
RWs=[('road1',2.0),('soda1',1.2),('desk1',1.4),('can1',1.4),('bed1',1.6)]; t0=w(3,'Then')-.05; t1=S[4]-.10; d=(t1-t0)/5
for k,(n,o) in enumerate(RWs): A(f'rw{k}',t0+k*d,'d:'+n,off=o,rate=-1.6,tr='whipR',**RW)
# ---- 6:30 AM
A('bed',S[4]-.10,'d:bed1',tr='zoom'); A('gas',w(5,'Stress')-.08,'w:e6',tr='zoom',fit=1); A('risk',S[6]-.08,'d:hrt1',off=4.2,z=(1.02,1.10),tr='whipL')
A('dip',S[7]-.08,'d:hrt2',tr='zoom'); A('extra',S[8]-.08,'d:hrt3',tr='zoom'); A('sum',S[9]-.06,'d:hrt3',cont=1,z=(1.05,1.12),tr='cut'); A('six',w(9,'And')-.06,'w:s4',tr='zoom',fit=1); A('b1',S[10]-.08,'d:bed1',off=1.0,z=(1.12,1.18),dim=1,tr='zoom')
# ---- 8 AM
A('can',S[11]-.16,'d:can1',tr='zoom'); A('cubes',S[12]-.06,'d:cub1',tr='zoom'); A('caf',S[13]-.08,'w:e3',tr='zoom',fit=1); A('head',w(13,'And')-.06,'d:head1',tr='zoom'); A('syn',S[14]-.08,'d:syn1',tr='zoom'); A('steal',S[15]-.08,'d:syn2',tr='cut')
A('ves',S[16]-.08,'b:relax',tr='zoom',off=2.75,rate=-.5); A('mayo',w(16,'one')-.10,'d:hrt1',off=1.5,z=(1.0,1.08),tr='zoom'); A('b2',S[17]-.08,'d:can1',off=1.6,z=(1.14,1.22),dim=1,tr='zoom')
# ---- 11 AM
A('desk',S[18]-.16,'d:desk1',tr='zoom'); A('leg',S[19]-.08,'d:leg1',tr='zoom'); A('valve',w(19,'So')-.06,'d:vein1',tr='zoom'); A('calf',w(19,'And')-.06,'d:leg2',tr='zoom'); A('pump',S[20]-.08,'d:vein2',tr='zoom'); A('ank',S[21]-.08,'d:ank1',tr='zoom'); A('lining',S[22]-.08,'w:t6',tr='zoom',fit=1); A('b3',S[23]-.08,'d:desk1',off=.6,z=(1.10,1.18),dim=1,tr='zoom')
# ---- 1 PM
A('soda',S[24]-.16,'d:soda1',tr='zoom'); A('ten',w(24,'12')-.08,'d:soda2',tr='zoom'); A('gut',S[25]-.08,'d:gut1',tr='zoom'); A('villi',w(25,'where')-.06,'d:vil1',tr='zoom'); A('peak',w(26,'and')-.05,'w:d5',tr='zoom',fit=1); A('panc',S[27]-.08,'d:pan1',tr='zoom'); A('key',w(27,'the')-.08,'d:cel1',tr='zoom')
A('last',S[28]-.08,'d:bed1',off=1.8,rate=1,z=(1.05,1.1),tr='whipR',**RW); A('worse',w(28,'In')-.08,'d:cel2',tr='whipL'); A('fru',S[29]-.08,'d:liv0',tr='zoom'); A('fat',w(29,'Too')-.08,'d:liv1',tr='zoom'); A('b4',S[30]-.08,'d:soda1',off=.8,z=(1.10,1.18),dim=1,tr='zoom')
# ---- 3 PM
A('wall',S[31]-.16,'d:desk1',off=.1,flip=1,z=(1.02,1.10),tr='zoom',grade=(1.02,.93,.82)); A('clock',S[32]-.08,'d:head1',off=.6,rate=.55,tr='zoom'); A('back',S[33]-.08,'d:syn2',rev=1,tr='zoom'); A('again',S[34]-.08,'d:can1',z=(1.10,1.16),sync=('open',w(34,'open')+.10),tr='zoom',grade=(1.06,.98,.86)); A('b5',w(34,'And')-.06,'d:can1',cont=1,dim=1,z=(1.10,1.18),tr='cut')
# ---- evening
A('drive',S[35]-.16,'d:road1',tr='zoom'); A('half',S[37]-.12,'d:bod1',tr='zoom'); A('mid',S[38]-.12,'d:bed2',tr='zoom'); A('buzz',w(38,'but')-.05,'d:head1',off=1.4,rate=.8,tr='zoom'); A('trial',w(38,'In')-.08,'d:bed2',cont=1,z=(1.06,1.16),tr='zoom'); A('tom',S[39]-.10,'d:bed1',off=.2,z=(1.0,1.06),tr='whipL'); A('reach',w(39,'And')-.06,'d:can1',off=.1,z=(1.04,1.12),tr='whipL')
# ---- the loop
A('loop',S[40]-.10,'d:hrt1',off=.0,rate=.8,dim=2,tr='zoom'); A('years0',S[42]-.08,'d:hrt1',off=3.0,tr='zoom'); A('years',w(42,'But')-.06,'b:thick',rate=.8,tr='zoom')
A('good',S[43]-.10,'d:hrt2',off=.4,dim=2,tr='zoom'); t0=w(43,'So')-.05; t1=S[44]-.12; d=(t1-t0)/5
for k,(n,o) in enumerate([('bed2',2.0),('road1',2.4),('can1',1.8),('soda1',1.6),('desk1',1.8)]): A(f'rx{k}',t0+k*d,'d:'+n,off=o,rate=-1.6,tr='whipR',**RW)
# ---- same day, take 2
A('good1',S[44]-.12,'d:bed3',tr='zoom'); A('good2',S[45]-.12,'d:gw1',tr='zoom'); A('good3',S[46]-.12,'d:walk1',tr='zoom'); A('pump2',w(46,'And')-.08,'d:vein2',tr='zoom',grade=(.96,1.05,.98)); A('cut58',w(46,'In')-.08,'w:d5',off=1.2,rate=-.0,tr='zoom',fit=2); A('good4',S[47]-.12,'d:gw2',tr='zoom')
A('nocan',S[48]-.12,'d:can1',off=.0,rate=.6,z=(1.0,1.05),tr='zoom'); A('walk',w(48,'Take')-.06,'b:walk',rate=1.0,tr='zoom'); A('nap',w(48,'or')-.05,'d:bed4',off=.2,z=(1.10,1.16),tr='zoom',grade=(1.12,1.05,.95)); A('good5',S[49]-.12,'d:bed4',tr='zoom')
# ---- close
A('pick',S[50]-.10,'b:body',rate=.8,z=(1.05,1.12),tr='zoom'); A('apnea',S[51]-.10,'d:bed3',off=1.2,rate=.7,z=(1.02,1.10),tr='zoom',grade=(.80,.86,1.05)); A('cta',S[52]-.10,'d:hrt1',off=.4,tr='zoom')
for a,b in zip(R,R[1:]+[dict(t0=T)]): a['dur']=q(b['t0']-a['t0']); assert a['dur']>.3,(a['name'],a['dur'])
BY={s['name']:s for s in R}; B=lambda n:BY[n]['t0']
# ---- events and lengths of every widescreen render
def ev(shot_,**k): return {a:round(v-B(shot_),3) for a,v in k.items()}
def dur(n,extra=0):      # longest stretch used of a render
    m=0
    for s in R:
        if s['src']==f'd:{n}' and s.get('rate',1)>0 and not s.get('cont') and 'sync' not in s: m=max(m,s.get('off',0)+s['dur']*s.get('rate',1))
    return m
def join():      # 'cont' = keeps playing the same render without a jump
    for i,b in enumerate(R):
        if b.get('cont'): a=[x for x in R[:i] if x['src']==b['src']][-1]; b['off']=round(a.get('off',0)+(b['t0']-a['t0'])*a.get('rate',1),4)
join()
def need(n): return max([s.get('off',0)+max(0,s['dur']*s.get('rate',1)) for s in R if s['src']==f'd:{n}' and not s.get('rev')]+[.5])
V={}
ARM=[["c+rad*.07+A3([s*.05,-.34,-.22])],12),np.linspace(.034,.052,12))","c+rad*.07+A3([s*.05,-.34,-.22]),c+rad*.07+A3([s*.16,-.62,-.46])],16),np.linspace(.034,.060,16))"],["t_=Tube('arm',12,slv,16)","t_=Tube('arm',16,slv,16)"]]
def rnd(n,py,base,step,events=None,**o): V[n]=dict(py=py,base=base,step=step,ev=events or {},**o)
CLK=lambda a,b,c:[["for nm in ('p6','p23','p7'):",f"for nm in ({a!r},{b!r},{c!r}):"]]
rnd('bed1','s_bed.py','s1',3,ev('bed',watch=w(4,'slept')+.35,heart=w(4,'slept')+1.0),sub=CLK('q630','q1200','q630g'))
rnd('bed2','s_bed.py','s1',3,ev('mid',watch=w(38,'trial'),heart=w(38,'trial')+.6),sub=CLK('q1200','q1200','q630g')+[["EXP+'eye-left-closure':1.,EXP+'eye-right-closure':1.","EXP+'eye-left-closure':.06,EXP+'eye-right-closure':.06"]])
rnd('bed3','s_bed.py','s8',3,ev('good1',seven=w(44,'7')-.1,num=w(44,'heart')+.1),sub=CLK('q630g','q1130','q630g'))
rnd('bed4','s_bed.py','s8',3,ev('good5',seven=w(49,'asleep'),num=w(49,'loop')-.1),sub=CLK('q1130','q1130','q1130'))
rnd('hrt1','s_heart.py','e7',2,dict(six=5.2),lens=1.55,bright=1.25); rnd('hrt2','s_heart.py','s2',2,ev('dip',drop=w(7,'drop')-.1,cut=w(7,'cut')),lens=1.45,sx=.17,bright=1.5); rnd('hrt3','s_heart.py','s3',2,ev('extra',five=w(8,'5')),lens=1.42,sx=.17,bright=1.2)
rnd('can1','s_can.py','e1',2,ev('can',open=w(11,'crack')+.12),lens=1.12); rnd('cub1','s_can.py','e2',2,ev('cubes',n=w(12,'13')+.10),lens=1.05); rnd('soda1','s_can.py','d1',2,lens=1.12); rnd('soda2','s_can.py','d2',2,ev('ten',ten=w(24,'10')-.05,more=w(24,'sugar')+.05),lens=1.05)
rnd('head1','s_head.py','e4',3,ev('head',brain=w(13,'brain')-.1)); rnd('bod1','s_head.py','e9',3,ev('half',half=w(37,'half'),nine=w(37,'blood')))
rnd('syn1','s_syn.py','e5',2,ev('syn',ad=w(14,'adenosine')-.05,tired=w(14,'tired')-.05),lens=1.28); rnd('syn2','s_syn.py','e5b',2,ev('steal',steal=w(15,'steals'),feel=w(15,'hear')),lens=1.28)
rnd('desk1','s_sit.py','t1',3,ev('desk',look=w(18,'look'),inside=w(18,'look')+.1)); rnd('leg1','s_leg.py','t2',3,ev('leg',down=w(19,'climb')-.6,up=w(19,'climb')+.1)); rnd('leg2','s_leg.py','t3b',2,ev('calf')); rnd('ank1','s_leg.py','t5b',3,ev('ank',pools=w(21,'slows'),ank=w(21,'ankles')-.1))
rnd('vein1','s_vein.py','t3',2,ev('valve',valves=w(19,'valves')-.1),roll=90); rnd('vein2','s_vein.py','t4',2,ev('pump',step=w(20,'step')-.1,stop=w(20,'sit')),roll=90)
rnd('gut1','s_gut.py','d3',3,ev('gut',sto=w(25,'stomach')-.1,si=w(25,'small')-.05)); rnd('vil1','s_villi.py','d4',2,ev('villi',glu=w(26,'Glucose'),fru=w(26,'Glucose')+2.2)); rnd('pan1','s_gut.py','d6',3,ev('panc',pan=w(27,'pancreas')-.05,ins=w(27,'insulin')-.1)); rnd('liv0','s_gut.py','d7',3,ev('fru',fru=w(29,'fructose')-.1,liv=w(29,'liver')-.1)); rnd('liv1','s_liver.py','d8',3,ev('fat',fat=w(29,'fat')-.2),roll=90)
rnd('cel1','s_cell.py','d6b',2,ev('key'),lens=1.26); rnd('cel2','s_cell.py','s5',2,ev('worse',worse=w(28,'worse')-.1,sugar=w(28,'sugar')),lens=1.26)
rnd('road1','s_road.py','s6',2,ev('drive',four=w(36,'4',1),limit=w(36,'legal')),lens=1.18,bright=2.3,sub=ARM)
rnd('gw1','s_can.py','dw',2,ev('good2',coffee=w(45,'coffee')-.2),glass='gw1'); rnd('gw2','s_can.py','dw',2,ev('good4',water=w(47,'Water')-.1,ten=w(47,'10')-.05),glass='gw2')
rnd('walk1','s_walk.py','t9',2,ev('good3',five=w(46,'5')))
for n,v in V.items(): v['dur']=round((round(need(n)*FPS)+4)/FPS,5)
for s in R:      # reversed clip, and clips lined up on an event
    if s.get('rev'): s['off']=round(V[s['src'][2:]]['dur']-4/FPS,4); s['rate']=round(-min(1,s['off']/s['dur']),4)
    if 'sync' in s: k,at_=s.pop('sync'); s['off']=round(max(0,V[s['src'][2:]]['ev'][k]-(at_-s['t0'])),4)
join()
import glob,os
for s in R:      # clips borrowed from the Shorts are slowed down to fill the line
    if s.get('fit'):
        n=s['src'][2:]; L=[x['dur'] for x in json.load(open('../wk2/timeline.json'))['shots'] if x['name']==n][0]
        if s['fit']==1 and n=='e6': s['off']=.8; s['rate']=round(min(1,(L-.85)/s['dur']),4)
        elif s['fit']==1: s['off']=0; s['rate']=round(min(1,(L-.05)/s['dur']),4)
        else: s['off']=1.0; s['rate']=round(min(.8,(L-1.05)/s['dur']),4)
for n in V: V[n]['dur']=max(V[n]['dur'],round((round(need(n)*FPS)+4)/FPS,5))
json.dump(dict(shots=R,starts=S,total=T),open('timelineL.json','w'),indent=0)
GI=lambda g:[["if __name__=='__main__': run(pose)",f"LNAME='{g}'; exec(open('/tmp/claude-0/s/403302907423/scratchpad/day/x_glass.py').read()); run(pose)"]]
Q={}; tot=0
for n,v in V.items():
    e=dict(py=v['py'],base=v['base'],dur=v['dur'],ev=v['ev'],step=v['step'],lens=v.get('lens',1.0),sub=v.get('sub',[]))
    for k in('sx','sy','roll','bright'): 
        if k in v: e[k]=v[k]
    if 'glass' in v: e['sub']=e['sub']+GI(v['glass'])
    Q[n]=e; f=round(v['dur']*FPS)//v['step']+1; tot+=f
json.dump(Q,open('shotsL.json','w'),indent=0)
if __name__=='__main__':
    for s in R: print(f"{s['t0']:7.2f} {s['dur']:5.2f} {s['name']:7s} {s['src']:9s} off {s.get('off',0):5.2f} rate {s.get('rate',1):5.2f}")
    print('total',T,'renders',len(Q),'frames',tot); [print(n,round(v['dur'],2),v['ev'],v['step']) for n,v in Q.items()]
