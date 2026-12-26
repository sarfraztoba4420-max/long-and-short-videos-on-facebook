# blood tubes in a rack. EV mode chol: one tube of blood separates into red cells and golden plasma, then the same test every five years | sig: two tubes with glowing growth signals that drop (VEGF -42 %, EGF -74 %)
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); MD=EV['mode']; H_=3.7; RR=.46
glm=mat('glass',(.80,.92,1),.03,1,alpha=.12,spec=.8); red=mat('red',(.36,.004,.012),.12,.9,emit=.05,ec=(1,.02,.04)); pla=mat('pla',(1,.66,.13),.10,.9,emit=.26,ec=(1,.58,.06),alpha=.72); buf=mat('buf',(.95,.86,.74),.3,.5); rub=mat('rub',(.05,.16,.55) if MD=='sig' else (.90,.62,.06),.40,.5); rub2=mat('rub2',(.03,.10,.38) if MD=='sig' else (.68,.42,.03),.5,.3); lab=mat('lab',(.92,.94,.96),.55,.2); rack=mat('rack',(.10,.16,.24),.35,.6)
def tubeobj():
    rb=[(0,.02)]+[(RR*math.sin(a),.02+RR*(1-math.cos(a))) for a in np.linspace(.15,math.pi/2,10)]; g=lathe(rb+[(RR,H_),(RR-.035,H_),(RR-.035,.02+RR)]+[((RR-.035)*math.sin(a),.055+(RR-.035)*(1-math.cos(a))) for a in np.linspace(math.pi/2,.15,8)],glm,56,cap=False); c=lathe([(0,H_-.42),(RR-.05,H_-.42),(RR-.05,H_-.02),(RR+.07,H_-.02),(RR+.09,H_+.03),(RR+.09,H_+.60),(RR+.05,H_+.66),(RR*.45,H_+.66),(RR*.40,H_+.60),(0,H_+.60)],rub,56,cap=False); rib=[lathe([(RR+.088,H_+z),(RR+.105,H_+z+.02),(RR+.105,H_+z+.05),(RR+.088,H_+z+.07)],rub2,56,cap=False) for z in(.10,.26,.42)]
    lb=mesh('lab',[((RR+.006)*math.cos(a),(RR+.006)*math.sin(a),z) for z in(1.0,2.45) for a in np.linspace(.35,2.35,24)],[(i,i+1,i+25,i+24) for i in range(23)],lab); lb.hide_render=True; return empty([g,c,lb]+rib)
def liquid(m): return mesh('liq',[(0,0,0)]*(56*12),[(j*56+i,j*56+(i+1)%56,(j+1)*56+(i+1)%56,(j+1)*56+i) for j in range(11) for i in range(56)],m)
def setliq(o,z0,z1):      # part of the filling between two heights (the bottom is round)
    z=np.linspace(z0,z1,10); r=np.where(z<.055+RR-.035,np.sqrt(np.maximum(0,(RR-.045)**2-(np.minimum(z,.055+RR-.035)-(.055+RR-.035))**2)),RR-.045); P_=[(0,z0)]+list(zip(r,z))+[(0,z1)]; a=2*np.pi*np.arange(56)/56; setv(o,np.concatenate([np.stack([r_*np.cos(a),r_*np.sin(a),np.full(56,z_)],1) for r_,z_ in P_]))
def rackrow(xs,w):
    rbox((w,1.7,.22),rack,.08,(0,0,-.16)); hz=1.05
    for x in xs: q=lathe([(RR+.06,hz-.08),(RR+.20,hz-.08),(RR+.20,hz+.08),(RR+.06,hz+.08),(RR+.06,hz-.08)],rack,56,cap=False); q.location=(x,0,0)
    [rbox((.16,.16,1.3),rack,.05,(sg*(w/2-.22),.55,.45)) for sg in(-1,1)]; [rbox((w-.3,.10,.14),rack,.04,(0,.62,hz)) for _ in(0,)]
floor((.014,.032,.062),.22,z=-.28,s=60,fade=(9,20)); studio((.030,.100,.175),(.004,.014,.032),.52,(.95,1.1)); light((-5,-6,8),700,3,(1,.96,.92),(0,0,2)); light((6,-5,4),320,3,(.70,.85,1),(0,0,2)); light((3,6,6),700,4,(.40,.68,1),(0,0,2)); light((-4,5,3),260,3,(.55,.75,1),(0,0,2)); sc.cycles.transparent_max_bounces=14; sc.cycles.max_bounces=4
if MD=='chol':
    N=5; XS=[(k-2)*2.05 for k in range(N)]; TU=[(tubeobj(),liquid(red),liquid(buf),liquid(pla)) for _ in range(N)]; [setattr(q,'parent',t_[0]) for t_ in TU for q in t_[1:]]; rackrow(XS,11.2); NP=60; gm=mat('gm',(1,.80,.20),.2,.9,emit=1.0,ec=(1,.66,.05)); GP=Batch('gp',*ball(12,8,.045),NP,gm); gp=rg.random((NP,3)); GP.o.parent=TU[0][0]
