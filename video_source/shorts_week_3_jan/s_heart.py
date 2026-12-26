# the beating heart (real anatomy): s2 night beat, s3 the morning after, s7 night after night, e7 pushed harder
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); import heart2 as H
_ao=bpy.context.scene; obs,root,M=H.load(False)
vent=[o for n,o in obs.items() if 'ventricle' in n]; atr=[o for n,o in obs.items() if 'atrium' in n]
ctr=lambda n:np.mean([v.co[:] for v in obs[n].data.vertices],0); base=(ctr('mitral_valve')+ctr('aortic_valve')+ctr('pulmonary_valve')+ctr('tricuspid_valve'))/4
lv=np.array([v.co[:] for v in obs['left_ventricle'].data.vertices]); apex=lv[np.argmax(np.linalg.norm(lv-ctr('mitral_valve'),axis=1))]; ax=apex-base; AL=np.linalg.norm(ax); ax=ax/AL; rest={}
for n_,o in obs.items():
    if o in atr: continue
    P_=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3).astype(float); q=(P_-base)@ax; W=np.clip(q/(.55*AL),0,1); W=W*W*(3-2*W)
    if W.max()>0: rest[o]=(P_,W[:,None],(P_-base)-q[:,None]*ax,q[:,None]*ax)
def squeeze(s,g=0):      # one smooth contraction toward the base-apex axis; g = thicker wall
    for o,(P_,W,rad_,lon) in rest.items(): setv(o,P_-W*((1.35*s-g)*rad_+(.7*s-.35*g)*lon))
def sq(p,c,wd): d=(p-c+.5)%1-.5; return math.exp(-(d/wd)**2)
KEY=light((-6,-9,7),900,4,(1,.95,.9)); FIL=light((7,-7,-2),380,5,(.7,.82,1)); RIM=light((3,8,5),1400,3,(.4,.6,1)); RL=light((-6,6,-1),500,3,(.4,.6,1)); mus,cor=P(M['muscle']),P(M['cor'])
for m in(M['muscle'],M['cor'],M['atr']): m.cycles.emission_sampling='NONE'; P(m)['Emission Color'].default_value=(1,.05,.02,1)
P(M['cor'])['Emission Color'].default_value=(1,.16,.02,1)
lerp=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); cumr=lambda f:np.concatenate([[0],np.cumsum([f(i/240)/240 for i in range(int(T*240)+240)])])
RATE=dict(s2=lambda t:.92-.08*sm(t,.3,3)+.75*sm(t,EV.get('cut',9)-.15,EV.get('cut',9)+.25),s3=lambda t:1.27+.16*sm(t,.4,3.4),s7=lambda t:1.15+.25*sm(t,EV.get('night',9),EV.get('hbp',9)),e7=lambda t:1.2)[SHOT]; PHA=cumr(RATE)
def pose(t):
    u=t/T; p=PHA[int(t*240)]%1; amp=.055
    if SHOT=='s2':
        c=sm(t,EV['cut']-.12,EV['cut']+.18); calm=sm(t,.0,2.2); amp=.050-.014*calm+.026*c; KEY.data.color=lerp((.42,.58,1),(1,.62,.42),c); KEY.data.energy=(520-180*calm)*(1-c)+1250*c; FIL.data.color=lerp((.25,.45,1),(1,.35,.25),c); FIL.data.energy=240*(1-c)+520*c; RIM.data.color=lerp((.30,.50,1),(1,.22,.12),c); mus['Emission Strength'].default_value=.10*c; an,d,z=-26+30*u-6*c,21.0-1.5*u-2.4*c,1.0; tg=(0,0,.1)
    if SHOT=='s3': f=sm(t,EV['five']-.2,EV['five']+.4); amp=.058+.012*f; KEY.data.color=(1,.86,.74); RIM.data.color=lerp((1,.42,.22),(1,.20,.10),f); RIM.data.energy=1700; FIL.data.color=(1,.6,.45); an,d,z=26-44*u,20.6-1.8*u,.2+1.4*u; tg=(0,0,.1)
    if SHOT=='s7':
        n=max(0,t-EV['night']+.25); dn=.5+.5*math.cos(n*2*math.pi/.80) if t>EV['night']-.25 else 1; k=sm(t,EV['night'],T-.3); f=sm(t,EV['hbp']-.2,EV['hbp']+.8); amp=.055+.008*f; KEY.data.color=lerp((.25,.42,1),(1,.80,.62),dn); KEY.data.energy=420+560*dn; RIM.data.color=lerp((.35,.55,1),(1,.25,.12),k); RIM.data.energy=1300+500*k; FIL.data.color=lerp((.7,.82,1),(1,.45,.30),k); cor['Emission Strength'].default_value=.95*f*(.8+.2*math.sin(t*6)); mus['Emission Strength'].default_value=.10*k; an,d,z=-30+58*u,21.0-6.0*sm(u,.25,1),1.4-.9*u; tg=(.45*sm(u,.4,1),0,.1-.7*sm(u,.4,1))
    if SHOT=='e7': f=sm(t,EV['six']-2.2,EV['six']+.3); amp=.050+.030*f; KEY.data.color=(1,.95,.88); RIM.data.color=lerp((.45,1,.20),(1,.30,.10),f*.7); RIM.data.energy=1500; RL.data.color=(.45,1,.25); FIL.data.energy=300; mus['Emission Strength'].default_value=.10*f*wave(p); an,d,z=-34+50*u,21.0-2.0*sm(u),-1.4+2.8*u; tg=(0,0,.1)
    s=amp*sq(p,.30,.11); a=.05*sq(p,.10,.07); squeeze(s,.045*sm(t,EV['night'],T-.4) if SHOT=='s7' else 0)
    for o in atr: b=Vector((0,.4,1.2)); o.matrix_basis=Matrix.Translation(b)@Matrix.Diagonal((1-a,)*3+(1,))@Matrix.Translation(-b)
    r=math.radians(an); aim((d*math.sin(r)+tg[0],-d*math.cos(r),z+tg[2]),tg); return dict(apex=apex,aorta=(0,0,3.6),lad=ctr('left_anterior_descending_artery'),mid=(0,0,0))
run(pose)
