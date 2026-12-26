# a CT scanner: he lies on the table and slides into the ring. EV: go (table starts), scan (ring starts to spin), cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CAST=dict(')]); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read())
wh=mat('wh',(.84,.88,.92),.22,.7); gr=mat('gr',(.42,.48,.56),.35,.5); dk=mat('dk',(.03,.05,.08),.30,.6); pad=mat('pad',(.05,.16,.30),.65,.2); glo=mat('glo',(.1,.7,1),.4,0,emit=5,ec=(.08,.62,1)); scr=mat('scr',(.01,.03,.06),.2,.6,emit=1.6,ec=(.05,.45,.80)); BZ=.95      # height of the ring's middle
R0,R1,D_=.40,1.02,.46; g=lathe([(R0+.02,-D_+.10),(R0+.10,-D_+.01),(R0+.22,-D_),(R1-.10,-D_),(R1-.02,-D_+.04),(R1,-D_+.12),(R1,D_-.12),(R1-.02,D_-.04),(R1-.10,D_),(R0+.22,D_),(R0+.02,D_-.10),(R0,D_-.2),(R0,-D_+.2),(R0+.02,-D_+.10)],wh,128,cap=False); g.rotation_euler=(math.pi/2,0,0); g.location=(0,.55,BZ)
rbox((1.7,.80,.34),wh,.10,(0,.55,.16)); rbox((2.02,.60,.50),wh,.14,(0,.55,.42)); [rbox((.20,.012,.30),scr,.02,(sg*.74,.55-D_-.006,BZ+.34),(0,0,0)) for sg in(-1,1)]
bz=Tube('bz',97,glo,10); bz.set([(.47*math.cos(a),.55-D_-.002,BZ+.47*math.sin(a)) for a in np.linspace(0,2*math.pi,97)],.010); inn=lathe([(R0-.004,-.30),(R0-.004,.30)],dk,96,cap=False); inn.rotation_euler=(math.pi/2,0,0); inn.location=(0,.55,BZ)
SEG=[Tube('sg%d'%k,22,mat('sgm%d'%k,(.2,.8,1),.4,0,emit=4.5*(1-k/7.),ec=(.12,.72,1)),8) for k in range(6)]; las=mat('las',(1,.05,.03),.5,0,emit=6,ec=(1,.04,.02)); LZ=Tube('las',60,las,6)
TB=empty(); top=rbox((.44,2.45,.050),wh,.024,(0,-.62,.735)); pd=rbox((.40,2.40,.035),pad,.016,(0,-.62,.775)); hd=rbox((.26,.34,.07),pad,.03,(0,.44,.80)); [setattr(o,'parent',TB) for o in(top,pd,hd)]; rbox((.46,1.5,.56),wh,.08,(0,-1.05,.38)); rbox((.52,1.66,.10),gr,.04,(0,-1.05,.05))
p=who('male','caucasian','middleage',.52,'male_casualsuit06','short02','shoes04',dye=(.20,.13,.08),we=.15,mu=.1,tex='m_red.png'); B=p.b; X_=A3([1,0,0]); TOPZ=.792
def lying(t,y):
    global TOPZ
    G={}; br=math.sin(t*1.7); G['root']=axr(X_,-90); H=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; G['_loc']=A3([0,y,0])-A3([0,0,H[2]])+A3([0,0,TOPZ+.105])
    for i,q in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[q]=axr(X_,-90+(.35*br if i>1 else 0)+1.0*i)
    G['neck01']=axr(X_,-90+10); G['head']=axr(X_,-90+13)
    for sd,sg in(('L',1),('R',-1)): B.aim(G,f'upperarm01.{sd}',(sg*.62,.76,.16),0,f'lowerarm01.{sd}'); B.aim(G,f'lowerarm01.{sd}',(-sg*.60,.78,.10),0,f'wrist.{sd}'); hand(G,sd,(-sg*.70,.66,.05),(0,.1,1.)); fingers(G,sd,[20,24,28,32]); B.aim(G,f'upperleg01.{sd}',(sg*.05,-1,.05),0,f'lowerleg01.{sd}'); B.aim(G,f'lowerleg01.{sd}',(sg*.02,-1,-.05),0,f'foot.{sd}')
    return G
p.update(lying(0,-.98),{}); _z=[]
for o in p.obs:
    if not o.name.lower().startswith(('hair','shoes')): q=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',q); _z.append(np.sort(q[2::3])[:60].mean())
TOPZ-=float(min(_z))-.788; print('lowered by',float(min(_z))-.788)
floor((.30,.38,.46),.22,fade=(4.5,9)); wl=mat('wal',(.20,.34,.46),.9,0); mesh('wl',[(-9,3.4,-1),(9,3.4,-1),(9,3.4,6),(-9,3.4,6)],[(0,1,2,3)],wl,False); BG.inputs['Color'].default_value=(.10,.20,.30,1); BG.inputs['Strength'].default_value=.8; [mesh('lp',[(x,3.38,1.9),(x+1.5,3.38,1.9),(x+1.5,3.38,2.02),(x,3.38,2.02)],[(0,1,2,3)],glo,False) for x in(-3.6,-1.4,1.0,3.0)]
light((-2.6,-2.6,3.2),130,1.6,(1,.97,.93),(0,-.4,.9)); light((3.0,-1.6,2.4),70,1.6,(.75,.88,1),(0,-.3,.9)); light((0,1.8,3.2),90,2.0,(.60,.80,1),(0,.4,1.2)); light((0,.55,.95+.30),6,.3,(.35,.78,1),(0,.55,.8))
def pose(t):
    y=1.02*sm(t,EV['go'],EV['go']+EV.get('slide',2.6)); TB.location=(0,y-.55,0); G=lying(t,y-.98); p.update(G,{EXP+'eye-left-closure':.15,EXP+'eye-right-closure':.15,EXP+'mouth-corner-puller':.35}); sp=sm(t,EV['scan']-.1,EV['scan']+.5); a0=t*2*math.pi*1.1
    for k,s in enumerate(SEG): a=np.linspace(a0-k*.33,a0-k*.33-.36,22); s.set(np.stack([(R0-.012)*np.cos(a),np.full(22,.36),BZ+(R0-.012)*np.sin(a)],1),.014); emi(s.o.data.materials[0],None,4.5*(1-k/7.)*sp)
    emi(glo,None,3.2+2.2*sp*(.5+.5*math.sin(t*7))); x=np.linspace(-.17,.17,60); LZ.set(np.stack([x,np.full(60,.055-.02),1.035+0*x-.9*x**2],1),.0022); LZ.o.hide_render=True
    keys([(a,b,c_,d,tuple(g_),h) for a,b,c_,d,g_,h in EV['cam']],t); return dict(ring=(0,.09,BZ+R1),bore=(0,.1,BZ),chest=(0,y-.55,1.02))
run(pose)