else:
    XS=[-1.9,1.9]; TU=[(tubeobj(),liquid(mat('l%d'%i,(.34,.006,.03),.12,.8,emit=.04,ec=(1,.02,.10),alpha=.55))) for i in range(2)]; [setattr(q[1],'parent',q[0]) for q in TU]; rackrow(XS,6.6); NP=230; sg_=[mat('s0',(.75,.25,1),.2,.8,emit=2.2,ec=(.62,.12,1)),mat('s1',(.10,1,.72),.2,.8,emit=2.0,ec=(.04,1,.62))]; v,f=ball(12,9,1); v=A3(v); v=v*(1+.28*np.sin(v[:,:1]*6)*np.cos(v[:,1:2]*5+1)); SG=[Batch('sg',v*.062,f,NP,m) for m in sg_]; sp=rg.random((2,NP,4)); [setattr(b.o,'parent',TU[i][0]) for i,b in enumerate(SG)]
def pose(t):
    r={}
    if MD=='chol':
        k=sm(t,EV['spin']+.2,EV['spin']+1.5); w_=sm(t,EV['spin']-.1,EV['spin']+.2)*(1-sm(t,EV['spin']+1.3,EV['spin']+1.7))
        for i,(e,a,b,c) in enumerate(TU):
            if i==0: x0=0; x=x0*(1-sm(t,EV['row'],EV['row']+.8))+XS[0]*sm(t,EV['row'],EV['row']+.8); z=.0; q=k; e.rotation_euler=(.10*w_*math.sin(t*38),.10*w_*math.cos(t*38),1.2+t*.3+22*w_*0+18*k); e.scale=(1,1,1); e.location=(x,0,z)
            else: s=back((t-EV['row']-.45-EV.get('gap',.34)*i)/.42); q=1; e.location=(XS[i],0,3.2*(1-min(1,s))); e.scale=(max(.001,min(1,s*1.0)),)*3; e.rotation_euler=(0,0,1.2+.2*i+t*.2)
            zt=2.85; zc=1.55*q+zt*(1-q); setliq(a,.055,max(.4,zc)); setliq(b,zc,zc+.06*q+.001); setliq(c,zc+.06*q,zt+.002); c.hide_render=b.hide_render=q<.03; r[f't{i}']=tuple(A3(e.location)+A3([0,-.5,H_+.75])); r[f'p{i}']=tuple(A3(e.location)+A3([0,-.45,2.25]))
        th=gp[:,0]*6.283+t*.6; rr=np.sqrt(gp[:,1])*(RR-.12); z=1.70+(gp[:,2]*1.05+.04*np.sin(t*2+gp[:,0]*20))%1.08; GP.set(np.eye(3)[None]*(np.maximum(1e-4,np.clip((k-.7)/.3,0,1)*(.7+.6*gp[:,1])))[:,None,None],np.stack([rr*np.cos(th),rr*np.sin(th),z],1))
    else:
        for i,(e,l) in enumerate(TU):
            e.location=(XS[i],0,0); e.rotation_euler=(0,0,2.4+t*.25*(1 if i else -1)); setliq(l,.055,2.95); fr=(.42,.74)[i]; a=EV['d'][i]; q=sp[i]; gone=q[:,3]<fr; k=sm(t,a-.05,a+.9); d=np.clip((k*1.35-(q[:,3]/fr)*.35),0,1)*gone; th=q[:,0]*6.283+t*(.5+.3*q[:,1]); rr=np.sqrt(q[:,1])*(RR-.13); z=.42+((q[:,2]+t*.03)%1)*2.4; z=z+d*.5; SG[i].set(np.eye(3)[None]*np.maximum(1e-4,(1-d)*(.8+.35*np.sin(t*4+q[:,0]*30)))[:,None,None],np.stack([rr*np.cos(th),rr*np.sin(th),z],1)); r[f't{i}']=(XS[i],-.5,H_+.75); r[f'm{i}']=(XS[i],-.5,1.6)
    keys([(a,b_,c_,d,tuple(g_),h) for a,b_,c_,d,g_,h in EV['cam']],t); return r
run(pose)
