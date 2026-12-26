# a phone in the air; the picture on its screen is drawn later onto its four corners (s0..s3 = top left, top right, bottom right, bottom left). EV cam, turn=[[t,degrees]]
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read())
PW,PH_,PD=2.2,4.55,.24; frm=metal(mat('frm',(.30,.34,.42),.24,.6)); gls=mat('gls',(.004,.006,.012),.04,1.); scm=mat('scr',(.004,.010,.024),.10,.9,emit=.55,ec=(.02,.10,.24)); bd=rtile(PW,PH_,PD,.34,frm,.07); gl=rtile(PW-.07,PH_-.07,.03,.31,gls,.012); gl.location=(0,-PD/2-.004,0); sc_=rtile(PW-.17,PH_-.17,.012,.26,scm,.004); sc_.location=(0,-PD/2-.022,0); bt=[rbox((.05,.10,h),frm,.02,(x,0,z)) for x,z,h in((PW/2+.012,.75,.55),(-PW/2-.012,1.05,.30),(-PW/2-.012,.55,.45))]
E_=empty([bd,gl,sc_]+bt); SX,SZ=(PW-.17)/2,(PH_-.17)/2; CR=[(-SX,-PD/2-.03,SZ),(SX,-PD/2-.03,SZ),(SX,-PD/2-.03,-SZ),(-SX,-PD/2-.03,-SZ)]
orb=mat('orb',(.02,.16,.34),.14,.9,emit=.12,ec=(.05,.45,1)); OR=[(mesh('o',*ball(22,14,r),orb),x,y,z,k) for k,(x,y,z,r) in enumerate(((-3.6,2.0,1.4,.34),(3.4,1.6,-1.2,.46),(2.9,2.6,1.9,.26),(-2.9,1.4,-1.7,.22),(4.6,3.5,.6,.6),(-5.0,3.6,-.3,.7)))]
floor((.012,.028,.055),.20,z=-2.75,fade=(7,16)); studio((.045,.125,.225),(.004,.012,.030),.52,(1,1.1)); light((-4.5,-5.0,5),620,3,(1,.96,.90),(0,0,0)); light((5,-3.5,2),330,2.4,(.62,.80,1),(0,0,0)); light((1.5,4.5,4.5),620,3,(.38,.66,1),(0,0,0)); light((0,-4,-2.4),60,2,(.3,.7,1),(0,0,-.5))
def pose(t):
    a=math.radians(float(np.interp(t,[p_[0] for p_ in EV['turn']],[p_[1] for p_ in EV['turn']]))); k=back(t/.55) if EV.get('pop',1) else 1; E_.rotation_euler=(.035*math.sin(t*.9),.02*math.sin(t*.7+1),a+.05*math.sin(t*.8)); E_.location=(EV.get('x',0),0,.06*math.sin(t*1.25)-3.2*(1-min(1,k)))
    for o,x,y,z,i in OR: o.location=(x+.12*math.sin(t*.6+i),y,z+.20*math.sin(t*.8+i*1.7))
    keys([(a_,b_,c_,d,tuple(g_),h_) for a_,b_,c_,d,g_,h_ in EV['cam']],t); bpy.context.view_layer.update(); M=E_.matrix_world; r={f's{i}':tuple(M@Vector(c)) for i,c in enumerate(CR)}; r['mid']=tuple(M@Vector((0,-PD/2,0))); r['top']=tuple(M@Vector((0,0,PH_/2+.1))); return r
run(pose)
