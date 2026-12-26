# the cut-open real heart with its wiring. EV beats=[[t, kind], ...]: n = normal beat from the top, e = early spark lower down (weak, half full), p = the big beat after the pause
exec(B_); _EV=dict(EV); _T=T; _s=open('/tmp/claude-0/s/403302907423/scratchpad/wk3/s_cut.py').read(); _s=_s[:_s.index('def pose(t):')].split('\n'); _s=['for q_ in("base","hcut","dev"): exec(SRCQ(q_))' if l.startswith('for q_ in') else l.replace('S=SHOT;',"S='e3';") for l in _s]; exec('\n'.join(_s))
EV=_EV; T=_T; BT=EV['beats']; CM=EV['cam']; FO=A3(EV.get('focus',[1.52,-.035,-.62])); GW2=[Tube('g2',65,mat(f'gx{i}',(1,.12,.08),.4,0,emit=4.2,ec=(1,.05,.02)),7) for i in range(4)]; HOT=mesh('ho',*ball(18,12,1),mat('hr',(1,.2,.1),.4,0,emit=9,ec=(1,.12,.05))); HV=A3(ball(18,12,1)[0]); g=np.random.default_rng(4)
nb=EV.get('nb',130); QB=g.random((nb,5)); BL1=Batch('bl',*disc(14,8,.052),nb,red_); BL2=Batch('b2',*disc(14,8,.052),nb,blu_); print({k:np.round(v,2).tolist() for k,v in L.items()})
def pose(t):
    LB={k:v for k,v in L.items()}; cur=[b for b in BT if t>=b[0]-.2]; v=a=0.; o=.8; ph=-1; e_=0; fl=0; k='n'
    if cur:
        t0,k=cur[-1]; d=t-t0
        if k in('n','p'): ph=d/.70; amp=1. if k=='n' else 1.45; bq=(d-.52)/.80; v,_,o=beat(bq) if 0<=bq<1 else (0,0,.8); v*=amp; a=sm(d,.08,.22)*(1-sm(d,.40,.55))
        else: bq=(d-.10)/.75; v,_,o=beat(bq) if 0<=bq<1 else (0,0,.8); v*=.50; e_=1; a=0
    fi=float(smk(t,[tuple(x) for x in EV.get('fill',[[0,.35]])])); v=v-(.42*fi*(1-min(1,v*1.4)) if fi else 0); H.pose(.16*v,.07*a,o); vv=.16*v
    wires(ph,vv,1. if 0<=ph<1.35 else 0.); [wavering(gg,SA,(t-cur[-1][0])/.45-i*.17 if (cur and k!='e') else -1,1,.45) for i,gg in enumerate(GLW)]; F1=follow('x',FO[None],vv)[0]; dd=(t-cur[-1][0]) if cur else -1
    [wavering(gg,F1,dd/.55-i*.18 if e_ else -1,1,.95) for i,gg in enumerate(GW2)]; dot(HOT,HV,F1,.085*math.exp(-max(0,dd-.05)*2.2)*(dd>-.05) if e_ else 0); flash(F1 if e_ else SA,(26 if e_ else 14)*math.exp(-(max(dd,0)/.2)**2) if cur else 0)
    # blood in the two pumping chambers: more of it the longer the heart waits
    for BB,c,ax_ in((BL1,(.98,.10,-.62),(.40,.26,.62)),(BL2,(.02,.10,-.78),(.40,.22,.52))): s=(1-1.9*vv)*(1+.10*fi); on=QB[:,4]<EV.get('b0',.45)+.55*fi-.35*max(0,v); X=(QB[:,:3]-.5)*2; X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]; X=X*A3(ax_)*s; tilt=-.55 if BB is BL1 else -.30; X[:,0]+=X[:,2]*tilt; X=X+A3(c)+.02*np.sin(t*4+QB*9)[:,:3]; BB.set(rots(QB[:,2:4]*6+t*1.5)*np.where(on,1.,1e-5)[:,None,None],X)
    orb(*[float(smk(t,[(p,b[i]) for p,b in CM])) for i in range(3)],smk(t,[(p,b[3]) for p,b in CM]).tolist(),50); LB.update(sa=SA,av=AVN,foc=F1,lvp=(1.0,-.1,-.6)); return LB
run(pose)
