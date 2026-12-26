# the drive home, seen by a sleepy driver: eyelids are added in the edit; the car drifts toward the centre line and jerks back
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(8); V0=24.0
asph=mat('as',(.030,.031,.035),.50,.35,.35,2.2,bd=.02,col2=(.045,.045,.05),cs=1.1); yel=mat('y',(.85,.55,.05),.5,.1,emit=.10,ec=(1,.62,.05)); whi=mat('w',(.80,.80,.80),.5,.1,emit=.10); grass=mat('g',(.018,.034,.014),.95,0,.8,1.6,bd=.12); refl=mat('r',(1,.8,.5),.3,.3,emit=5,ec=(1,.70,.30)); pole=mat('p',(.25,.26,.28),.5,.2); tr=[mat('t%d'%i,c,.9,0,.9,2,bd=.35) for i,c in enumerate(((.020,.045,.020),(.030,.052,.024)))]; rail=mat('ra',(.45,.46,.48),.35,.4); P(rail)['Metallic'].default_value=.8
LW=3.6; LEN=260
def strip(x0,x1,z,m,y0=-20,y1=LEN): return mesh('s',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,False)
strip(-60,60,-.03,grass); strip(-LW-1.2,LW+1.2,0,asph); strip(LW-.06,LW+.06,.004,whi); strip(-LW-.06,-LW+.06,.004,whi); strip(-.23,-.11,.004,yel)      # US road: double yellow centre line, solid on his left, broken beside him
MOV=[]      # things that stream past: (object, x, y, z, spacing)
def add(o,x,y,z,L): MOV.append((o,x,y,z,L)); return o
N=26
for i in range(22): add(mesh('d',[(.11,-1.5,.004),(.23,-1.5,.004),(.23,1.5,.004),(.11,1.5,.004)],[(0,1,2,3)],yel,False),0,i*12,0,264)
Vb,Fb=ball(10,6,.055)
for i in range(N):
    for x in(LW+.95,-LW-.95): o=Tube('po',4,pole,6); o.set([(0,0,z) for z in np.linspace(0,.95,4)],.045); add(o.o,x,i*10,0,260); add(mesh('rf',Vb,Fb,refl),x,i*10,.86,260)
for sd in(1,-1):
    for i in range(20):
        s=rnd.uniform(1.0,1.9); x=sd*(LW+rnd.uniform(4.5,12)); V,F=ball(16,12,1); V=A3(V); n=A3([noise.noise(Vector((q*2.0+i).tolist())) for q in V])[:,None]; X=V*A3([1.7,1.7,3.2])*s*(1+.35*n)+A3([0,0,3.6*s]); add(mesh('tr',X,F,tr[i%2]),x,i*13+rnd.uniform(-3,3),0,260); o=Tube('tk',5,pole,8); o.set([(0,0,z) for z in np.linspace(0,2.2*s,5)],.16*s); add(o.o,x,MOV[-1][2],0,260)
