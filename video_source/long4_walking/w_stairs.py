# a tired young woman walks up (EV dir 1) or down (-1) a flight of stairs; side view, the camera climbs with her
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; T_=A+'textures/'
_p=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_park.py').read(); exec(_p[_p.index('def who('):_p.index('CY=.98')].split('WDX=')[0]); p=CAST['girl'](); B=p.b; HERE=HERE0
RI,RU=.165,.30; DN=EV.get('dir',1); TS=.56 if DN>0 else .50      # rise, run, seconds per step
H0=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; ANZ=B.J['foot.L'][0][2]-B.floor; STZ=H0[2]-B.floor; SW=.40
def footpos(t,q):      # q: 0 left, 1 right; each foot stands on every second step
    c=t/TS-q; n=math.floor(c/2)*2; f=(c-n)/2; y0,y1=(n+q),(n+q+2); a=1-SW
    if f<a: k=0.; lift=0.; y=y0
    else: k=(f-a)/SW; y=y0+2*sm(k,.05,.95); lift=1
    base=lambda s:A3([0,-RU*s,RI*s*DN]); 
    if not lift: return base(y0)+A3([0,0,0]),(7*sm(f,a-.22,a) if DN>0 else 12*sm(f,a-.25,a)),0
    P0,P1=base(y0),base(y1); s=sm(k,.0,1.); h=P0[2]+(P1[2]-P0[2])*(sm(k,0,.62) if DN>0 else sm(k,.35,1.)); Y=P0[1]+(P1[1]-P0[1])*(sm(k,.12,1.)); return A3([0,Y,h+(.10 if DN>0 else .075)*math.sin(math.pi*k)]),(24*math.sin(math.pi*min(1,k*1.15)) if DN>0 else 16*math.sin(math.pi*k)),1
def pose_(t):
    G={}; X=(1,0,0); c=t/TS; adv=c-.40; lean=11 if DN>0 else 3; bob=.022*math.cos(2*math.pi*(c-.18)); hp=A3([.018*math.sin(math.pi*c),-RU*(c-.52 if DN>0 else c-.62),(RI*(c-1.0) if DN>0 else -RI*c)+STZ-.045+bob*.6]); G['_loc']=hp-H0; G['root']=axr((0,0,1),-4*math.cos(math.pi*c))@axr(X,lean*.6)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): G[b]=axr((0,0,1),-(2.2-2.2*i)*math.cos(math.pi*c))@axr(X,lean*(.7+.10*i))
    G['neck01']=axr(X,lean*.5+4); G['head']=axr(X,6 if DN>0 else 14)@axr((0,0,1),2*math.sin(t))
    for sd,sg,q in(('L',1,0),('R',-1,1)):
        f,pit,_=footpos(t+2*TS,q); f=f-A3([0,-RU*2,RI*2*DN]); tg=f+A3([sg*.085,.055,ANZ]); 
        a=math.radians(pit); tg=tg+A3([0,.0,.13*math.sin(a)]); B.ik(G,f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',tg,(sg*.08,-1,.30)); G[f'foot.{sd}']=axr((0,0,1),sg*5)@axr(X,pit)
        s=math.cos(math.pi*(c-q)+.4); fw=math.radians(-20*s+4); B.aim(G,f'upperarm01.{sd}',(sg*.17,-math.sin(fw),-math.cos(fw)),0,f'lowerarm01.{sd}'); e=math.radians(-20*s+4+44-10*s); B.aim(G,f'lowerarm01.{sd}',(-sg*.05,-math.sin(e),-math.cos(e)),0,f'wrist.{sd}'); d=A3([-sg*.10,-math.sin(e),-math.cos(e)]); hand(G,sd,d,A3([-sg,.05,0])); fingers(G,sd,[30,34,38,42])
    return G
stone=mat('stone',(.42,.43,.46),.55,.1,.3,26,bd=.006); edge=mat('edge',(.95,.72,.12),.6,0); wallm=mat('wall',(.17,.33,.40),.85,0,.15,40,bd=.004); rail=mat('rail',(.82,.84,.88),.22,.5); P(rail)['Metallic'].default_value=1
NS=34; o0=-12
def box(x0,x1,y0,y1,z0,z1,m): return mesh('b',[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False)
for i in range(NS):
    k=o0+i; y=-RU*k; z=RI*k*DN; box(-.75,.80,y-RU/2,y+RU/2,z-RI*1.0-.30,z,stone); box(-.752,.803,(y+RU/2-.045) if DN>0 else (y-RU/2-.004),(y+RU/2+.004) if DN>0 else (y-RU/2+.045),z-.030,z+.0015,edge)
mesh('w',[(-.78,-30,-20),(-.78,30,-20),(-.78,30,20),(-.78,-30,20)],[(0,1,2,3)],wallm,False)
for hx,hz in((-.70,.92),): r=Tube('r',2,rail,12); r.set([(hx,-RU*o0,RI*o0*DN+hz),(hx,-RU*(o0+NS),RI*(o0+NS)*DN+hz)],.021)
for i in range(9): k=o0+2+i*4; y,z=-RU*k,RI*k*DN; r=Tube('p',2,rail,8); r.set([(-.78,y,z+.86),(-.70,y,z+.915)],.010)
# tall windows on the wall give moving light as she climbs
win=mat('win',(.7,.85,1),.3,0,emit=2.2,ec=(.70,.86,1)); frm=mat('frm',(.85,.87,.9),.5,.2)
for i in range(9): k=o0+1+i*4.2; y,z=-RU*k,RI*k*DN+1.75; box(-.779,-.765,y-.30,y+.30,z,z+1.05,frm); box(-.775,-.755,y-.27,y-.015,z+.03,z+1.02,win); box(-.775,-.755,y+.015,y+.27,z+.03,z+1.02,win)
L1=light((3,0,3),150,1.6,(1,.93,.85)); L2=light((1.5,-3,2),60,1.6,(.6,.8,1)); L3=light((-.6,2.4,3.2),70,1.0,(.6,.8,1)); BG.inputs['Color'].default_value=(.05,.07,.09,1)
def pose(t):
    G=pose_(t); bl=max(0,1-abs(((t+.7)%2.6)-.1)/.09); tr=EV.get('tired',.45); p.update(G,{EXP+'eye-left-closure':max(bl,tr),EXP+'eye-right-closure':max(bl,tr),EXP+'mouth-open':.05}); c=t/TS; b=A3([0,-RU*(c-.55),RI*(c-.7)*DN]); u=t/T
    for l,o in((L1,(3,-.5,3.2)),(L2,(1.6,-3,2.2)),(L3,(-.6,2.4,3.2))): l.location=b+A3(o); l.rotation_euler=(Vector(b+A3([0,-.2,.9]))-l.location).to_track_quat('-Z','Y').to_euler()
    q=math.radians(EV.get('az',66)+EV.get('daz',-16)*u); r=EV.get('r',3.4)-.35*u; tg=b+A3([0,-.25,EV.get('tz',.86)]); aim((tg[0]+r*math.sin(q),tg[1]-r*math.cos(q),tg[2]+EV.get('dz',.30)),tg,46); return dict(head=b+A3([0,-.35,1.7]))
exec(_p[_p.index('def _hem'):_p.index('for p_,*_ in PPL: p_.lap')]); p.lap=_hem
run(pose)
