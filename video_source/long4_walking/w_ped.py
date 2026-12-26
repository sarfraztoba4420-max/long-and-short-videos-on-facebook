# a 1960s-style step counter: round metal case, cream dial, five number wheels that roll up to 10,000. EV: ten (when 10,000 is reached)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); import cairo,cv2; WD_='/tmp/claude-0/s/403302907423/scratchpad/walk/'; rnd=random.Random(3)
def font_(c,s,w=cairo.FONT_WEIGHT_BOLD): c.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,w); c.set_font_size(s)
def ctext(c,s,x,y,sz,col): font_(c,sz); e=c.text_extents(s); c.set_source_rgb(*col); c.move_to(x-e.width/2-e.x_bearing,y-e.height/2-e.y_bearing); c.show_text(s)
def tex(n,W,H,f):
    p=WD_+n; su=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(su); f(c,W,H); su.write_to_png(p+f'.{os.getpid()}.png'); os.replace(p+f'.{os.getpid()}.png',p); return p
def strip(c,W,H):
    c.set_source_rgb(.045,.045,.05); c.paint(); h=H/10
    for i in range(10): ctext(c,str(i),W/2,h*(i+.5),h*.80,(.96,.94,.88)); c.set_source_rgba(0,0,0,.5); c.rectangle(0,h*i-2,W,4); c.fill()
def dial(c,W,H):
    c.set_source_rgb(.93,.88,.74); c.paint(); r=W/2
    for i in range(60):
        a=2*math.pi*i/60; k=i%5==0; c.set_source_rgb(.16,.14,.12) if not k else c.set_source_rgb(.72,.16,.08); c.set_line_width(7 if k else 3); q=(.86 if k else .90); c.move_to(r+r*q*math.sin(a),r-r*q*math.cos(a)); c.line_to(r+r*.95*math.sin(a),r-r*.95*math.cos(a)); c.stroke()
    ctext(c,'STEPS',r,r*.52,104,(.72,.16,.08)); ctext(c,'WALKING METER',r,r*1.50,46,(.20,.18,.16)); c.set_source_rgb(.72,.16,.08); c.rectangle(r-120,r*1.62,240,8); c.fill()
def burst(c,W,H):
    c.set_source_rgb(.90,.80,.60); c.paint(); n=28
    for i in range(n):
        if i%2: continue
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; c.set_source_rgb(.10,.42,.46); c.move_to(W/2,H/2); c.line_to(W/2+W*math.cos(a),H/2+W*math.sin(a)); c.line_to(W/2+W*math.cos(b),H/2+W*math.sin(b)); c.close_path(); c.fill()
def tmat_(n,p,rough=.5,coat=0): m=mat(n,(1,1,1),rough,coat); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p); nt.links.new(t.outputs['Color'],P(m)['Base Color']); return m
chrome=mat('chrome',(.80,.80,.82),.13,.5); P(chrome)['Metallic'].default_value=1; dm=tmat_('dial',tex('t_dial.png',1000,1000,dial),.55,.0); sm_=tmat_('strip',tex('t_strip.png',220,2600,strip),.45); bm_=tmat_('burst',tex('t_burst.png',2000,2000,burst),.95); dark=mat('dark',(.01,.01,.012),.6); redm=mat('redm',(.55,.05,.03),.35,.6)
def lathe(prof,m,k=120): n=len(prof); V=[(r*math.cos(2*math.pi*i/k),-z,r*math.sin(2*math.pi*i/k)) for r,z in prof for i in range(k)]; F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(n-1) for i in range(k)]; return mesh('l',V,F,m)
OB=[lathe([(0,-.92),(1.0,-.42),(1.18,-.34),(1.27,-.18),(1.29,0),(1.27,.13),(1.20,.21),(1.13,.235),(1.06,.215),(1.03,.15),(1.03,.05)],chrome)]
# dial face with a slot for the wheels
WW,WH=1.42,.40; k=96; ring=[(1.04*math.cos(2*math.pi*i/k),1.04*math.sin(2*math.pi*i/k)) for i in range(k)]
def slotpt(a): c,s=math.cos(a),math.sin(a); q=min(WW/2/max(1e-6,abs(c)),WH/2/max(1e-6,abs(s))); return c*q,s*q
V=[(x,-.05,z) for x,z in ring]+[(slotpt(2*math.pi*i/k)[0],-.05,slotpt(2*math.pi*i/k)[1]) for i in range(k)]; F=[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]; o=mesh('dial',V,F,dm,False); l=o.data.uv_layers.new(name='uv'); q=[]
for f in F: q+=[(.5+V[j][0]/2.08,.5+V[j][2]/2.08) for j in f]
l.data.foreach_set('uv',np.float32(q).ravel()); OB.append(o)
fr=Tube('frame',5,chrome,10); fr.set([(-WW/2,-.06,-WH/2),(WW/2,-.06,-WH/2),(WW/2,-.06,WH/2),(-WW/2,-.06,WH/2),(-WW/2,-.06,-WH/2)],.022); OB.append(fr.o)
# number wheels
NW=5; w1=WW/NW*.95; R_=.44; WHE=[]
for i in range(NW):
    x0=-WW/2+WW/NW*(i+.025); kk=80; V=[(x,-R_*math.cos(2*math.pi*j/kk),R_*math.sin(2*math.pi*j/kk)) for x in(x0,x0+w1) for j in range(kk)]; F=[(j,(j+1)%kk,kk+(j+1)%kk,kk+j) for j in range(kk)]; o=mesh('wh',[(v[0],v[1],v[2]) for v in V],F,sm_); l=o.data.uv_layers.new(name='uv'); q=[]
    for j in range(kk): a,b=j/kk,(j+1)/kk; q+=[(0,a-.05),(0,b-.05),(1,b-.05),(1,a-.05)]      # v runs up the strip; digit 0 (top of the picture) faces the viewer at zero turn
    l.data.foreach_set('uv',np.float32(q).ravel()); o.location=(0,.40,0); WHE.append(o)
