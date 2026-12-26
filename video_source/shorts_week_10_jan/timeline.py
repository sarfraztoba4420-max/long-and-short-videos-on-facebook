import json,sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/wk3'); from scripts import S
H='/tmp/claude-0/s/403302907423/scratchpad/wk3/'; GAP=.16; EXTRA=dict(stent={1:.04,4:.05,7:.05,9:.12,10:.1,11:.12,12:.10},clot={1:.06,7:.12,8:.1,9:.12,10:.12,11:.12},hole={1:.06,3:.12,5:.05,7:.1,8:.12,9:.1,10:.12,11:.12},valve={1:.08,3:.05,5:.08,7:.1,9:.12,10:.1,11:.12},pace={4:.24,7:.1,8:.1,11:.05,12:.12,13:.12,14:.12}); FIX=dict(pace={1:2.08,2:3.08,3:4.08})      # fixed start times: the three seconds of the pause are real seconds
SH=dict(
stent=[('a%d'%(i+1),i,None) for i in range(13)],
clot=[('b1',0,None),('b2',1,None),('b3',2,None),('b4',3,None),('b5',4,None),('b6',5,None),('b7',6,None),('b7b',6,'blood'),('b8',7,None),('b9',8,None),('b10',9,None),('b11',10,None),('b12',11,None)],
hole=[('c1',0,None),('c2',1,None),('c3',2,None),('c3b',2,'much'),('c4',3,None),('c5',4,None),('c5b',4,'into'),('c6',5,None),('c7',6,None),('c8',7,None),('c9',8,None),('c10',9,None),('c11',10,None),('c12',11,None)],
valve=[('d1',0,None),('d1b',0,'Now'),('d2',1,None),('d2b',1,'strains'),('d3',2,None),('d4',3,None),('d5',4,None),('d6',5,None),('d7',6,None),('d7b',6,'new'),('d8',7,None),('d9',8,None),('d10',9,None),('d11',10,None),('d12',11,None)],
pace=[('e1',0,None),('e2',4,None),('e3',5,None),('e4',6,None),('e5',7,None),('e6',8,None),('e7',9,None),('e7b',9,'hooks'),('e8',10,None),('e9',11,None),('e10',12,None),('e10b',12,'shrug'),('e11',13,None),('e12',14,None)])
TL=dict(shots=[],starts={},total={},ev={}); q24=lambda t:round(t*24)/24; W={}
for v in S:
    I=json.load(open(H+v+'/info.json')); t=.10; st=[]
    for i,l in enumerate(I):
        if i: t+=GAP+EXTRA[v].get(i,0)
        t=FIX.get(v,{}).get(i,t); st.append(round(t,3)); t+=l['dur']
    tot=q24(t+.10); TL['starts'][v]=st; TL['total'][v]=tot
    w=lambda i,k,n=0,st=st,I=I:st[i]+[a for x,a,b in I[i]['words'] if k.lower() in x.lower().replace('*','')][n]
    W[v]=w; b=[]
    for n,i,k in SH[v]: b.append(0 if i==0 and k is None else q24((w(i,k) if k else st[i])-.10))
    for j,(n,i,k) in enumerate(SH[v]): TL['shots'].append(dict(name=n,video=v,t0=b[j],dur=round((b[j+1] if j+1<len(b) else tot)-b[j],5)))