HLg=[]; hl=mat('hl',(1,1,1),.3,0,emit=34,ec=(1,.93,.80)); tl=mat('tl',(1,.05,.02),.3,0,emit=9,ec=(1,.03,.01)); carm=mat('car',(.05,.06,.08),.25,.9)
def car(front):      # simple car body with lamps
    o=[mesh('c',[(sx*.88,y,z) for sx,y,z in [(-1,0,.35),(1,0,.35),(1,4.3,.35),(-1,4.3,.35),(-1,0,.95),(1,0,.95),(1,4.3,1.0),(-1,4.3,1.0),(-.82,1.1,1.45),(.82,1.1,1.45),(.82,3.3,1.45),(-.82,3.3,1.45)]],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,10,11)],carm,False)]
    for x in(-.62,.62): o.append(mesh('h',A3(ball(14,8,.115)[0])*A3([1.2,.4,.8])+A3([x,-.02,.70]),ball(14,8)[1],hl if front else tl))
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); [setattr(q,'parent',e) for q in o]; return e
ON=[car(True) for _ in range(3)]; AH=car(False); OL=[bpy.data.lights.new('ol','SPOT') for _ in range(3)]; OO=[]
for l in OL: l.energy=5200; l.spot_size=math.radians(46); l.spot_blend=.7; l.color=(1,.93,.80); l.shadow_soft_size=.15; o=bpy.data.objects.new('ol',l); sc.collection.objects.link(o); o.rotation_euler=(math.radians(84),0,math.radians(180)); OO.append(o)
# --- his own car: headlights, bonnet, dashboard, wheel, hands on the wheel, mirror
EGO=bpy.data.objects.new('ego',None); sc.collection.objects.link(EGO)
for x in(-.65,.65): l=bpy.data.lights.new('my','SPOT'); l.energy=15000; l.spot_size=math.radians(58); l.spot_blend=.8; l.color=(1,.96,.88); l.shadow_soft_size=.1; o=bpy.data.objects.new('my',l); sc.collection.objects.link(o); o.parent=EGO; o.location=(x+.38,2.35,.72); o.rotation_euler=(math.radians(85.5),0,0)
dash=mat('da',(.018,.019,.023),.62,.15,.4,90,bd=.002); wh=mat('wh',(.022,.022,.026),.45,.3,.5,160,bd=.002); gl=mat('gl',(.02,.10,.16),.3,.5,emit=1.5,ec=(.20,.65,1)); hood=mat('ho',(.035,.05,.085),.18,1); skin=mat('sk',(.50,.30,.20),.5,.2); slv=mat('sl',(.05,.07,.13),.85,0)
def ego(o): o.parent=EGO; return o
EX=0      # driver's eye is x=0 in the car frame, left-hand drive
hv=[];n1,n2=24,14
for j in range(n2):
    for i in range(n1): x=-.62+1.98*i/(n1-1); y=.92+1.25*j/(n2-1); hv.append((x,y,.93-.10*((x-.37)/.95)**2-.13*(j/(n2-1))**2))
ego(mesh('hood',hv,[(j*n1+i,j*n1+i+1,(j+1)*n1+i+1,(j+1)*n1+i) for j in range(n2-1) for i in range(n1-1)],hood))
dv=[]; pr=[(.95,.90),(.80,1.005),(.62,1.012),(.52,.985),(.47,.90),(.45,.60)]
for y,z in pr:
    for i in range(30): x=-.75+2.1*i/29; dv.append((x,y,z+(.045*math.exp(-(x/.19)**2) if y<.7 and z>.95 else 0)))
ego(mesh('dash',dv,[(j*30+i,j*30+i+1,(j+1)*30+i+1,(j+1)*30+i) for j in range(len(pr)-1) for i in range(29)],dash))
for s in(-1,1): t_=Tube('pil',8,dash,12); t_.set([(EX+(.37+s*.93)-s*.20*f,.98-.62*f,.98+.62*f) for f in np.linspace(0,1.25,8)],.045); ego(t_.o)
WH=bpy.data.objects.new('wh',None); sc.collection.objects.link(WH); WH.parent=EGO; WH.location=(0,.40,.93); WH.rotation_euler=(math.radians(-24),0,0); a=np.linspace(0,2*math.pi,73); t_=Tube('rim',73,wh,14); t_.set(np.stack([.185*np.cos(a),0*a,.185*np.sin(a)],-1),.0165); t_.o.parent=WH
V,F=ball(24,14,1); hub=mesh('hub',np.sign(A3(V))*np.abs(A3(V))**.7*A3([.072,.022,.052]),F,wh); hub.parent=WH
for q in(math.radians(180),0,math.radians(270)): t_=Tube('sp',6,wh,10); t_.set([(r*math.cos(q),.004,r*math.sin(q)) for r in np.linspace(.05,.180,6)],np.linspace(.021,.014,6)); t_.o.parent=WH
for s,q in((-1,math.radians(152)),(1,math.radians(28))):      # hands wrapped round the rim with four fingers and a thumb
    c=A3([.185*math.cos(q),0,.185*math.sin(q)]); T_=A3([-math.sin(q),0,math.cos(q)]); rad=A3([math.cos(q),0,math.sin(q)]); palm_=mesh('pa',(np.sign(A3(V))*np.abs(A3(V))**.8*A3([.030,.022,.046]))@np.stack([rad,A3([0,1,0]),T_])+c+rad*.024+A3([0,-.030,0]),F,skin); palm_.parent=WH
    for k in range(4): h=T_*(.034-.0225*k); arc=[c+h+rad*(.040*math.cos(g))+A3([0,-.034*math.sin(g),0])*1.0 for g in np.linspace(math.radians(55),math.radians(-165),12)]; t_=Tube('fi',12,skin,10); t_.set(arc,np.linspace(.0108,.0085,12)); t_.o.parent=WH
    th=[c+T_*.030+rad*.026+A3([0,-.034,0]),c+T_*.052+rad*.010+A3([0,-.036,0]),c+T_*.074-rad*.006+A3([0,-.028,0])]; t_=Tube('th',10,skin,10); t_.set(spline(th,10),np.linspace(.0135,.0100,10)); t_.o.parent=WH
    t_=Tube('arm',12,slv,16); t_.set(spline([c+rad*.030+A3([0,-.05,-.022]),c+rad*.055+A3([s*.02,-.15,-.10]),c+rad*.07+A3([s*.05,-.34,-.22])],12),np.linspace(.034,.052,12)); t_.o.parent=WH
