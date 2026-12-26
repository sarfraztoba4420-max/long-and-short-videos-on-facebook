# bare feet step onto a bathroom scale; the needle swings and settles. EV: on (weight goes on), same (needle ticks at the same place)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); import cairo; _T=T; _mat=mat; _proj=proj
from hblend import *
T=_T; mat=_mat; proj=_proj; HERE0=HERE; HERE=BPD; _src=open(BPD+'person.py').read(); lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u; B=None
exec(_src[_src.index('def palm(side)'):_src.index('def lapfix')]); EXP='expression/units/caucasian/'; WD_='/tmp/claude-0/s/403302907423/scratchpad/walk/'
b=Body(macro('male','caucasian',old=.40,muscle=.05,weight=.30,height=.12),outfit='male_casualsuit06',hair='short02',shoes=None,skin='middleage_caucasian_male',eyes='brown',brows='eyebrow001'); p=Person(b,{'outfit':tmat('cloth',BPD+'tex/m_red.png',rough=.85,spec=.15,sheen=.2)}); B=b; HERE=HERE0; SH_=.052      # top of the scale
def tex(n,W,H,f):
    q=WD_+n; su=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(su); f(c,W,H); su.write_to_png(q+f'.{os.getpid()}.png'); os.replace(q+f'.{os.getpid()}.png',q); return q
def dial(c,W,H):      # pounds, 0 to 300 around the ring
    c.set_source_rgb(.97,.97,.95); c.paint(); r=W/2; c.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    for i in range(150):
        a=2*math.pi*i/150; k=i%10==0; c.set_source_rgb(.10,.11,.13); c.set_line_width(6 if k else 3); q=.84 if k else(.88 if i%5==0 else .91); c.move_to(r+r*q*math.sin(a),r-r*q*math.cos(a)); c.line_to(r+r*.96*math.sin(a),r-r*.96*math.cos(a)); c.stroke()
        if k: s=str(i*2); c.set_font_size(66); e=c.text_extents(s); x,y=r+r*.71*math.sin(a),r-r*.71*math.cos(a); c.move_to(x-e.width/2-e.x_bearing,y-e.height/2-e.y_bearing); c.show_text(s)
    c.set_font_size(48); e=c.text_extents('LB'); c.move_to(r-e.width/2,r*1.36); c.show_text('LB')
def tm(n,q): m=mat(n,(1,1,1),.4,.2); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(q); nt.links.new(t.outputs['Color'],P(m)['Base Color']); return m
def rbox(size,loc,m,bev=.02):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=(v.co.x*size[0],v.co.y*size[1],v.co.z*size[2])
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.49),segments=4,profile=.6,affect='EDGES'); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=loc; return o
tile=mat('tile',(.36,.50,.56),.25,.4); grout=mat('gr',(.20,.29,.33),.8,0); mesh('fl',[(-4,-4,-.003),(4,-4,-.003),(4,4,-.003),(-4,4,-.003)],[(0,1,2,3)],grout,False); TL_=rbox((.192,.192,.012),(0,0,-.006),tile,.004); TL_.hide_render=True
for i in range(-10,11):
    for j in range(-9,12): o=bpy.data.objects.new('t',TL_.data); sc.collection.objects.link(o); o.location=(i*.2+.1,j*.2,-.006)
body=mat('sbody',(.86,.88,.90),.28,.5); mata=mat('mat',(.06,.10,.13),.75,0,.6,240,bd=.001); chrome=mat('chrome',(.8,.8,.82),.12,.5); P(chrome)['Metallic'].default_value=1; dark=mat('dk',(.02,.02,.025),.5); red=mat('red',(.85,.03,.02),.35,.4,emit=.12,ec=(1,.05,.03))
S_=bpy.data.objects.new('scale',None); sc.collection.objects.link(S_); O=[rbox((.34,.36,.044),(0,-.06,.026),body,.018),rbox((.315,.21,.006),(0,-.002,.0495),mata,.0028)]
DC=(0,-.172); R=.066; k=64; disc_=mesh('dial',[(DC[0]+R*math.cos(2*math.pi*i/k),DC[1]+R*math.sin(2*math.pi*i/k),.0494) for i in range(k)],[tuple(range(k))],tm('dl',tex('t_scale.png',900,900,dial)),False); l=disc_.data.uv_layers.new(name='uv'); l.data.foreach_set('uv',np.float32([(.5+.5*math.cos(2*math.pi*i/k),.5+.5*math.sin(2*math.pi*i/k)) for i in range(k)]).ravel()); O.append(disc_)
rg=Tube('ring',65,chrome,12); rg.set([(DC[0]+(R+.003)*math.cos(a),DC[1]+(R+.003)*math.sin(a),.0502) for a in np.linspace(0,2*math.pi,65)],.0052); O.append(rg.o)
NE=mesh('needle',[(-.0016,-.012,0),(.0016,-.012,0),(.0004,.058,0),(-.0004,.058,0),(-.0016,-.012,.0014),(.0016,-.012,.0014),(.0004,.058,.0014),(-.0004,.058,.0014)],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],red,False); NE.location=(*DC,.0508); hv,hf=ball(20,12,.0058); hb=mesh('hub',hv,hf,chrome); hb.location=(*DC,.0512); O+=[NE,hb]
for o in O: o.parent=S_
light((-1.6,-1.7,2.2),36,.9,(1,.96,.90),(0,-.05,.1)); light((1.8,-1.2,1.2),12,1.0,(.6,.82,1),(0,-.05,.1)); light((.4,1.8,1.8),26,1.0,(.6,.8,1),(0,0,.1)); BG.inputs['Color'].default_value=(.10,.14,.16,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=2.8
W_=EV.get('lb',186); ON=EV.get('on',.3)
def legs(t):
    G={}; X=A3([1,0,0]); bobb=.0025*math.sin(t*1.7); H0=(B.J['upperleg01.L'][0]+B.J['upperleg01.R'][0])/2; G['_loc']=A3([.004*math.sin(t*1.1),.045,-B.floor+SH_-.012+bobb])
    for sd,sg in(('L',1),('R',-1)):
        dy=0.; dz=0.
        if sd=='R': k=sm(t,ON-.55,ON); dy=.34*(1-k); dz=.10*math.sin(math.pi*k)-SH_*(1-k)
        ft=A3([sg*.082,B.J[f'foot.{sd}'][0][1]+.030+dy,B.J[f'foot.{sd}'][0][2]-B.floor+SH_+dz]); B.ik(G,f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',ft,(sg*.08,-1,.2)); G[f'foot.{sd}']=axr((0,0,1),sg*8)@axr(X,18*math.sin(math.pi*sm(t,ON-.55,ON)) if sd=='R' else 0)
    return G
def needle(t):
    q=t-ON; v=W_*(1-math.exp(-q*5.5)*math.cos(q*13)) if q>0 else 0; q2=t-EV.get('same',99); v+=5*math.exp(-q2*4)*math.sin(q2*16) if q2>0 else 0; return v
def pose(t):
    p.update(legs(t)); NE.rotation_euler=(0,0,-2*math.pi*needle(t)/300); u=t/T; q=sm(t,.0,ON+1.4); aim((.30-.16*u,-1.02+.30*q,.66+.03*q),(0,-.085-.025*q,.075-.025*q),52); return dict(needle=(DC[0],DC[1],.05),foot=(.1,-.05,.08))
p.lap=None
run(pose)
