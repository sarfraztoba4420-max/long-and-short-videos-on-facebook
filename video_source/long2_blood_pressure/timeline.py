import json,sys; sys.path.insert(0,'.'); from script import S
I=json.load(open('vo/info.json')); st={}; t=.30; prev=None
AFTER={'h4':3.35,'h8':.55,'w1':.35,'c2':.55,'c3':.35,'f0':.35,'f9':.8,'n1':.15,'n6':.3,'d1':.35,'e3':.9,'e5':.3,'z2':.35}
for id_,sec,*_ in S:
    if prev and prev!=sec: t+=.38
    st[id_]=round(t,3); t+=I[id_]['dur']+AFTER.get(id_,.14); prev=sec
T=t+1.5; last={}
w=lambda l,k,n=0:st[l]+[a for x,a,b in I[l]['words'] if k.lower() in x.lower()][n]
# shot name, start time, kind, frame step (24/step rendered frames per second)
L=[('h1',0,'P',2),('h2',st['h2']-.1,'P',2),('h4',st['h4']-.1,'P',3),('h5',st['h5']-.1,'P',3),('h6',st['h6']-.1,'P',2),('crowd',st['h7']-.1,'crowd',4),('h8',st['h8']-.1,'P',4),
('w1',st['w1']-.15,'P',2),('slab1',w('w1','go')-.1,'slab',2),('pulse',w('w2','every')-.35,'art',2),
('slab2',st['c1']-.12,'slab',2),('slab3',st['c2']+.8,'slab',2),('shut',w('c2','No',0)-.1,'art',2),('burst',st['c4']-.1,'art',2),('osc',st['c5']-.1,'slab',2),('c6',st['c6']-.1,'P',3),
('f0',st['f0']-.2,'P',2),('f1',st['f1']-.1,'P',2),('f2',st['f2']-.1,'P',2),('f3',st['f3']-.1,'P',2),('f4',st['f4']-.1,'P',2),('f5',st['f5']-.1,'P',2),('f6',st['f6']-.1,'P',2),('f7',st['f7']-.1,'P',4),('f8',st['f8']-.1,'P',4),('f9',st['f9']-.1,'P',2),
('n1',st['n1']-.1,'P',3),('gauge',st['n2']-.1,'gauge',3),('n7',st['n7']-.1,'P',4),
('body',st['d1']-.2,'body',3),('thick',st['d2']-.1,'art',2),('heart',st['d3']-.1,'heart',2),('brain',st['d4']-.1,'brain',2),('kidney',st['d5']-.1,'kidney',2),('glom',w('d5','tiny')-.25,'glom',2),('eye',st['d6']-.1,'eye',2),('fundus',w('d6','damage')-.15,'fundus',2),('body2',st['d7']-.1,'body',3),
('l1',st['l1']-.2,'P',4),('salt',st['l2']-.1,'props',2),('fluid',w('l2','body')-.3,'art',2),('sodium',st['l3']-.1,'props',2),('trap',st['l4']-.1,'props',2),('veg',st['l5']-.1,'props',2),('walk',st['l6']-.1,'walk',2),('trio',st['l7']-.1,'props',2),('pills',st['l8']-.1,'props',2),('relax',st['l9']-.1,'art',2),('kidney2',w('l9','Others')-.15,'kidney',2),('l10',st['l10']-.1,'P',4),
('e1',st['e1']-.25,'P',4),('e3',st['e3']-.1,'P',4),('e4',st['e4']-.1,'P',4),('e5',st['e5']-.1,'P',4),
('z1',st['z1']-.25,'P',4),('z2',st['z2']-.1,'P',4),('z3',st['z3']-.1,'P',2)]
f=lambda x:round(round(x*24)/24,5)
SH=[]
for k,(n,a,kd,sp) in enumerate(L): a=f(a); b=f(L[k+1][1]) if k+1<len(L) else f(T); SH.append(dict(name=n,start=a,dur=round(b-a,5),kind=kd,step=sp))
r={s['name']:s for s in SH}; ev=lambda sh,x:round(x-r[sh]['start'],3)
E=dict(f1=dict(bare=ev('f1',w('f1','Bare'))),f2=dict(move=ev('f2',w('f2','Rest')-.2),level=ev('f2',w('f2','level'))),f3=dict(move=ev('f3',w('f3','Uncross')-.1)),f4=dict(move=ev('f4',w('f4','Sit')-.1)),f5=dict(move=ev('f5',w('f5','chatting')-.3)),f6=dict(xray=ev('f6',w('f6','couldn')-.1),empty=ev('f6',w('f6','go')-.05)),
 slab3=dict(shut=ev('slab3',w('c2','pinched')+.2)),burst=dict(at=ev('burst',w('c4','bursts')-.1)),thick=dict(grow=ev('thick',w('d2','thicker')-.3),end=ev('thick',w('d2','smaller')+.2)),heart=dict(cut=ev('heart',w('d3','main')-.3),grow=ev('heart',w('d3','thick')-.4),weak=ev('heart',w('d3','weaken')-.4)),brain=dict(open=.5,clog=ev('brain',w('d4','clog')),burst=ev('brain',w('d4','burst'))),
 glom=dict(scar=.7),fundus=dict(dmg=.5),fluid=dict(more=ev('fluid',w('l2','extra')-.1),press=ev('fluid',w('l2','means')-.1)),relax=dict(at=ev('relax',w('l9','relax')-.1)),walk={},trio=dict(a=0,b=ev('trio',w('l7','Alcohol')-.1),c=ev('trio',w('l7','protect')-.1)),pills=dict(med=ev('pills',w('l8','medicine')-.2)),trap=dict(pack=ev('trap',w('l4','already')-.1)),veg={k:ev('veg',w('l5',k)) for k in('vegetables','fruit','beans','nuts','whole')},salt={},sodium=dict(ideal=ev('sodium',w('l3','Ideally'))))
json.dump(dict(shots=SH,starts=st,total=f(T),ev=E),open('timeline.json','w'),indent=0)
if __name__=='__main__':
    print('total',f(T)); print(' '.join(f"{s['name']}:{s['dur']:.1f}" for s in SH)); from collections import Counter; c=Counter()
    for s in SH: c[s['kind']]+=int(s['dur']*24/s['step'])+1
    print('frames to render',dict(c),sum(c.values())); print(E)