for x,r in((-.066,.050),(.066,.050)):      # glowing dials behind the wheel
    a=np.linspace(math.radians(220),math.radians(-40),40); t_=Tube('di',40,gl,6); t_.set([(x+r*math.cos(q),.478+.42*r*math.sin(q),.955+.80*r*math.sin(q)) for q in a],.0021); ego(t_.o); t_=Tube('nd',3,mat('nd',(1,.1,.03),.4,0,emit=5,ec=(1,.06,.02)),6); q=math.radians(80 if x<0 else 120); t_.set([(x+f*r*.8*math.cos(q),.474+.42*f*r*.8*math.sin(q),.955+.80*f*r*.8*math.sin(q)) for f in(0,.5,1)],.0017); ego(t_.o)
o=mesh('mir',(np.sign(A3(V))*np.abs(A3(V))**.45)*A3([.115,.012,.034])+A3([.33,.60,1.375]),F,dash); ego(o); o=mesh('mg',[(.225,.586,1.348),(.435,.586,1.348),(.435,.586,1.402),(.225,.586,1.402)],[(0,1,2,3)],mat('mgl',(.02,.03,.05),.05,1,emit=.05,ec=(.25,.4,.8)),False); ego(o)
il=light((.0,.44,1.00),.16,.12,(.3,.7,1),(0,.1,1.2)); il.parent=EGO; il.visible_camera=False; il2=light((.2,-.25,1.75),1.9,.4,(.45,.55,1),(0,.4,.95)); il2.parent=EGO; il2.visible_camera=False
moon=bpy.data.lights.new('mo','SUN'); moon.energy=.055; moon.color=(.5,.65,1); mo=bpy.data.objects.new('mo',moon); sc.collection.objects.link(mo); mo.rotation_euler=(math.radians(50),0,math.radians(35)); BG.inputs['Color'].default_value=(.010,.018,.050,1); cam.dof.use_dof=False; cam.clip_end=600
for V_,F_ in(([(-1.1,.46,-.1),(1.6,.46,-.1),(1.6,.50,.95),(-1.1,.50,.95)],[(0,1,2,3)]),([(-1.1,-1,.35),(1.6,-1,.35),(1.6,.5,.30),(-1.1,.5,.30)],[(0,1,2,3)]),([(-.62,-1,.2),(-.62,1.0,.2),(-.62,1.0,.98),(-.62,-1,1.02)],[(0,1,2,3)])): ego(mesh('in',V_,F_,dash,False))
lamp=mat('lamp',(1,.8,.5),.4,0,emit=26,ec=(1,.66,.28)); LSP=44; LL=[]
for i in range(6):
    o=Tube('lp',14,pole,8); o.set(spline([(LW+1.9,0,0),(LW+1.9,0,4.5),(LW+1.7,0,7.0),(LW+.7,0,7.7),(LW-.4,0,7.8)],14),.075); add(o.o,0,i*LSP,0,6*LSP); add(mesh('lh',A3(ball(12,6,1)[0])*A3([.42,.17,.07])+A3([LW-.7,0,7.72]),ball(12,6)[1],lamp),0,i*LSP,0,6*LSP)
