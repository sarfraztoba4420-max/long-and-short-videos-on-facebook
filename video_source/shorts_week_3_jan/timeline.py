import json,sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/wk2'); from scripts import S
H='/tmp/claude-0/s/403302907423/scratchpad/wk2/'; GAP=.16; EXTRA=dict(sleep={1:.05,3:.1,6:.12,8:.12,9:.1},energy={2:.1,3:.05,6:.12,8:.12,11:.1},sit={4:.15,7:.1,9:.15,11:.1},soda={1:.05,4:.05,6:.12,8:.1,9:.12})
# shot -> (line, word inside the line or None)
SH=dict(
sleep=[('s1',0,None),('s2',1,None),('s3',3,None),('s4',4,None),('s5',5,None),('s6',6,None),('s7',8,None),('s8',9,None)],
energy=[('e1',0,None),('e2',1,None),('e3',2,None),('e4',3,None),('e5',4,None),('e5b',5,None),('e6',6,None),('e7',7,None),('e8',8,None),('e9',9,None),('e10',10,None),('e11',11,None)],
sit=[('t1',0,None),('t2',1,None),('t3',2,None),('t3b',2,'calf'),('t4',3,None),('t5',4,None),('t5b',5,None),('t6',6,None),('t7',7,None),('t8',8,None),('t9',9,None),('t10',10,None),('t11',11,None)],
soda=[('d1',0,None),('d2',1,None),('d3',2,None),('d4',3,None),('d5',4,None),('d6',5,None),('d6b',5,'key'),('d7',6,None),('d8',7,None),('d9',8,None),('d10',9,None)])
TL=dict(shots=[],starts={},total={},ev={}); q24=lambda t:round(t*24)/24; W={}
for v in S:
    I=json.load(open(H+v+'/info.json')); t=.10; st=[]
    for i,l in enumerate(I):
        if i: t+=GAP+EXTRA[v].get(i,0)
        st.append(round(t,3)); t+=l['dur']
    tot=q24(t+.10); TL['starts'][v]=st; TL['total'][v]=tot
    w=lambda i,k,n=0,st=st,I=I:st[i]+[a for x,a,b in I[i]['words'] if k.lower() in x.lower().replace('*','')][n]
    W[v]=w; b=[]
    for n,i,k in SH[v]: b.append(0 if i==0 and k is None else q24((w(i,k) if k else st[i])-.10))
    for j,(n,i,k) in enumerate(SH[v]): TL['shots'].append(dict(name=n,video=v,t0=b[j],dur=round((b[j+1] if j+1<len(b) else tot)-b[j],5)))
B={x['name']:x['t0'] for x in TL['shots']}
E=lambda n_,v_,**k: TL['ev'].__setitem__(n_,{a:round(W[v_](*x)-B[n_],3) for a,x in k.items()})
E('s1','sleep',watch=(0,'Watch'),heart=(0,'heart')); E('s2','sleep',drop=(1,'drops'),cut=(2,'cut')); E('s3','sleep',five=(3,'5')); E('s4','sleep',six=(4,'6')); E('s5','sleep',worse=(5,'worse'),sugar=(5,'sugar')); E('s6','sleep',four=(6,'4',1),limit=(7,'legal')); E('s7','sleep',night=(8,'night',1),hbp=(8,'high')); E('s8','sleep',seven=(9,'7'),num=(10,'your'))
E('e1','energy',open=(0,'opened')); E('e2','energy',n=(1,'13')); E('e3','energy',caf=(2,'Caffeine')); E('e4','energy',brain=(3,'brain')); E('e5','energy',ad=(4,'adenosine'),tired=(4,'tired')); E('e5b','energy',steal=(5,'steals'),feel=(5,'feel')); E('e6','energy',stress=(6,'Stress'),bp=(6,'blood')); E('e7','energy',six=(7,'6')); E('e8','energy',all=(8,'all')); E('e9','energy',half=(9,'half'),nine=(9,'9')); E('e10','energy',m4=(10,'400'),m3=(10,'300'))
E('t1','sit',look=(0,'Look'),inside=(0,'inside')); E('t2','sit',down=(1,'down'),up=(1,'up')); E('t3','sit',valves=(2,'valves')); E('t4','sit',step=(3,'step'),stop=(3,'stop')); E('t5b','sit',pools=(5,'pools'),ank=(5,'ankles')); E('t6','sit',three=(6,'3'),worse=(6,'worse')); E('t7','sit',four=(7,'4'),clot=(7,'clot')); E('t8','sit',sw=(8,'swollen')); E('t9','sit',five=(9,'5')); E('t10','sit',cut=(10,'spikes'),p=(10,'58'))
E('d2','soda',ten=(1,'10'),more=(1,'more')); E('d3','soda',sto=(2,'stomach'),si=(2,'small')); E('d4','soda',glu=(3,'Glucose'),fru=(3,'fructose')); E('d5','soda',peak=(4,'peaks')); E('d6','soda',pan=(5,'pancreas'),ins=(5,'insulin')); E('d7','soda',fru=(6,'fructose'),liv=(6,'liver')); E('d8','soda',fat=(7,'fat')); E('d9','soda',day=(8,'1'),pc=(8,'26')); E('d10','soda',fall=(9,'falls'),reach=(9,'reach'))
json.dump(TL,open(H+'timeline.json','w'),indent=0)
for v in S: print(v,TL['total'][v],[(x['name'],round(x['dur'],2)) for x in TL['shots'] if x['video']==v])
print(TL['ev'])
