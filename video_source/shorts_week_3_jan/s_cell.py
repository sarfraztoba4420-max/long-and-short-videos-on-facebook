# muscle cell surface: insulin docks, sugar doors (GLUT4) come up from inside, glucose goes in. s5 = after a short night the answer is weak
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(6); BAD=SHOT=='s5'
hd=mat('head',(.93,.55,.38),.32,.6,emit=.04,ec=(1,.5,.3)); tl=mat('tail',(.96,.80,.55),.5,.2); glut=mat('glut',(.10,.55,.75),.28,.7,emit=.10,ec=(.1,.8,1)); rec=mat('rec',(.42,.14,.72),.30,.7,.3,5,bd=.05,emit=.08,ec=(.6,.2,1)); insm=mat('ins',(.05,.85,.95),.25,.8,emit=.9,ec=(.05,.85,1)); gold=mat('glu',(1,.70,.12),.28,.7,emit=.55,ec=(1,.55,.05)); goldo=mat('gluo',(1,.25,.05),.3,.6,emit=.5,ec=(1,.2,.03)); ves=mat('ves',(.80,.62,.50),.3,.6,alpha=.38); sig=mat('sig',(.1,.8,1),.3,.5,emit=2.2,ec=(.05,.75,1)); cyt=mat('cyt',(.50,.10,.10),.5,.3,.7,1.1,bd=.5,col2=(.62,.17,.13),cs=.7); act=mat('act',(.75,.28,.22),.5,.2)
SP=.36; X=np.arange(-6.6,6.6,SP); Y=np.arange(-1.0,7.2,SP); PTS=[(x+(.18 if j%2 else 0),y) for j,y in enumerate(Y) for x in X]
PX=[(-.78,-.66),(.78,-.66),(0,.95),(1.75,1.35),(-1.75,1.5),(3.2,2.9),(.35,3.0)]; RX_=[(-2.15,-.30),(2.15,-.30)]      # doors, receptors
fr=lambda x,y:all((x-a)**2+(y-b)**2>.60**2 for a,b in PX) and all((x-a)**2+(y-b)**2>.62**2 for a,b in RX_); PTS=A3([p for p in PTS if fr(*p)]); N=len(PTS); v,f=ball(10,7,.185); HB=Batch('heads',v,f,2*N,hd); ph=A3([rnd.uniform(0,6.3) for _ in range(2*N)])
FRT=[i for i in range(N) if PTS[i,1]<.2]; tv=[];tf=[]
for sx in(-.07,.07):
    k=len(tv); tv+=[(sx+.032*math.cos(a)+(.05*sx/abs(sx) if z else 0),.032*math.sin(a),z) for z in(0,-.40) for a in np.linspace(0,2*math.pi,7)[:-1]]; tf+=[(k+i,k+(i+1)%6,k+6+(i+1)%6,k+6+i) for i in range(6)]
TB=Batch('tails',tv,tf,2*len(FRT),tl); zm=lambda x,y,t:.10*math.sin(x*.7+t*1.3)+.07*math.sin(y*.9-t*1.1)
# door: twelve helices around a pore, as in the real transporter
gv=[];gf=[]
for i in range(12):
    a=2*math.pi*i/12; r=.40 if i%2 else .27; C=[(r*math.cos(a+tw)+.0,r*math.sin(a+tw),z) for z,tw in zip(np.linspace(-.72,.72,9),np.linspace(-.22,.22,9))]; q=8; k=len(gv)
    for j,c in enumerate(C): w=.105*(1 if 0<j<8 else .55); gv+=[(c[0]+w*math.cos(b),c[1]+w*math.sin(b),c[2]) for b in np.linspace(0,2*math.pi,q+1)[:-1]]
    gf+=[(k+j*q+m,k+j*q+(m+1)%q,k+(j+1)*q+(m+1)%q,k+(j+1)*q+m) for j in range(8) for m in range(q)]+[tuple(k+m for m in range(q))[::-1],tuple(k+8*q+m for m in range(q))]
GB=Batch('glut',gv,gf,len(PX),glut)
# insulin receptor: two halves joined in an upside-down V, stalks through the membrane, enzyme parts inside
def blob(c,r,m,sq=(1,1,1),k=1): V,F=ball(26,16,1); V=A3(V); n=A3([noise.noise(Vector((p*1.8+k).tolist())) for p in V])[:,None]; return mesh('b',V*A3(sq)*r*(1+.22*n)+A3(c),F,m)
RO=[]
for i,(x,y) in enumerate(RX_):
    o=[]
    for s in(1,-1): o+=[blob((x+s*.34,y,1.12),.38,rec,(1,.9,1.25),i*3+s),blob((x+s*.20,y,1.78),.40,rec,(1.05,.9,1),i*5+s),blob((x+s*.42,y,.66),.22,rec,(1,1,1.4),i+s),blob((x+s*.36,y,-1.05),.34,rec,(1,.9,1.1),i*7+s)]; t_=Tube('st',6,rec,10); t_.set([(x+s*.42,y,z) for z in np.linspace(.8,-.8,6)],.13); o.append(t_.o)
    RO.append(o)
