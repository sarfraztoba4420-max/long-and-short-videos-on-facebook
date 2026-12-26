# a slice of artery next to a rubber band: both stretch with every beat. EV: stiff 0 (young: stretches a lot) .. 1 (old: barely moves, band dull and cracked), bpm, cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); ST=EV.get('stiff',0.); N=128; al=np.linspace(0,2*np.pi,N,endpoint=False)
LAY=[(1.50,1.60,mat('end',mixc((.86,.26,.22),(.74,.42,.26),ST),.25,.7,.25,8)),(1.60,2.02,mat('med',mixc((.62,.09,.09),(.55,.20,.14),ST),.42,.35,.6,9,col2=mixc((.78,.17,.15),(.68,.33,.24),ST),cs=7)),(2.02,2.42,mat('adv',mixc((.46,.05,.05),(.42,.12,.08),ST),.45,.4,.6,6,col2=mixc((.70,.27,.18),(.60,.32,.20),ST),cs=5))]; W=2.6
wob=np.array([noise.noise(Vector((math.cos(a)*1.5,math.sin(a)*1.5,1.)))*.10+noise.noise(Vector((math.cos(a)*5,math.sin(a)*5,3.)))*.03 for a in al])
elm=mat('ela',(.98,.90,.60),.35,.4,emit=.10,ec=(1,.85,.4)); OB=[]
def ring(m):      # closed ring with a square section: 4 loops x 3 bevel points
    n=12; return mesh('ring',[(0,0,0)]*(N*n),[(i*n+j,i*n+(j+1)%n,((i+1)%N)*n+(j+1)%n,((i+1)%N)*n+j) for i in range(N) for j in range(n)],m)
def rset(o,r0,r1,y0,y1,b=.05):
    P_=[(r0,y0+b),(r0+b*.3,y0+b*.3),(r0+b,y0),(r1-b,y0),(r1-b*.3,y0+b*.3),(r1,y0+b),(r1,y1-b),(r1-b*.3,y1-b*.3),(r1-b,y1),(r0+b,y1),(r0+b*.3,y1-b*.3),(r0,y1-b)]; X=np.zeros((N,12,3))
    for j,(r,y) in enumerate(P_): rr=r+wob*(r/2.0); X[:,j]=np.stack([rr*np.cos(al),np.full(N,y),rr*np.sin(al)],1)
    setv(o,X.reshape(-1,3))
RI=[ring(m) for _,_,m in LAY]; EL=[Tube('el%d'%k,N+1,elm,5) for k in range(5)]
for x in EL: x.o.hide_render=False
bandm=mat('band',mixc((.02,.42,1),(.36,.30,.26),ST),.34 if ST<.5 else .7,.5 if ST<.5 else .05,.05 if ST<.5 else .9,14,bd=.02); BD=ring(bandm); XB=5.9
if ST>.5:
    ck=mat('crk',(.05,.035,.03),.9,0); CR=[Tube('cr',8,ck,5) for _ in range(17)]; ca_=rg.uniform(0,2*np.pi,17)
bl=mat('bl',(.42,.004,.010),.12,.9,emit=.05,ec=(1,.03,.03)); BV=mesh('blood',[(0,0,0)]+[(0,0,0)]*N,[(0,1+(i+1)%N,1+i) for i in range(N)],bl,False); NC=46; CE=Batch('c',*disc(20,10,.30),NC,rbc); cr_=rg.random(NC)**.5; ct_=rg.uniform(0,2*np.pi,NC); cy_=rg.random(NC); ce_=rg.uniform(0,6.28,(NC,3))
studio((.030,.095,.170),(.004,.014,.032),.50,(.95,1.1)); light((-5,-8,7),900,3.5,(1,.95,.90),(1.6,0,0)); light((9,-7,-2),380,4,(.65,.80,1),(2,0,0)); light((3,6,6),700,4,(.40,.65,1),(2,0,0)); light((0,-9,0),160,3,(1,.90,.85),(1,0,0)); sc.cycles.max_bounces=3
def pose(t):
    k=wave(t*EV.get('bpm',84)/60+.92); amp=.20*(1-ST)+.028*ST; s=1+amp*k; th=1/(1+amp*k*.9)
    for o,(a,b,_) in zip(RI,LAY): r0=1.5*s; q0=r0+(a-1.5)*th; q1=r0+(b-1.5)*th; rset(o,q0,q1,-W/2,W/2)
    for j,x in enumerate(EL): r=1.5*s+(.13+.090*j)*th; a=np.linspace(0,2*np.pi,N+1); w=(.035*np.sin(a*26+j)*(1-k)*(1-ST)+.004*np.sin(a*9+j)); w2=np.interp(a,np.append(al,2*np.pi),np.append(wob,wob[0]))*(r/2.0); x.set(np.stack([(r+w+w2)*np.cos(a),np.full(N+1,-W/2-.012),(r+w+w2)*np.sin(a)],1),.016*(1-.35*ST))
    rb=2.05*s; hb=.30*th**1.0; wob0=wob.copy(); wob[:]=0; rset(BD,rb,rb+.17*th,-hb,hb,.05); wob[:]=wob0; BD.location=(XB,0,0)
    if ST>.5:
        for a,c in zip(ca_,CR): q=np.linspace(-hb-.01,hb+.01,8); rr=rb+.17*th+.006; c.set(np.stack([XB+rr*np.cos(a+.03*np.sin(q*17+a*5)),q,rr*np.sin(a+.03*np.sin(q*17+a*5))],1),.012); 
        for a,c in zip(ca_[:9],CR[8:]): q=np.linspace(rb,rb+.17*th,8); c.set(np.stack([XB+q*np.cos(a),np.full(8,-hb-.008),q*np.sin(a)],1),.014)
    r=1.5*s; setv(BV,[(0,.35,0)]+[((r+wob[i]*.75)*math.cos(al[i]),.35,(r+wob[i]*.75)*math.sin(al[i])) for i in range(N)]); y=((cy_-t*.55)%1)*2.4-1.7; e=np.clip((y+1.7)/.4,0,1)*np.clip((.7-y)/.3,0,1); CE.set(A3([E(*(q+t*1.1)) for q in ce_])*np.maximum(1e-4,e)[:,None,None],np.stack([cr_*(r-.35)*np.cos(ct_),y,cr_*(r-.35)*np.sin(ct_)],1))
    keys([(a,b_,c_,d,tuple(g_),h) for a,b_,c_,d,g_,h in EV['cam']],t); return dict(art=(0,-W/2,2.42*s+.1),band=(XB,-.3,2.25*s+.1),mid=(XB/2,0,0),ael=(-1.75,-W/2,.3))
run(pose)
