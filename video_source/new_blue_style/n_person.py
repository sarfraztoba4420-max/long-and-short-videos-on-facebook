exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CAST=dict(')]); X_=(1,0,0); Y_=(0,1,0); Z_=(0,0,1)
# one person on blue. EV m: stand (gets up from a chair, sways) | walk (brisk walk, turned) | crunch | legsup | waist (tape round the bare waist) | lift (dumbbells)
MD=EV['m']; CM=EV['cam']; NK=MD=='waist'
W_=dict(man=('male','caucasian','middleage',.38,'male_casualsuit06','short02','shoes04',(.17,.10,.06),dict(mu=.1,we=.12,tex='m_navy.png')),woman=('female','african','middleage',.36,'female_casualsuit01','ponytail01','shoes04',(.06,.045,.04),dict(we=.15,ht=.1,tex='f_coral.png')),old=('male','caucasian','old',.70,'male_casualsuit06','short01','shoes04',(.55,.53,.50),dict(we=.2,tex='m_red.png')),oldn=('male','asian','old',.82,'male_casualsuit06','short01','shoes04',(.60,.59,.57),dict(we=.18,tex='m_navy.png')))[EV.get('who','man')]
if NK: M_=Person(Body(macro('male','caucasian',old=.42,muscle=.05,weight=.62),outfit=None,hair='short02',shoes=None,skin='middleage_caucasian_male'),{'body':mat('sk',(.60,.30,.17),.46,.15,0,col2=(.66,.35,.21),cs=6)})
else: M_=who(*W_[:7],dye=W_[7],**W_[8])
B=M_.b; hip0,kn0,an0=(B.J[f'{b}.L'][0] for b in('upperleg01','lowerleg01','foot')); L1=np.linalg.norm(kn0-hip0); L2=np.linalg.norm(an0-kn0); chb=mat('ch',(.90,.90,.90),.3,.6); chl=metal(mat('cl',(.6,.62,.66),.2,0)); keyl((0,0,1.0),.60,.95)
def view(t,off=(0,0,0)): orb(*[float(smk(t,[(a,b[i]) for a,b in CM])) for i in range(3)],(smk(t,[(a,b[3]) for a,b in CM])+A3(off)).tolist(),50)
def rest(G,t,lean=0.,head=0.,R0=None):
    R0=np.eye(3) if R0 is None else R0
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=R0@axr(X_,lean*(i+1)/5+.35*math.sin(t*1.5)*(i>2))
    G['neck01']=R0@axr(X_,lean*.8+head*.4); G['head']=R0@axr(Z_,2*math.sin(t*.8))@axr(X_,lean*.45+head)
def fc(t,wor=0.,sm_=.1,cl=0.): bl=max(cl,1-abs((t%3.1)-.1)/.09); return {EXP+'eye-left-closure':max(0,bl),EXP+'eye-right-closure':max(0,bl),EXP+'mouth-corner-puller':sm_,EXP+'eyebrows-left-inner-up':wor,EXP+'eyebrows-right-inner-up':wor}
if MD=='stand':
    SH=.47; bx=lambda s,l:rbox(s,chb,.02,l); ch=empty((bx((.46,.44,.05),(0,.05,SH-.12)),bx((.46,.05,.50),(0,.28,SH+.24)),*[rbox((.035,.035,SH-.14),chl,.008,(x,y,(SH-.14)/2)) for x in(-.2,.2) for y in(-.14,.25)])); TU=EV.get('turn',35)
    def pose(t):
        u=sm(t,EV['up'],EV['up']+EV.get('ud',.85)); sw=sm(t,EV.get('sway',9),EV.get('sway',9)+.5); th=math.radians(92*(1-u)+2); sh=math.radians(8*(1-u)); lean=34*math.sin(math.pi*min(1,u*1.05))*(u<1)+3+3*sw*math.sin(t*3.2); G={'root':axr(X_,lean*.25)@axr(Y_,2.5*sw*math.sin(t*2.6))}; rest(G,t,lean,head=(12*sw if sw else -lean*.3))
        for sd,sg in(('L',1),('R',-1)): B.aim(G,f'upperleg01.{sd}',(sg*.10,-math.sin(th),-math.cos(th)),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.02,math.sin(sh),-math.cos(sh)),0,f'foot.{sd}'); G[f'foot.{sd}']=axr(Z_,sg*8)
        for sd,sg in(('L',1),('R',-1)):
            if sd=='R' and sw>0: a=lerp((sg*.22,-.12,-1),(sg*.55,-.72,-.10),sw); b=lerp((sg*.02,-.45,-1),(-sg*.10,-.30,1.),sw)
            else: a=lerp((sg*.18,-.45,-1),(sg*.22,-.05,-1),u); b=lerp((-sg*.05,-1,-.25),(sg*.04,-.25,-1),u)
            B.aim(G,f'upperarm01.{sd}',tuple(a),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',tuple(b),0,f'wrist.{sd}'); hand(G,sd,b/np.linalg.norm(b)+A3([0,0,.0]),(-sg,.12,0) if not(sd=='R' and sw>.3) else (0,1,.1)); fingers(G,sd,[14,17,20,24])
        R,P_=B.skel(G); f=(P_['foot.L']+P_['foot.R'])/2; G['_loc']=A3([-f[0],-.30-f[1]+ (0),-f[2]+an0[2]-B.floor]); 
        if sw>0: B.ik(G,'upperarm01.R','lowerarm01.R','wrist.R',lerp(B.skel(G)[1]['wrist.R'],B.skel(G)[1]['head']+A3([-.10,-.20,.075]),sw),tuple(EV.get('pole',(-1,-.2,-.6)))); hand(G,'R',(.75,-.05,.55),(0,1,.1)); fingers(G,'R',[16,20,24,28])
        cp=sm(t,EV['chest'],EV['chest']+.42) if 'chest' in EV else 0
        if cp>0:      # the hand leaves the head and is pressed flat on the breastbone
            q0=B.skel(G)[1]; h0=q0['head']+A3([-.10,-.20,.075]); c0=q0['spine01']+A3(EV.get('cpos',[-.085,-.20,-.02])); w0=h0*(1-cp)+c0*cp+A3([-.04,-.10,0])*math.sin(math.pi*cp)
            B.aim(G,'upperarm01.R',tuple(lerp((-.55,-.72,-.10),(-.62,-.30,-1),cp)),0,'lowerarm01.R'); B.aim(G,'lowerarm01.R',tuple(lerp((.10,-.30,1.),(.75,-.45,.35),cp)),0,'wrist.R'); B.ik(G,'upperarm01.R','lowerarm01.R','wrist.R',w0,tuple(lerp(EV.get('pole',(-1,-.2,-.6)),(-1,.1,-.8),cp))); hand(G,'R',tuple(lerp((.75,-.05,.55),(1,.0,.16),cp)),(0,1,.05)); fingers(G,'R',[8,10,12,16])
        R,P_=M_.update(G,fc(t,.7*sw,0,sw*.75)); view(t); return dict(head=P_['head']+A3([0,-.05,.12]),feet=(0,-.3,.05),leg=P_['lowerleg01.L'],chest=P_['spine02']+A3([0,-.15,0]))
if MD in('walk','lift'):
    _g=np.linspace(0,1,201)
    def _s(k,v):
        k=np.array(k)/100; y=np.interp(_g,k,v)
        for _ in range(60): y[:-1]=(np.roll(y[:-1],1)+2*y[:-1]+np.roll(y[:-1],-1))/4; y[-1]=y[0]
        return y
    hipc=_s([0,10,30,50,60,72,86,100],[31,28,6,-16,-6,20,34,31]); knec=_s([0,14,38,50,62,73,86,96,100],[5,17,5,12,40,62,34,4,5]); ankc=_s([0,7,20,42,52,63,76,100],[0,6,-2,-10,-2,19,2,0]); I_=lambda y,x:float(np.interp(x%1,_g,y)); DB=[]
    if MD=='lift':
        dm=mat('dm',(.03,.035,.05),.35,.4)
        for _ in(0,1): h=lathe([(0,-.09),(.014,-.09),(.014,.09),(0,.09)],chrome(),16); d=[lathe([(0,-.035),(.055,-.035),(.062,-.025),(.062,.025),(.055,.035),(0,.035)],dm,8) for _ in(0,1)]; [setattr(q,'location',(0,0,z)) for q,z in zip(d,(-.105,.105))]; DB.append(empty((h,*d)))
    TU=EV.get('turn',38)
    def pose(t):
        ph=t/EV.get('cy',.92); G={'root':axr(X_,3) if MD=='walk' else np.eye(3)}; rest(G,t,4 if MD=='walk' else 1,head=-3); LP={}
        for sd,sg,o in(('L',1,0),('R',-1,.5)):
            if MD=='walk': h,k,a=math.radians(I_(hipc,ph+o)),math.radians(I_(knec,ph+o)),I_(ankc,ph+o); s=h-k; B.aim(G,f'upperleg01.{sd}',(sg*.02,-math.sin(h),-math.cos(h)),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(-sg*.01,-math.sin(s),-math.cos(s)),0,f'foot.{sd}'); G[f'foot.{sd}']=axr(X_,math.degrees(s)*-1*-1*(-1)+a*1.0) if False else axr(X_,-math.degrees(s)*1.0+a)@axr(Z_,sg*5); w=-math.radians(30*math.cos(2*math.pi*(ph+o)))-.0; B.aim(G,f'upperarm01.{sd}',(sg*.17,-math.sin(w)+.05,-math.cos(w)),0,f'lowerarm01.{sd}'); e=w+math.radians(38); B.aim(G,f'lowerarm01.{sd}',(-sg*.05,-math.sin(e),-math.cos(e)),0,f'wrist.{sd}'); hand(G,sd,A3([0,-math.sin(e),-math.cos(e)]),(-sg,.0,.1)); fingers(G,sd,[30,36,40,44])
            else:
                B.aim(G,f'upperleg01.{sd}',(sg*.10,0,-1),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.02,0,-1),0,f'foot.{sd}'); G[f'foot.{sd}']=axr(Z_,sg*8); c=.5-.5*math.cos(2*math.pi*(t*.62+(0 if sd=='L' else .5))); e=math.radians(12+120*c); B.aim(G,f'upperarm01.{sd}',(sg*.16,-.10-.10*c,-1),0,f'lowerarm01.{sd}'); d=A3([0,-math.sin(e),-math.cos(e)]); B.aim(G,f'lowerarm01.{sd}',tuple(d),0,f'wrist.{sd}'); hand(G,sd,d,A3([0,-math.cos(e),math.sin(e)])); fingers(G,sd,[62,70,74,78],20.)
        R0=axr(Z_,TU); G={k:R0@v for k,v in G.items()}; R,P_=B.skel(G); z=min((P_[f'foot.{s}']+R[f'foot.{s}']@(A3([0,y,B.floor])-A3([0,an0[1]*0,an0[2]])))[2] for s in('L','R') for y in(-.17,.02)); G['_loc']=A3([0,0,-z]) if MD=='walk' else A3([0,0,-B.floor]); R,P_=M_.update(G,fc(t,0,.35))
        for q,sd in zip(DB,('L','R')): w=P_[f'wrist.{sd}']; f=P_[f'finger3-2.{sd}'] if f'finger3-2.{sd}' in P_ else w; ax_=R0@A3([1,0,0]); q.location=tuple(w*.25+f*.75+(R[f'wrist.{sd}']@A3([0,0,0]))); q.rotation_euler=Vector(tuple(ax_)).to_track_quat('Z','Y').to_euler()
        view(t); return dict(head=P_['head']+A3([0,0,.2]),leg=P_['lowerleg01.L'],arm=P_['wrist.L'])