B={x['name']:x['t0'] for x in TL['shots']}; VD={x['name']:x['video'] for x in TL['shots']}
def E(n_,**k): TL['ev'][n_]={a:(round(W[VD[n_]](*x)-B[n_],3) if isinstance(x,tuple) else x) for a,x in k.items()}
E('a1',pc=(0,'90')); E('a2',open=(1,'open'),chest=(1,'chest')); E('a3',wrist=(2,'wrist')); E('a4',tube=(3,'tube'),heart=(3,'heart')); E('a5',wire=(4,'wire'),lead=(4,'pencil'),cross=(4,'crosses')); E('a6',bal=(5,'balloon'),mesh=(5,'metal')); E('a7',inf=(6,'inflates'),aside=(6,'aside'),lock=(6,'locks')); E('a8',out=(7,'out'),stay=(7,'stays'),rush=(7,'rushes')); E('a9',med=(8,'medicine'),clo=(8,'closing')); E('a10',miss=(9,'miss'),one=(9,'one'),cure=(9,"doesn't")); E('a11',never=(10,'never'),bt=(10,'blood'),doc=(10,'doctor')); E('a12',stent=(11,'stent'),send=(11,'Send'))
E('b1',two=(0,'2'),minute=(0,'minute')); E('b2',pull=(1,'pull')); E('b3',leg=(2,'leg'),wrist=(2,'wrist')); E('b4',heart=(3,'heart'),neck=(3,'neck'),brain=(3,'brain')); E('b5',mesh=(4,'mesh'),opens=(4,'opens'),grabs=(4,'grabs')); E('b6',suc=(5,'Suction'),pull=(5,'pull')); E('b7',out=(6,'Out')); E('b7b',flood=(6,'floods'),brain=(6,'brain')); E('b8',h24=(7,'24')); E('b9',cost=(8,'costs')); E('b10',face=(9,'Face'),arm=(9,'Arm'),speech=(9,'Speech'),call=(9,'Call')); E('b11',drive=(10,'drive'),wait=(10,'wait'),save=(10,'Save'))
E('c1',hole=(0,'hole'),idea=(0,'idea')); E('c2',beat=(1,'beat'),leak=(1,'leaks'),right=(1,'right')); E('c3',years=(2,'years'),st=(2,'stretches')); E('c3b',lungs=(2,'lungs')); E('c4',fix=(3,'fix'),thin=(3,'thinner'),pencil=(3,'pencil')); E('c5',vein=(4,'vein')); E('c5b',heart=(4,'heart'),thr=(4,'through')); E('c6',one=(5,'One'),opens=(5,'opens'),far=(5,'far')); E('c7',sec=(6,'second'),this=(6,'this'),seal=(6,'sealed')); E('c8',mon=(7,'months'),own=(7,'own'),over=(7,'over')); E('c9',small=(8,'Small'),others=(8,'Others')); E('c10',one=(9,'1'),flap=(9,'tiny'),never=(9,'never')); E('c11',yes=(10,'yes'))
E('d1',open=(0,'open')); E('d1b',barely=(0,'barely')); E('d2',cal=(1,'Calcium'),stiff=(1,'stiff')); E('d2b',push=(1,'push')); E('d3',open=(2,'opening')); E('d4',many=(3,'many'),new=(3,'new'),leg=(3,'leg')); E('d5',fold=(4,'folded'),inside=(4,'inside')); E('d6',fast=(5,'fast'),pumps=(5,'pumps')); E('d7',up=(6,'up'),aside=(6,'aside')); E('d7b',work=(6,'working')); E('d8',cow=(7,'cow'),pig=(7,'pig')); E('d9',next=(8,'next')); E('d10',br=(9,'breathless'),diz=(9,'dizzy'),ch=(9,'chest'),age=(9,'age')); E('d11',lis=(10,'listen'),send=(10,'send'))
E('e1',stop=1.25,one=(1,'One'),two=(2,'Two'),three=(3,'Three'),back=4.30); E('e2',spark=(4,'spark'),here=(4,'here')); E('e3',wire=(5,'wiring'),sq=(5,'squeezes')); E('e4',fail=(6,'fails'),skip=(6,'skip'),slow=(6,'slow'),pause=(6,'pause')); E('e5',box=(7,'box'),wires=(7,'wires')); E('e6',this=(8,'this'),whole=(8,'whole'),vit=(8,'vitamin')); E('e7',vein=(9,'vein')); E('e7b',hook=(9,'hooks')); E('e8',lis=(10,'listens'),miss=(10,"doesn't"),spark=(10,'spark')); E('e9',five=(11,'5')); E('e10',faint=(12,'fainted')); E('e10b',get=(12,'Get'),heart=(12,'heart'),chk=(12,'checked')); E('e11',trust=(13,'trust'),small=(13,'small'))
E('a13',fol=(12,'Follow'),seat=(12,'front'),next=(12,'next'),clot=(12,'clot')); E('b12',save=(11,'save'),you=(11,'you',1),fol=(11,'Follow')); E('c12',never=(11,'never'),you=(11,'You',0),fol=(11,'Follow'),valve=(11,'heart')); E('d12',one=(11,'one'),you=(11,'you'),fol=(11,'Follow')); E('e12',fol=(14,'follow'),next=(14,'next'),sym=(14,'symptom'))
json.dump(TL,open(H+'timeline.json','w'),indent=0)
if __name__=='__main__':
    for v in S: print(v,TL['total'][v],' '.join(f"{x['name']}:{x['dur']:.2f}" for x in TL['shots'] if x['video']==v))
