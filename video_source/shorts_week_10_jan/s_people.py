# b10 = the stroke signs (face, arm, speech) | e10 = a sudden faint
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CY=.98')].split('WDX=')[0]); S=SHOT; X=(1,0,0); Y_=(0,1,0); Z_=(0,0,1)
p=CAST[os.environ.get('WHO','oldm') if S=='b10' else 'girl'](); B=p.b; HERE=HERE0; FLR=B.floor
def blink(t,o=.7,pr=2.9): return max(0,1-abs(((t+o)%pr)-.1)/.09)
if S=='b10':
    BG.inputs['Color'].default_value=(.02,.06,.10,1); studio((.030,.115,.175),(.004,.018,.034),.60,(1.35,1.0)); L1=light((-1.5,-2.6,2.7),62,1.1,(1,.94,.87),(0,0,1.55)); L2=light((2.2,-1.8,1.7),26,1.2,(.66,.82,1),(0,0,1.45)); L3=light((1.2,2.0,2.6),70,.8,(.45,.70,1),(0,0,1.5)); L4=light((-1.6,1.8,2.2),46,.8,(1,.60,.42),(0,0,1.5)); L5=light((0,-2.6,.35),24,1.4,(.95,.95,1),(0,-.4,1.35))
    H0=B.a['regions']; V0=B.V; hy=B.J['head'][0]; # one-sided droop of the face: the person's left side
    side=lambda D,w=.10:(D*np.clip((V0[:,0]+w)/(2*w),0,1)[:,None]); od=B.delta; ddp=od({EXP+'mouth-depression':1.}); dop=od({EXP+'mouth-open':1.}); sl=od({EXP+'eye-left-slit':1.}) if False else od({EXP+'eye-left-closure':1.}); bd=od({EXP+'eyebrows-left-down':1.}); pul=od({EXP+'mouth-corner-puller':1.})
    # mouth corner found from the smile target: the point that moves most on the left
    q=np.where(V0[:,0]>.05)[0]; mc=V0[q[np.argmax(np.linalg.norm(pul[q],axis=1))]]; print('mouth corner',mc.round(3)); r2=((V0-mc)/A3([.24,.26,.30]))**2; sag=np.exp(-r2.sum(1))[:,None]*A3([.010,-.105,-.012]); ck=mc+A3([.12,.20,-.06]); r3=((V0-ck)/A3([.26,.24,.34]))**2; sag=sag+np.exp(-r3.sum(1))[:,None]*A3([.0,-.050,.0]); sag=side(sag,.12); DR=dict(d=0.,m=0.)
    def delta2(f): D=od(f); d=DR['d']; return D+d*(side(ddp)*.55+sag+side(sl)*.34+side(bd)*.75)+DR['m']*(dop*(1-.45*d*np.clip((V0[:,0]+.1)/.2,0,1)[:,None]))
    B.delta=delta2
if S=='e10':
    wl=mat('wall',(.46,.62,.66),.85,0,.12,40,bd=.004); fl=mat('floor',(.46,.30,.18),.38,.3,.2,18,bd=.004,col2=(.55,.37,.23),cs=5,stretch=(6,.6,1)); wh=mat('white',(.88,.89,.90),.4,.2); wdm=mat('wood',(.52,.33,.18),.45,.3,.2,20,bd=.004,stretch=(1,8,1)); leafm=mat('leaf',(.07,.26,.09),.5,.3); pot=mat('pot',(.85,.80,.72),.6,.1); BG.inputs['Color'].default_value=(.10,.13,.16,1)
    def box(x0,x1,y0,y1,z0,z1,m): return mesh('b',[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False)
    box(-5,5,-5,1.6,-.1,0,fl); box(-5,5,1.55,1.65,0,3.6,wl); box(-5,5,1.52,1.56,0,.11,wh); box(-1.55,-.65,1.10,1.54,.0,.74,wdm); box(-1.60,-.60,1.06,1.55,.74,.78,wh); [box(-1.50+.42*i,-1.12+.42*i,1.085,1.10,.08,.70,wh) for i in(0,1)]
    win=mat('win',(.7,.85,1),.3,0,emit=1.7,ec=(.78,.90,1)); box(.45,1.55,1.50,1.56,1.05,2.45,wh); box(.51,.985,1.485,1.50,1.11,2.39,win); box(1.015,1.49,1.485,1.50,1.11,2.39,win); vs=Lathe_=None
    vb,vf=ball(20,12,1); vb=A3(vb); rg=random.Random(4); mesh('pot',vb*A3([.10,.10,.12])+A3([-1.1,1.30,.88]),vf,pot)
    for i in range(26): a=rg.uniform(0,6.28); h=rg.uniform(.12,.42); q=Tube('lf',7,leafm,6); q.set([(-1.1+math.cos(a)*.24*u_**1.4,1.30+math.sin(a)*.18*u_**1.4,.95+h*u_*(1.25-.5*u_)) for u_ in np.linspace(0,1,7)],np.array([.006,.016,.024,.026,.022,.014,.003]))
    L1=light((-2.2,-3.0,3.4),190,1.8,(1,.93,.84),(0,0,.8)); L2=light((2.6,-2.6,2.2),70,1.8,(.70,.84,1),(0,0,.8)); L3=light((1.0,1.2,2.9),60,.9,(.85,.93,1),(0,0,.9))
def stand(t,sway=0.,arm=0.,sag_=0.):      # relaxed standing, person's own weight shifts a little
    G={}; br=math.sin(t*1.7)*.5; G['root']=axr(Y_,sway*.5); 
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr(Y_,sway*(.6+.1*i))@axr(X,1.0*i*.4+br*.3+sag_*(2+2.2*i))
    G['neck01']=axr(Y_,sway*.8)@axr(X,3+sag_*18); G['head']=axr(Y_,sway*1.2)@axr(Z_,3*math.sin(t*.8))@axr(X,1+sag_*26)
    for sd,sg in(('L',1),('R',-1)):
        B.aim(G,f'upperleg01.{sd}',(sg*.055,0,-1),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.03,.02,-1),0,f'foot.{sd}'); G[f'foot.{sd}']=axr(Z_,sg*8)
        B.aim(G,f'upperarm01.{sd}',(sg*.17,.03,-1),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(sg*.02,-.24,-1),0,f'wrist.{sd}'); hand(G,sd,(sg*.0,-.22,-1),(-sg,0,0)); fingers(G,sd,[16,20,24,28])
    return G
