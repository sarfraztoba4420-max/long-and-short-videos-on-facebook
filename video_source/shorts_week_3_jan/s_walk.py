# a woman walking through a park (shared walking scene, tall frame)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')] if 'def lapfix' in _src else _src[_src.index('def palm(side)'):_src.index('def pose(')])
EXP='expression/units/caucasian/'
def who(sex,race,agek,old,outfit,hair,shoes,dye=None,eyes='brown',mu=0,we=0,ht=0,brows='eyebrow001',tex=None):
    b=Body(macro(sex,race,old=old,muscle=mu,weight=we,height=ht),outfit=outfit,hair=hair,shoes=shoes,skin=f'{agek}_{race}_{sex}',eyes=eyes,brows=brows); m={}
    if dye: f=f'hair_{hair}_dye.png'; m['hair']=tmat('hair',f if os.path.exists(T_+f) else f.replace('.png','.jpg'),alpha=True,rough=.6,spec=.3,col=dye)
    if tex: m['outfit']=tmat('cloth',HERE+'tex/'+tex,rough=.85,spec=.15,sheen=.2)
    return Person(b,m)
T_=A+'textures/'
T_=A+'textures/'
SH=SHOT; SHOT='walk'
if SHOT=='walk':
    p=who('female','african','middleage',.35,'female_casualsuit01','ponytail01','shoes03',we=.15,ht=.1,dye=(.12,.08,.06),tex='f_coral.png'); B=p.b; CY=.98
    KY=lambda k,v:(lambda x:np.interp(x%1,_g,_s(k,v)))
    _g=np.linspace(0,1,201)
    def _s(k,v):
        k=np.array(k)/100; y=np.interp(_g,k,v); 
        for _ in range(60): y[:-1]=(np.roll(y[:-1],1)+2*y[:-1]+np.roll(y[:-1],-1))/4; y[-1]=y[0]
        return y
    hip=_s([0,10,30,50,60,72,86,100],[31,28,6,-16,-6,20,34,31]); kne=_s([0,14,38,50,62,73,86,96,100],[5,17,5,12,40,62,34,4,5]); ank=_s([0,7,20,42,52,63,76,100],[0,6,-2,-10,-2,19,2,0]); I_=lambda y,x:float(np.interp(x%1,_g,y))
    legs=[]
    def gait(t):
        G={}; X=(1,0,0); ph=t/CY; G['root']=axr((0,0,1),-5*math.cos(2*math.pi*ph))@axr(X,3); 
        for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr((0,0,1),-(2.6-2.8*i)*math.cos(2*math.pi*ph))@axr(X,3.0)
        G['neck01']=axr(X,2); G['head']=axr((0,0,1),2*math.sin(t*.9))@axr(X,-1); ft=[]
        for sd,sg,q in(('L',1,0),('R',-1,.5)):
            h,k,a=(I_(y,ph+q) for y in(hip,kne,ank)); hr=math.radians(h); kr=math.radians(h-k); B.aim(G,f'upperleg01.{sd}',(sg*.03,-math.sin(hr),-math.cos(hr)),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(-sg*.02,-math.sin(kr),-math.cos(kr)),0,f'foot.{sd}'); G[f'foot.{sd}']=axr((0,0,1),sg*5)@axr(X,-(h-k)*1.0+a+ (0))
            G[f'toe1-1.{sd}']=G[f'foot.{sd}'] if False else G[f'foot.{sd}']; s=math.cos(2*math.pi*(ph+q-.03)); ua=math.radians(-4-22*s*-1*-1); B.aim(G,f'upperarm01.{sd}',(sg*.17,-math.sin(math.radians(24*-s+2)),-math.cos(math.radians(24*-s+2))),0,f'lowerarm01.{sd}'); e=math.radians(24*-s+2+38+12*-s); B.aim(G,f'lowerarm01.{sd}',(-sg*.05,-math.sin(e),-math.cos(e)),0,f'wrist.{sd}'); d=A3([-sg*.10,-math.sin(e),-math.cos(e)]); hand(G,sd,d,A3([-sg,.05,0])); fingers(G,sd,[32,36,40,44])
        return G
    foot=[(b,A3(B.J[f'foot.{sd}'][0])) for sd in 'LR' for b in(f'foot.{sd}',)]; sole=[np.where((B.W[:13380][:,[i for n,i in B.bi.items() if (n.startswith('foot') or n.startswith('toe')) and n.endswith(sd)]].sum(1)>.6))[0] for sd in 'LR']; gm=[p_ for p_ in p.b.parts if p_['kind']=='shoes']; sh_=.022
    def ground(G):
        R,P_=B.skel(G); X=B.B[:13380]; z=[]; 
        for s,sd in zip(sole,'LR'): Q=(X[s]-B.J[f'foot.{sd}'][0])@R[f'foot.{sd}'].T+P_[f'foot.{sd}']; k=np.argmin(Q[:,2]); z.append((Q[:,2].min(),Q[k,1]))
        return min(z)
    gz=[]; N_=54
    for i in range(N_): gz.append(ground(gait(i/N_*CY)))
    dy=[(gz[(i+1)%N_][1]-gz[i][1])/(CY/N_) for i in range(N_)]; v=float(np.median(dy)); print('ground speed m/s',round(v,2))
    grass=mat('grass',(.09,.26,.05),.9,0,.6,9,bd=.05,col2=(.14,.33,.07),cs=2.5); path=mat('path',(.55,.46,.36),.9,0,.35,40,bd=.01,col2=(.48,.40,.31),cs=6); trunk=mat('trunk',(.18,.10,.05),.9,0,.8,12,bd=.03,stretch=(1,1,.25)); lv=[mat('l%d'%i,c,.7,.1,.9,3.5,bd=.25,col2=tuple(x*.6 for x in c),cs=2.2) for i,c in enumerate(((.16,.36,.07),(.24,.40,.07),(.10,.29,.08)))]; hillm=mat('hill',(.16,.34,.16),1,0,.4,2,bd=.2)
    PG=mesh('grass',[(-40,-60,-.02),(40,-60,-.02),(40,60,-.02),(-40,60,-.02)],[(0,1,2,3)],grass); PT=mesh('path',[(-1.05,-60,0),(1.05,-60,0),(1.05,60,0),(-1.05,60,0)],[(0,1,2,3)],path); rnd=random.Random(3); TR=[]; Vb,Fb=ball(26,16,1); Vb=A3(Vb)
    def tree(x,y,s,i):
        H=1.7*s; o=Tube('tr',8,trunk,10); o.set([(0,0,z) for z in np.linspace(-.05,H*1.2,8)],np.linspace(.13,.07,8)*s); os_=[o.o]
        for k in range(4): c=A3([rnd.uniform(-.55,.55),rnd.uniform(-.55,.55),rnd.uniform(-.1,.8)])*s+A3([0,0,H*1.25]); r=rnd.uniform(.62,.95)*s; n=A3([noise.noise(Vector((q*2.1+k+i).tolist())) for q in Vb])[:,None]; os_.append(mesh('lf',Vb*r*(1+n*.45)+c,Fb,lv[(i+k)%3]))
        TR.append((os_,x,y))
    for i in range(16): tree(rnd.choice((-1,1))*rnd.uniform(2.3,3.2) if i%2 else rnd.choice((-1,1))*rnd.uniform(4.2,8),-24+i*2.3,rnd.uniform(.85,1.45),i)
    LP=36.8; Vh,Fh=ball(40,20,1); [mesh('hl',A3(Vh)*A3([16,10,h])+A3([x,y,-.8]),Fh,hillm) for x,y,h in((-22,34,5.0),(8,42,6.5),(30,30,4.5),(-34,8,5),(36,-2,4.5))]
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=3.4; sun.angle=.03; sun.color=(1,.90,.74); so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(52),math.radians(-6),math.radians(-38)); BG.inputs['Color'].default_value=(.42,.66,.95,1); BG.inputs['Strength'].default_value=.85
    gnd=[grass,path]; MP=[next(n for n in m.node_tree.nodes if n.type=='MAPPING') for m in gnd]
    def pose(t):
        G=gait(t); z,_=ground(G); G['_loc']=A3([0,0,-z+sh_]); bl=max(0,1-abs(((t+.7)%3)-.1)/.09); p.update(G,{EXP+'mouth-corner-puller':.45,EXP+'eye-left-closure':bl,EXP+'eye-right-closure':bl})
        for m in MP: m.inputs['Location'].default_value=(0,-v*t,0)
        for os_,x,y in TR:
            yy=(y+v*t+18)%LP-18
            for o in os_: o.location=(x,yy,0)
        u=t/T; mx=lambda p,q,k:tuple(lerp(x,y,k) if i<2 else float(lerp(x,y,k)) for i,(x,y) in enumerate(zip(p,q)))
        def orb(az,r,z,tg,l=46): q=math.radians(az); return (A3([r*math.sin(q)+tg[0],-r*math.cos(q)+tg[1],z]),A3(tg,float),l)
        if SH=='t9': c=mx(orb(-64,3.15,1.02,(0,-.08,.90)),orb(-26,2.70,1.18,(0,-.10,.98)),sm(u))
        else: c=mx(orb(82,1.50,.34,(0,.0,.30)),orb(34,2.80,1.15,(0,-.10,.98)),sm(u,.08,.66))
        aim(*c); return dict(head=(0,-.1,1.72),chest=(0,-.15,1.25))

def _hem(X,q,R,P_):      # trouser hems sit outside the shoes
    X=X.copy()
    for sd in 'LR':
        kn,an=P_[f'lowerleg01.{sd}'],P_[f'foot.{sd}']; d=an-kn; L=np.linalg.norm(d); d=d/L; r=X-kn; s=r@d; ax=kn+s[:,None]*d; rad=X-ax; dist=np.linalg.norm(rad,axis=1); w=np.clip((s/L-.52)/.18,0,1)*(dist<.13); X+=rad/np.maximum(dist,1e-4)[:,None]*(w*.017)[:,None]
    return X
p.lap=_hem
HERE=HERE0; SHOT=SH; run(pose)