if MD=='breath':
    cb=clay('co_c',(.05,.05,.06),.25,.8); ob_=clay('co_o','btn',.18,.9,emit=.15); v,f=ball(12,9,1); V=A3(v); n=EV.get('n',260); BC=Batch('bc',V*.0125,f,n,cb); BO1=Batch('bo',np.concatenate([V*.0112+A3([.0195,0,0]),V*.0112-A3([.0195,0,0])]),f+[tuple(i+len(v) for i in q) for q in f],n,ob_); g=np.random.default_rng(5); Q=g.random((n,8)); nw=EV.get('nw',0); WB=Balls(max(nw,1),clay('wat','water',.08,1.,emit=.3),1.,(12,9)); WQ=g.random((max(nw,1),8)); PE=EV.get('per',2.4); TU=EV.get('turn',62)
    def cloud(Q,t,mo,fw):      # each molecule leaves the mouth during a breath out, then drifts
        cy=np.floor(Q[:,0]*4)-1; t0=(cy)*PE+EV.get('t0',.35)+Q[:,1]*PE*.48; age=(t-t0)%(4*PE); on=(t-t0>=0)|(EV.get('pre',1)>0); u=age; sp=(.95+.5*Q[:,2])*(1-np.exp(-u*1.6))/1.6; sd=np.cross(fw,(0,0,1)); X=mo+fw*sp[:,None]*1.0+sd*((Q[:,3]-.5)*.55*sp)[:,None]+A3([0,0,1])*((Q[:,4]-.42)*.55*sp+.05*u)[:,None]; return X,np.where(on,np.clip(u*7,0,1)*np.clip((2.9-u)*1.4,0,1),0)
    def pose(t):
        G={'root':np.eye(3)}; ph=((t-EV.get('t0',.35))%PE)/PE; ex=sm(ph,0,.06)*(1-sm(ph,.42,.56)); inh=sm(ph,.55,.95); rest(G,t,1.2*(inh-ex),head=-2-3*inh+2*ex)
        for sd,sg in(('L',1),('R',-1)): B.aim(G,f'upperarm01.{sd}',(sg*.19,.04,-1),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(sg*.05,-.20,-1),0,f'wrist.{sd}'); hand(G,sd,(-sg*.02,-.14,-1),(-sg,.12,0)); fingers(G,sd,[14,17,20,24])
        R0=axr(Z_,TU); G={k:R0@v for k,v in G.items()}; G['_loc']=A3([0,0,-B.floor]); e=fc(t,0,.05); e[EXP+'mouth-open']=.42*ex; R,P_=M_.update(G,e); fw=R['head']@A3([0,-1,0]); fw=fw/np.linalg.norm(fw); mo=P_['head']+R['head']@A3([0,-.125,EV.get('mz',.018)]); X,s=cloud(Q,t,mo,fw); Rk=rots(Q[:,5:7]*6+t*1.8)*np.maximum(s,1e-5)[:,None,None]*EV.get('ms',1.); BC.set(Rk,X); BO1.set(Rk,X)
        if nw: X,s=cloud(WQ,t,mo,fw); WB.set(X,.013*s*EV.get('ms',1.))
        if not nw: WB.set(np.zeros((1,3))+A3([0,0,-50]),np.zeros(1))
        view(t); return dict(mouth=mo,cloud=mo+fw*.42,head=P_['head']+A3([0,0,.2]))
