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
MD=EV['mode']; from bpgeo import part as _p1
_rt=np.concatenate([[0],np.cumsum([(EV['r0']+(EV.get('r1',EV['r0'])-EV['r0'])*sm(i/240,EV.get('up',0),EV.get('up',0)+EV.get('ramp',1.2)))/60/240 for i in range(int(T*240)+480)])]); TC_={'red':((1,.80,.66),(1,.26,.14),(1,.45,.35)),'blue':((.90,.95,1),(.35,.60,1),(.70,.82,1)),'gold':((1,.88,.70),(1,.58,.22),(1,.62,.45)),'ct':((.75,.86,1),(.30,.62,1),(.55,.72,1))}[EV.get('look','red')]; KEY.data.color,RIM.data.color,FIL.data.color=TC_; RL.data.color=TC_[1]
if MD=='calc':
    cr_=random.Random(4); cm_=mat('calcium',(1,.99,.95),.45,.3,.5,30,emit=1.4,ec=(1,.98,.92)); cv,cf=ball(12,9,1); cv=np.array([np.array(v)*(1+.45*_no(v)) for v in cv]) if False else np.array(cv)*(1+.30*np.sin(np.array(cv)[:,:1]*7+np.array(cv)[:,1:2]*5)); PTS=[]
    for n,o in obs.items():
        if any(k in n for k in('left_anterior_desc','right_coronary','circumflex','left_main','left_coronary')):
            q=np.array([v.co[:] for v in o.data.vertices]); c=np.median(q,0); order=np.argsort((q-base)@ax); m=len(order); PTS+= [q[order[int(m*f)]] for f in (([.06,.12,.19,.27,.36,.47] if 'anterior' in n else [.10,.22,.36]))]
    PTS=np.array(PTS); print('calcium spots',len(PTS)); CB=Batch('calc',cv,cf,len(PTS),cm_); cz_=np.array([cr_.uniform(.065,.125) for _ in PTS]); ce_=[E(*[cr_.uniform(0,6.28) for _ in range(3)]) for _ in PTS]; q_=(PTS-base)@ax; W_c=np.clip(q_/(.55*AL),0,1); W_c=(W_c*W_c*(3-2*W_c))[:,None]; rd_=(PTS-base)-q_[:,None]*ax; lo_=q_[:,None]*ax
    for k in('muscle','atr'): P(M[k])['Alpha'].default_value=EV.get('alpha',.55)
def pose(t):
    u=t/T; ph=_rt[int(t*240)]; p=ph%1; amp=EV.get('amp',.062); s=amp*sq(p,.30,.12); a=.05*sq(p,.10,.08); squeeze(s); mus['Emission Strength'].default_value=EV.get('glow',.06)*(1+sq(p,.30,.14)); cor['Emission Strength'].default_value=EV.get('cor',.25)
    for o in atr: b=Vector((0,.4,1.2)); o.matrix_basis=Matrix.Translation(b)@Matrix.Diagonal((1-a,)*3+(1,))@Matrix.Translation(-b)
    r=dict(apex=apex,aorta=(0,0,3.6),lad=ctr('left_anterior_descending_artery'),mid=(0,0,0))
    if MD=='calc': k=sm(t,EV['spots']-.05,EV['spots']+.35); X=PTS-W_c*(1.35*s*rd_+.7*s*lo_); j=np.arange(len(PTS))/len(PTS); g=np.clip((k*1.5-j*.5),0,1); CB.set(np.array(ce_)*np.maximum(1e-4,cz_*g*(1+.10*math.sin(t*6)))[:,None,None],X+(X-base)/np.linalg.norm(X-base,axis=1)[:,None]*.03); r|=dict(c0=tuple(X[2]),c1=tuple(X[min(8,len(X)-1)]))
    K=EV['cam']; a_=b_=K[-1]
    for p_,q_ in zip(K,K[1:]):
        if p_[0]<=t<=q_[0]: a_,b_=p_,q_; break
    k=0 if a_ is b_ else sm(t,a_[0],b_[0]); v=lambda i:a_[i]*(1-k)+b_[i]*k; tg=[a_[4][i]*(1-k)+b_[4][i]*k for i in range(3)]; q=math.radians(v(1)); aim((v(2)*math.sin(q)+tg[0],-v(2)*math.cos(q)+tg[1],v(3)+tg[2]),tuple(tg),v(5)); return r
run(pose)