iv=[];if_=[]
for c,r in(((0,0,0),.17),((.20,.05,.06),.13),((-.17,.06,.10),.13),((.05,-.10,-.15),.13),((-.10,.0,.22),.11)): v_,f_=ball(12,8,r); k=len(iv); iv+=[tuple(A3(p)+A3(c)) for p in v_]; if_+=[tuple(q+k for q in g) for g in f_]
NI=10 if BAD else 12; IB=Batch('ins',iv,if_,NI,insm); ia=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NI)])
# glucose: six-sided ring with its side groups
def ringmesh():
    V=[];F=[]; t=np.linspace(0,2*math.pi,7)[:-1]; at=[(.17*math.cos(a),.17*math.sin(a),.02*(-1)**i,.078) for i,a in enumerate(t)]+[(.30*math.cos(a),.30*math.sin(a),.03*(-1)**i,.055) for i,a in enumerate(t[1:])]
    for x,y,z,r in at: v_,f_=ball(8,6,r); k=len(V); V+=[(a+x,b+y,c+z) for a,b,c in v_]; F+=[tuple(q+k for q in g) for g in f_]
    return V,F
NG=210 if BAD else 120; gv_,gf_=ringmesh(); GL=Batch('gluc',gv_,gf_,NG,gold); g0=A3([[rnd.uniform(-4.4,4.4),rnd.uniform(-.9,5.0),rnd.uniform(1.1,6.4)] for _ in range(NG)]); ga=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NG)]); gp=A3([rnd.random() for _ in range(NG)]); gs=[rnd.randrange(4) for _ in range(NG)]
VB=[blob((0,0,0),.74,ves,(1,1,1),9+i) for i in range(len(PX))]; NS=26; SB=Batch('sig',*ball(8,6,.075),NS,sig)
V_,F_=ball(60,24,1); V_=A3(V_); mesh('cy',[(-14,8.5,-9),(14,8.5,-9),(14,8.5,-.6),(-14,8.5,-.6)],[(0,1,2,3)],cyt,False)
for i in range(12): a=A3([rnd.uniform(-5,5),rnd.uniform(2.6,6),rnd.uniform(-5.5,-2.2)]); d=A3([rnd.uniform(-1,1),rnd.uniform(-.2,.2),rnd.uniform(-.5,.5)]); t_=Tube('ac',10,act,8); t_.set([a+d*s*5 for s in np.linspace(-1,1,10)],.055)
light((-5,-8,9),900,4,(1,.95,.9),(0,0,0)); light((6,-7,-3),330,4,(1,.65,.5),(0,1,-1)); light((3,7,6),900,4,(.45,.65,1),(0,0,.5)); BG.inputs['Color'].default_value=(.035,.006,.012,1) if not BAD else (.040,.006,.010,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.3
def ease(t,a,b): return sm(t,a,b)
if BAD: W0=EV['worse']; S0=EV['sugar']; DOCK=[(.15,.95),(.55,1.35)]; UP=[(1.5,3.0) if i==1 else (None if i not in(3,) else (2.4,4.2)) for i in range(len(PX))]
else: DOCK=[(-.35,.38),(-.15,.55)]; UP=[(.18+.09*i,.80+.09*i) for i in range(len(PX))]
def pose(t):
    u=t/T; z_=lambda x,y:zm(x,y,t); up=A3([[x,y,z_(x,y)+.47] for x,y in PTS]); dn=up-A3([0,0,.94]); L=np.concatenate([up,dn]); L[:,:2]+=.03*np.stack([np.sin(ph+t*2.1),np.cos(ph*1.3+t*1.8)],-1); HB.set(np.repeat(np.eye(3)[None],2*N,0),L); TB.set(np.concatenate([np.repeat(np.eye(3)[None],len(FRT),0),np.repeat(np.diag([1.,1.,-1.])[None],len(FRT),0)]),np.concatenate([L[FRT],L[[N+i for i in FRT]]]))
    st=[0 if q is None else ease(t,*q) for q in UP]; pos=[]
    for i,(x,y) in enumerate(PX): k=st[i]; rest=-2.55-.35*math.sin(i*2.3)+.10*math.sin(t*1.6+i); z=rest*(1-k)+z_(x,y)*k; pos.append((x,y,z)); VB[i].location=(x,y,z); VB[i].scale=(1,)*3; VB[i].hide_render=k>.93
    GB.set(A3([E(.15*(1-k)*math.sin(t+i),0,t*.25+i) for i,k in enumerate(st)]),A3(pos)); P(glut)['Emission Strength'].default_value=.10+.35*max(st)
    dk=[ease(t,*d) for d in DOCK]; X_=[]; 
    for i in range(NI):
        if i<2: x,y=RX_[i]; a=A3([x*.4+(-1)**i*.6,-.6,6.2]); b=A3([x,y-.30,2.28]); X_.append(a*(1-dk[i])+b*dk[i]+A3([.12*math.sin(t*3+i),0,.0])*(1-dk[i]))
        else: X_.append(A3([math.sin(i*2.4)*3.1,rnd2[i][0]*2-.4,2.9+rnd2[i][1]*3.0])+.25*A3([math.sin(t*1.3+i),math.cos(t*1.1+i*2),math.sin(t*1.7+i*3)]))
    IB.set(A3([E(*(ia[i]+t*(.9 if i>1 else .25)))*1.15 for i in range(NI)]),A3(X_)); P(rec)['Emission Strength'].default_value=.08+(.55 if not BAD else .55*(1-.85*sm(t,W0-.1,W0+.5)))*max(dk)*(.8+.2*math.sin(t*10))
    if BAD: w_=sm(t,W0-.1,W0+.5); P(rec)['Base Color'].default_value=(.42+.10*w_,.14-.05*w_,.72-.50*w_,1); P(rec)['Emission Color'].default_value=(.6+.4*w_,.2*(1-w_)+.05,1-.92*w_,1)
    # the message inside the cell, from the receptor to the waiting doors
    SL=[];SK=[]
    for j in range(NS):
        r=j%2; x,y=RX_[r]; tg=PX[(j//2)%len(PX)]; a0=(DOCK[r][1] if not BAD else DOCK[r][1])-.05; f=((t-a0)*(1.6 if not BAD else .8)-j*.045); f=f%1 if (not BAD and f>0) else f; on=(0<f<1) and (not BAD or j%5==0 or t<W0); s=max(0,min(1,f)); SL.append(A3([x,y,-1.3])*(1-s)+A3([tg[0],tg[1],-1.9])*s+A3([0,0,-.6*math.sin(math.pi*s)])); SK.append(1.0 if on else 1e-4)
    SB.set(np.eye(3)[None]*A3(SK)[:,None,None],A3(SL))
    # glucose: waits outside, streams through any open door
    G=[];K_=[]; op=[i for i in range(len(PX)) if st[i]>.9 and i<4]; grow=(.42+.58*sm(t,S0-1.0,T-.2)) if BAD else 1
    for j in range(NG):
        p=g0[j]+.22*A3([math.sin(t*1.4+ga[j,0]),math.cos(t*1.2+ga[j,1]),math.sin(t*1.1+ga[j,2])]); k=1.0
        if BAD: p=p.copy(); p[2]=1.0+(p[2]-1.0)*(1-.30*sm(t,S0-.6,T)); k=1.12 if gp[j]<grow else 1e-4
        i=gs[j]; t_op=(UP[i][1]-.05) if UP[i] else 99
        if gp[j]<(.72 if not BAD else .10) and t>t_op:
            f=(t-t_op)*(1.25 if not BAD else .55)-gp[j]*(1.05 if not BAD else 6); f=max(0,min(1,f)); x,y=PX[i]; a=p; b=A3([x,y,1.0]); c=A3([x,y,-1.0]); d=A3([x+math.sin(j)*1.6,y+math.cos(j)*.9-.4,-2.4-1.9*gp[(j*7)%NG]])
            p=a*(1-f/.35)+b*(f/.35) if f<.35 else b*(1-(f-.35)/.3)+c*((f-.35)/.3) if f<.65 else c*(1-(f-.65)/.35)+d*((f-.65)/.35)
        G.append(p); K_.append(k)
    GL.set(A3([E(*(ga[j]+t*.6))*K_[j] for j in range(NG)]),A3(G))
    if BAD: e=sm(t,S0-1.2,S0+.9); a=math.radians(-15+26*u); r=15.2-.6*u+1.0*e; aim((r*math.sin(a),-r*math.cos(a),2.6+1.9*e),(0,.3,.35+2.0*e))
    else: a=math.radians(-14+26*u); r=14.9-1.7*sm(u); aim((r*math.sin(a),-r*math.cos(a),3.1-.9*u),(0,.3,.35-.35*u))
    return dict(insL=A3(X_[0]),insR=A3(X_[1]),doorA=pos[1],doorB=pos[2],sugar=(0,0,3.6),inside=(0,0,-2.6),recL=(*RX_[0],1.5),recR=(*RX_[1],1.5))
rnd2=[(rnd.random(),rnd.random()) for _ in range(NI)]
run(pose)