if MD in('crunch','legsup'):
    RL=axr(Z_,90)@axr(X_,-90); mt=rbox((2.1,.75,.035),mat('mat',(.02,.55,.60),.6,.1) if False else clay('matt','teal',.5,.2),.015,(0,0,.018)); WG=rbox((.62,.60,.42),clay('cush','purple',.45,.3),.07,(.52,0,.25),seg=5) if MD=='legsup' else None
    def pose(t):
        c=(.5-.5*math.cos(2*math.pi*t*.75)) if MD=='crunch' else 0; G={'root':RL}; 
        for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=RL@axr(X_,c*34*(i+1)/5+.6*math.sin(t*1.6)*(i>2))
        G['neck01']=RL@axr(X_,c*42); G['head']=RL@axr(X_,c*46+(4 if MD=='legsup' else 0)); rs=sm(t,EV.get('rise',0),EV.get('rise',0)+1.0) if MD=='legsup' else 0
        for sd,sg in(('L',1),('R',-1)):
            y=-sg*.06
            if MD=='crunch': B.aim(G,f'upperleg01.{sd}',(.62,y,.80),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(.42,0,-.90),0,f'foot.{sd}'); G[f'foot.{sd}']=axr(Z_,90); el=RL@axr(X_,c*40); B.aim(G,f'upperarm01.{sd}',tuple(el@A3([sg*.75,-.25,.45])),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',tuple(el@A3([-sg*.62,-.05,.62])),0,f'wrist.{sd}'); hand(G,sd,el@A3([-sg*.7,.1,.5]),el@A3([0,-1,0])); fingers(G,sd,[10,12,14,16])
            else: u1=lerp((.99,y,.02),(.72,y,.70),rs); u2=lerp((1,0,-.02),(1,0,.10),rs); B.aim(G,f'upperleg01.{sd}',tuple(u1),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',tuple(u2),0,f'foot.{sd}'); G[f'foot.{sd}']=RL@axr(X_,-math.degrees(math.atan2(u2[2],u2[0])))@axr(X_,14*0); B.aim(G,f'upperarm01.{sd}',(.9,-sg*.38,-.02),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(.95,-sg*.10,.02),0,f'wrist.{sd}'); hand(G,sd,(1,0,0),(0,0,-1) if False else (0,sg*.2,-1)); fingers(G,sd,[12,14,16,20])
        R,P_=B.skel(G); p=P_['upperleg01.L']; G['_loc']=A3([-p[0]-.05,-(P_['upperleg01.L'][1]+P_['upperleg01.R'][1])/2,.145-p[2]]); 
        if WG: WG.location=(.62,0,.02+.24*rs-.24*(1-rs)); WG.scale=(1,1,max(.02,rs))
        R,P_=M_.update(G,fc(t,0,.25)); view(t); return dict(belly=(-.25,0,.32),feet=P_['foot.L'],head=P_['head'])
if MD=='waist':
    V0=toB(B.V); zw=EV.get('z',1.05)+B.floor; wz=B.J['spine05'][0][2]; print('waist guess',wz,'hip',hip0,'floor',B.floor); q=V0[(np.abs(V0[:,2]-zw)<.03)&(np.abs(V0[:,0])<.26)&(B.a['regions']!=255)]; c=(q.max(0)+q.min(0))/2; an=np.arctan2(q[:,1]-c[1],q[:,0]-c[0]); rr=np.hypot(q[:,0]-c[0],q[:,1]-c[1]); a=np.linspace(-np.pi,np.pi,161); od=np.argsort(an); r=np.interp(a,np.r_[an[od]-2*np.pi,an[od],an[od]+2*np.pi],np.tile(rr[od],3)); r=np.convolve(np.r_[r[-9:-1],r,r[1:9]],np.ones(17)/17,'valid')+.007
    y=clay('tp',(1,.62,.02),.4,.4); d=clay('tpd','dark',.6,0); TP=mesh('tape',np.zeros((322,3)),[(i,i+1,161+i+1,161+i) for i in range(160)],y); md=TP.modifiers.new('s','SOLIDIFY'); md.thickness=.003; tk=[]; TK=mesh('tk',np.zeros((4*80,3)),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(80)],d); GL=glow((1,.05,.02)); 
    sh=clay('shr',(.05,.09,.22),.8,0,.3,40,bd=.003)
    fv=B.a['faceVerts'].reshape(-1,4); reg=B.a['regions']!=255; ok=reg&(V0[:,2]-B.floor<EV.get('belt',.985))&(V0[:,2]-B.floor>.52)&(np.abs(V0[:,0])<.30); F=fv[ok[fv].all(1)]; u=np.unique(F); ix=-np.ones(len(V0),int); ix[u]=np.arange(len(u)); F=ix[F]; S0=V0[u]; S1=S0.copy(); e_=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]),1),axis=0); dg=np.zeros(len(S0)); np.add.at(dg,e_[:,0],1); np.add.at(dg,e_[:,1],1)
    for _ in range(9): w_=np.zeros_like(S1); np.add.at(w_,e_[:,0],S1[e_[:,1]]); np.add.at(w_,e_[:,1],S1[e_[:,0]]); S1=S1*.4+.6*w_/dg[:,None]; S1[:,2]=S0[:,2]
    nn=vnorm(S1,F); nn*=np.sign((nn*(S1-S1.mean(0))).sum()); SO=mesh('shorts',S1+nn*.026-A3([0,0,B.floor]),F.tolist(),sh); md2=SO.modifiers.new('s','SUBSURF'); md2.levels=md2.render_levels=2; ms=M_.body.modifiers.new('s','SUBSURF'); ms.levels=ms.render_levels=1
    def pose(t):
        G={'root':np.eye(3)}; 
        for sd,sg in(('L',1),('R',-1)): B.aim(G,f'upperarm01.{sd}',(sg*.62,.04,-1),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(sg*.30,-.20,-1),0,f'wrist.{sd}'); hand(G,sd,(sg*.2,-.14,-1),(-sg,.12,0)); fingers(G,sd,[14,17,20,24])
        G['_loc']=A3([0,0,-B.floor]); M_.update(G,fc(t)); u=sm(t,EV['wrap'],EV['wrap']+1.0); br=1+.006*math.sin(t*2); z=zw-B.floor; aa=-np.pi/2+(a)*u; ri=np.interp((aa+np.pi)%(2*np.pi)-np.pi,a,r)*br+.003; Pp=np.stack([c[0]+ri*np.cos(aa),c[1]+ri*np.sin(aa)],1); setv(TP,np.concatenate([np.c_[Pp,np.full(161,z-.013)],np.c_[Pp,np.full(161,z+.013)]]))
        i=np.linspace(1,159,80).astype(int); p=Pp[i]; T2=np.gradient(Pp,axis=0)[i]; T2/=np.linalg.norm(T2,axis=1)[:,None]+1e-9; N2_=np.stack([T2[:,1],-T2[:,0]],1); h=np.where(np.arange(80)%5==0,.016,.009); q=p+N2_*.0025; tkv=np.stack([np.c_[q-T2*.0009,z-.013+0*h],np.c_[q+T2*.0009,z-.013+0*h],np.c_[q+T2*.0009,z-.013+h],np.c_[q-T2*.0009,z-.013+h]],1); setv(TK,tkv.reshape(-1,3)); view(t); return dict(waist=(0,c[1]-r.max(),z),l=(c[0]+r[80]*1.0,c[1],z))
run(pose)