for i in range(3): l=bpy.data.lights.new('ls','SPOT'); l.energy=2600; l.spot_size=math.radians(105); l.spot_blend=1; l.color=(1,.70,.36); l.shadow_soft_size=.3; o=bpy.data.objects.new('ls',l); sc.collection.objects.link(o); LL.append(o)
Vs,Fs=ball(6,4,.16); st=mat('st',(1,1,1),.5,0,emit=3.0,ec=(.8,.88,1))
for i in range(150): a_=rnd.uniform(-.62,.62); e_=rnd.uniform(.10,.85); r_=230; mesh('s',A3(Vs)*rnd.uniform(.5,1.7)+A3([r_*math.sin(a_)*math.cos(e_),r_*math.cos(a_)*math.cos(e_),r_*math.sin(e_)]),Fs,st)
# drift: the car wanders left toward the centre line while his eyes are shut, then he jerks it back
K1=EV['four']; 
def lane(t):
    x=1.72+.10*math.sin(t*.9); d1=1.10*sm(t,K1-1.9,K1-.15)*(1-sm(t,K1-.10,K1+.55)); d2=1.75*sm(t,EV['limit']-2.2,EV['limit']+.05)*(1-sm(t,EV['limit']+.08,EV['limit']+.70)); ov=.22*math.exp(-((t-K1-.75)/.25)**2)+.28*math.exp(-((t-EV['limit']-.95)/.25)**2); return x-d1-d2+ov
def pose(t):
    s=V0*t; x=lane(t); dx=(lane(t+.05)-lane(t-.05))/.1; yaw=-math.atan2(dx,V0)*1.6
    for o,ox,oy,oz,L in MOV: o.location=(ox,(oy-s+18)%L-18,oz)
    for i,o in enumerate(LL): y=((i*LSP-s+18)%(3*LSP))-18; o.location=(LW-.7,y,7.6)
    ARR=[(2.05,1),(K1+.35,1),(EV['limit']+.42,1)]      # when each oncoming car goes by
    for i,(e,l,(ta,_)) in enumerate(zip(ON,OO,ARR)): y=(ta-t)*V0*2.05+3; e.location=(-1.85,y,0); vis=-6<y<230; [setattr(c,'hide_render',not vis) for c in e.children]; l.location=(-1.85,y-.25,.72); l.data.energy=5200 if vis else 0
    AH.location=(1.85,64+10*math.sin(t*.35),0); EGO.location=(x,0,.012*math.sin(t*9)+.004*math.sin(t*23)); EGO.rotation_euler=(0,0,yaw); WH.rotation_euler=(math.radians(-24),0,0); WH.rotation_euler=(Matrix.Rotation(math.radians(-24),3,'X')@Matrix.Rotation(math.radians(max(-26,min(26,dx*17))),3,'Y')).to_euler()
    nod=.5*sm(t,K1-1.7,K1-.2)*(1-sm(t,K1-.1,K1+.12))+.8*sm(t,EV['limit']-1.9,EV['limit']-.05)*(1-sm(t,EV['limit'],EV['limit']+.2)); hz=1.22-.022*nod+.004*math.sin(t*2.1); e=A3([x+.012*math.sin(t*1.3),-.28,hz]); aim(e,(x+math.sin(-yaw)*12+.15,12,hz-1.05-1.9*nod+.10*math.sin(t*1.7)),25); co.rotation_euler.rotate_axis('Z',.05*nod+.010*math.sin(t*1.1)); return dict(line=(0,14,0),wheel=(x,.40,.93),van=(x,60,1.2))
run(pose)