OB.append(mesh('bk',[(-.8,.40,-.3),(.8,.40,-.3),(.8,.40,.3),(-.8,.40,.3)],[(0,1,2,3)],dark,False))
gl=mat('lens',(1,1,1),.02,1,alpha=.06); OB.append(lathe([(1.05,.17),(.9,.215),(.6,.25),(.3,.268),(0,.275)],gl))
# crown and belt loop
lp=Tube('loop',40,chrome,14); lp.set([(.24*math.sin(a),0,1.47-.20*math.cos(a)) for a in np.linspace(0,2*math.pi,40)],.045); OB.append(lp.o); c_=Tube('cr',2,chrome,24); c_.set([(0,0,1.22),(0,0,1.33)],.13); OB.append(c_.o)
E_=bpy.data.objects.new('grp',None); sc.collection.objects.link(E_)
for o in OB+WHE: o.parent=E_
BP=mesh('burst',[(-9,2.6,-9),(9,2.6,-9),(9,2.6,9),(-9,2.6,9)],[(0,1,2,3)],bm_,False); l=BP.data.uv_layers.new(name='uv'); l.data.foreach_set('uv',np.float32([0,0,1,0,1,1,0,1]))
light((-3.2,-4.6,4.2),330,2.2,(1,.95,.86)); light((3.6,-3.6,1.6),110,2.2,(.85,.92,1)); light((0,-2.5,-3.2),50,2,(1,.85,.7)); light((0,-1.0,5.5),200,3,(1,.95,.85),(0,2.6,0)); BG.inputs['Color'].default_value=(.10,.09,.08,1)
TN=EV.get('ten',1.6); N1=EV.get('to',10000)
def count(t): q=min(1,max(0,(t-.05)/(TN-.05))); return N1*(1-(1-q)**2.6)
def pose(t):
    n=count(t); u=t/T; val=n
    for i,o in enumerate(WHE):
        p10=10**(NW-1-i); d=val/p10; w=math.floor(d); f=d-w; lowfrac=(val%p10)/p10 if p10>1 else 0; turn=w+(0 if p10>1 else f)
        if p10>1: r_=(val%p10)-(p10-1); turn=w+(max(0,r_) if r_>0 else 0)
        o.rotation_euler=(-2*math.pi*(turn%10)/10,0,0)
    kick=max(0,1-abs(t-TN)/.14); E_.rotation_euler=(.03*math.sin(t*1.3),.02*kick*math.sin(t*70),-.34+.50*sm(u)+.03*kick*math.sin(t*50)); E_.scale=(1+.05*kick,)*3; BP.rotation_euler=(0,t*.10,0); z=sm(t,.2,TN); y=6.6-1.9*z+.9*sm(t,TN+.5,T); aim((-.2+.4*u,-y,.35-.2*u),(0,0,.10*(1-z)),50); return dict(num=(0,-.3,0),top=(0,0,1.3))
run(pose)