exec(_p[_p.index('def _hem'):_p.index('for p_,*_ in PPL: p_.lap')]); p.lap=_hem
KEYB=['root','spine05','spine04','spine03','spine02','spine01','neck01','head']+[f'{b}.{s}' for s in 'LR' for b in('upperleg01','lowerleg01','foot','upperarm01','lowerarm01','wrist')]
from mathutils import Quaternion
def mixG(Ga,Gb,k):      # turn every bone the short way from one pose to the next
    G={}
    for b in set(Ga)|set(Gb):
        if b=='_loc': continue
        if b in Ga and b in Gb: qa,qb=Matrix(Ga[b].tolist()).to_quaternion(),Matrix(Gb[b].tolist()).to_quaternion(); G[b]=A3(qa.slerp(qb,k).to_matrix())
        else: G[b]=(Ga if b in Ga else Gb)[b]
    G['_loc']=lerp(Ga.get('_loc',np.zeros(3)),Gb.get('_loc',np.zeros(3)),k); return G
def pose_b10(t):
    fa,ar,sp,ca=EV['face'],EV['arm'],EV['speech'],EV['call']; up=sm(t,ar-.62,ar-.02)*(1-sm(t,sp+.30,sp+.95)); dr=sm(t,ar-.02,ar+.60); G=stand(t,.6*math.sin(t*.9)); G['head']=axr(Y_,-2.5*sm(t,fa-.2,fa+.3))@axr(Z_,3*math.sin(t*.9))@axr(X,0)
    for sd,sg in(('L',1),('R',-1)):
        w=dr if sd=='L' else 0.; e=-.06-.86*w; u_=lerp((sg*.17,.03,-1),(sg*(.20+.10*w),-.93,e+.02*math.sin(t*5+sg)*(1-w)),up); u_=u_/np.linalg.norm(u_); f_=lerp((sg*.02,-.24,-1),(sg*(.02-.03*w),-1.,-.02-.85*w),up); f_=f_/np.linalg.norm(f_)
        B.aim(G,f'upperarm01.{sd}',u_,0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',f_,0,f'wrist.{sd}'); hand(G,sd,lerp((0,-.22,-1),f_+A3([0,0,-.25*w]),up),lerp((-sg,0,0),(-sg*.5*w,.1,1.),up)); fingers(G,sd,list(lerp([16,20,24,28],[5+24*w,6+26*w,7+28*w,9+30*w],up)))
    return G
if S=='e10':
    G0=stand(0.); G1=stand(0.,2.,0.,.8)
    H0=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2
    def low(fr,kn,ln,rl,arms,hd):      # hips flexed fr, knees bent kn, trunk leaning ln, whole body rolled rl degrees to the left side
        G={}; G['root']=axr(X,ln*.45)
        for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr(X,ln*(.5+.13*i))
        G['neck01']=axr(X,ln*1.0+hd*.5); G['head']=axr(X,ln*1.0+hd)
        for sd,sg in(('L',1),('R',-1)):
            a,b=math.radians(fr+(6 if sd=='R' else -6)),math.radians(fr+(6 if sd=='R' else -6)-kn+(8 if sd=='R' else 0)); B.aim(G,f'upperleg01.{sd}',(sg*.10,-math.sin(a),-math.cos(a)),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.02,-math.sin(b),-math.cos(b)),0,f'foot.{sd}'); G[f'foot.{sd}']=axr(X,-math.degrees(b)*1.+20)
            q=arms[sd]; B.aim(G,f'upperarm01.{sd}',q[0],0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',q[1],0,f'wrist.{sd}'); hand(G,sd,q[1],q[2]); fingers(G,sd,[18,24,28,32])
        Rg=axr(Y_,rl); return {b:Rg@m for b,m in G.items()}
    AR=dict(L=((.35,-.35,-.85),(.15,-.55,-.80),(-1,0,0)),R=((-.30,-.25,-.90),(-.05,-.50,-.85),(1,0,0))); G2=low(38,82,16,10,AR,14); G3=low(82,138,22,34,dict(L=((.65,-.35,-.60),(.55,-.55,-.55),(0,0,-1)),R=((-.25,-.45,-.85),(.30,-.60,-.70),(1,0,0))),22)
    G4=low(76,104,20,87,dict(L=((-.10,-.88,.10),(-.06,-.75,.62),(0,0,1)),R=((-.02,-.86,-.45),(.42,-.72,-.10),(1,0,0))),16); CA=[0.]
def pose(t):
    u=t/T; LB={}
    if S=='b10':
        fa,ar,sp,ca=EV['face'],EV['arm'],EV['speech'],EV['call']; DR['d']=sm(t,fa-.15,fa+.40); tk=sm(t,sp-.45,sp-.15)*(1-sm(t,ca+.9,ca+1.3)); DR['m']=tk*max(0,.30+.42*math.sin(t*15)*math.sin(t*6.1)); G=pose_b10(t); bl=blink(t); R,P_=p.update(G,{EXP+'eye-left-closure':bl*.7,EXP+'eye-right-closure':bl,EXP+'eyebrows-left-inner-up':.0,EXP+'eyebrows-right-inner-up':.35*sm(t,fa,fa+.6)}); h=A3(P_['head']); fc=h+A3([0,-.09,.075]); LB.update(face=fc,mouth=h+A3([.02,-.12,.025]),hl=A3(P_['wrist.L']),hr=A3(P_['wrist.R']))
        w1=sm(t,ar-.70,ar-.05); w2=sm(t,sp-.35,sp+.15); w3=sm(t,ca-.25,ca+.35); d=1.16-.26*sm(t,0,fa); d=d+(2.75-d)*w1; d=d+(.92-d)*w2; d=d+(1.30-d)*w3; tg=lerp(fc+A3([0,.05,-.075]),(0,-.10,h[2]-.27),w1); tg=lerp(tg,fc+A3([0,.05,-.085]),w2); tg=lerp(tg,fc+A3([0,.05,-.12]),w3); az=math.radians(-12+20*sm(t,0,ar)-10*w2+6*w3+2*math.sin(t*1.1)); aim((tg[0]+d*math.sin(az),tg[1]-d*math.cos(az),tg[2]+.03),tg,50)
    if S=='e10':
        f0=EV['faint']-.30; sw=2.2*math.sin(t*2.6+.4)*(1-sm(t,f0,f0+.3)); k1=sm(t,f0-.55,f0); a1=min(1,max(0,(t-f0)/.34))**1.6; a2=min(1,max(0,(t-f0-.34)/.24)); a3=sm(t,f0+.55,f0+1.02)**.85 if t>f0+.55 else 0.
        G=mixG(stand(t,sw),stand(t,sw+3.0,0,1.),k1); G=mixG(G,G2,a1) if a1>0 else G; G=mixG(G,G3,a2) if a2>0 else G; G=mixG(G,G4,a3) if a3>0 else G; G['_loc']=A3([.10*a1+.06*a2+.26*a3,-.02*a1+.02*a2,0])
        ec=max(blink(t),sm(t,f0-.25,f0+.10)); R,P_=p.update(G,{EXP+'eye-left-closure':ec,EXP+'eye-right-closure':ec,EXP+'mouth-open':.10*sm(t,f0,f0+.4)}); z=1e9
        for o in p.obs:
            if o.data.vertices: c_=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',c_); z=min(z,float(c_[2::3].min()))
        if a3>0: c_=np.concatenate([np.array([v.co[2] for v in o.data.vertices]) for o,q in p.po if q['kind']=='outfit']); z=z*(1-a3)+a3*max(z,float(np.quantile(c_,.04)))
        for o in p.obs: o.location.z=-z+.002
        o3=A3([0,0,-z]); ch=A3(P_['spine01'])+o3; hd=A3(P_['head'])+o3; fl_=sm(t,f0+.02,f0+.95); az=math.radians(-24+8*sm(u)+34*fl_); d=3.75-.35*sm(t,0,f0)-.35*fl_-.45*sm(t,f0+.9,T); tg=lerp((0,-.05,.86),(.56,-.26,.22),fl_); zc=1.10+.35*fl_; ro=5*math.sin(min(1,max(0,(t-f0+.35)/.9))*math.pi); aim((tg[0]+d*math.sin(az),tg[1]-d*math.cos(az),zc),tg,46); co.rotation_euler.rotate_axis('Z',math.radians(ro)); LB.update(head=hd,chest=ch+A3([0,-.10,0]))
    return LB
run(pose)
