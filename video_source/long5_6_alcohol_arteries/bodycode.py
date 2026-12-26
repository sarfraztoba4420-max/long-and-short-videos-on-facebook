# code strings for the see-through man (walk/w_body.py): keyed camera, extra organs, organs that light up on a word, plaque spots, cancer sites
KC='''
exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read().split('def floor(')[0].replace("rnd=random.Random(11)","rnd=random.Random(5)"))
def KEYS(K):
    def f(t,u):
        a=K[0]; b=K[-1]
        for p_,q_ in zip(K,K[1:]):
            if p_[0]<=t<=q_[0]: a,b=p_,q_; break
        else: a=b=(K[0] if t<K[0][0] else K[-1])
        k=0 if a is b else sm(t,a[0],b[0]); return orb(a[1]*(1-k)+b[1]*k,a[2]*(1-k)+b[2]*k,a[3]*(1-k)+b[3]*k,tuple(x*(1-k)+y*k for x,y in zip(a[4],b[4])),a[5]*(1-k)+b[5]*k)
    return f
CAMS['full']=KEYS([(a,b,c_,d,tuple(g_),h) for a,b,c_,d,g_,h in EV['cam']])
_b3=open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read(); exec(_b3[_b3.index('def studio('):_b3.index('def disc(')].replace('def studio(','def studio3(')); studio3((.026,.088,.165),(.004,.014,.032),.52,(.95,1.1))
_p3=open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read(); exec(_p3[_p3.index('def floor('):])
for o_ in sc.objects:
    if o_.name.split('.')[0]=='floor' or ('still' in EV and o_.name.split('.')[0] in('bars','rail')): o_.hide_render=True
if 'still' not in EV: floor((.010,.026,.055),.30,z=-.001,fade=(3.0,7.5))
W0_=lambda V:wfix(V,0); one=lambda i:(lambda q:(q[0],q[1],W0_(q[0])))(prt(i))
def onoff(t,L,d=.18):      # how strongly something is lit: L = [[from, to], ...]
    return max([sm(t,a-.06,a+d)*(1-sm(t,b-.10,b+.15)) for a,b in L]+[0.])
P(livm)['Emission Color'].default_value=(1,.28,.06,1)
_pose0=pose; EXTRA=[]
def pose(t):
    r=_pose0(t); b=float(wave(t*EV.get('bpm',72)/60)); on=EV.get('on',{})
    if 'liver' in on: k=onoff(t,on['liver']); P(livm)['Emission Strength'].default_value=(.55+.25*math.sin(t*5))*k; P(livm)['Alpha'].default_value=.75+.25*k
    if 'heart' in on: P(heartm)['Emission Strength'].default_value=.45+.9*b+2.0*onoff(t,on['heart'])*(.5+.5*b)
    if 'brain' in on: P(brm)['Emission Strength'].default_value=.06+(.75+.25*math.sin(t*5))*onoff(t,on['brain'])
    if 'art' in on: setph(art,t*EV.get('bpm',72)/60*.9,1+EV.get('artgain',1.7)*onoff(t,on['art']))
    for f in EXTRA: r|=(f(t,r) or {})
    return r
'''
KID='''
kidm=mat('kid',(.46,.06,.05),.32,.7,.25,60,bd=.003,emit=.25,ec=(1,.22,.10)); mk([one('FMA7204'),one('FMA7205')],kidm,'kidneys'); bladm=mat('blad',(1,.72,.30),.25,.8,emit=.10,ec=(1,.72,.12),alpha=.55); blo=mk([one('FMA15900')],bladm,'bladder'); BI=len(SK_)-1; BLV=SK_[BI][1].copy(); BLC=BLV.mean(0)*A3([1,1,0])+A3([0,0,BLV[:,2].min()])
uret=flowmat('uret',(1,.80,.30),(1,.78,.10),9.,.35,2.6); 
for i in('FMA15571','FMA15572'): V,F=prt(i); o=mesh('ureter',V*K,F.tolist(),uret); a=o.data.attributes.new('s','FLOAT','POINT'); a.data.foreach_set('value',((130-V[:,2])*K).astype(np.float32)); add(o,V,W0_(V))
DRP=Batch('drops',*ball(10,8,.0021),60,mat('drp',(1,.86,.35),.15,.9,emit=.9,ec=(1,.80,.15))); UC=[]      # drops of water running down both ureters into the bladder
for i in('FMA15571','FMA15572'):
    V=prt(i)[0]; zz=np.linspace(V[:,2].max()-.3,V[:,2].min()+.3,26); UC.append(np.array([V[np.abs(V[:,2]-z)<.9].mean(0) for z in zz]))
OFF=[None]
def _kid(t,r):
    g=sm(t,EV['go']-.1,EV['go']+.5); q=(np.arange(60)/60*2+t*(.35+1.25*g))%1; X=[]
    for j in range(60): C=UC[j%2]; f=q[j]*25; i=min(24,int(f)); X.append(C[i]+(C[i+1]-C[i])*(f-i))
    X=A3(X); sh=A3(r['kidR_'])*0; DRP.set(np.eye(3)[None]*(np.sin(np.pi*np.clip(q,.02,.98))**.4*(.7+.6*g))[:,None,None],(X+OFFS(t))*K); setph(uret,t*(1.0+1.6*g),.6+1.3*g); f=.55+.45*sm(t,EV['go'],T); SK_[BI]=(SK_[BI][0],BLC+(BLV-BLC)*np.array([f,f,f]),SK_[BI][2]); P(kidm)['Emission Strength'].default_value=.25+.55*(.5+.5*math.sin(t*4)); return {}
def OFFS(t):
    G=rig(EV['still'],0); z=lbs(SOLE[0],SOLE[1],G)[:,2].min(); return A3([0,OY,-z])
_pl=place
def place(ph,amp=1.,beat=0.,breath=0.):
    r=_pl(ph,amp,beat,breath); o_=OFFS(0); r|=dict(kidL=(A3([6.6,-9,107])+o_)*K,kidR=(A3([-6.6,-9,106])+o_)*K,kidR_=(0,0,0),bladder=(A3([0,-12,82])+o_)*K,ureter=(A3([3.4,-9,95])+o_)*K,adr=(A3([0,-10,152])+o_)*K); return r
EXTRA.append(_kid); P(gutm)['Alpha'].default_value=.0; only(gut=False,muscles=False,coronaries=False); P(livm)['Alpha'].default_value=.30; P(shm)['Alpha'].default_value=.16; P(thor)['Alpha'].default_value=.10; only(gut=False,hem=False)
'''
# yellow plaque spots riding on the arteries: where they really form (neck fork, heart arteries, belly aorta, groin and thigh)
PLQ='''
pqm=mat('plq',(1,.72,.12),.35,.6,emit=1.1,ec=(1,.62,.04)); _bv,_bf=ball(16,12,1); _bv=A3(_bv); PQ=[]
SP=[(2.4,-10.6,141.6,.62,0),(-2.4,-10.6,141.6,.62,0),(3.0,-13.6,126.0,.58,0),(1.2,-14.2,122.5,.50,0),(-3.4,-13.2,122.5,.52,0),(.5,-8.6,101.5,.95,0),(-.3,-8.4,106,.70,0),(5.2,-15.2,81.8,.66,1),(-5.2,-15.2,81.8,.66,4),(6.95,-13.2,69,.62,1),(-6.95,-13.2,69,.62,4),(7.1,-7.8,55.5,.60,1),(-7.1,-7.8,55.5,.60,4)]
PZ=EV.get('pqs',1.); mk([(_bv*A3([s*PZ,s*PZ,s*1.5*PZ**.6])*(1+.16*np.sin(_bv[:,:1]*5+i))+A3([x,y,z]),A3(_bf),wfix(_bv,b)) for i,(x,y,z,s,b) in enumerate(SP)],pqm,'plaque')
def _pq(t,r): k=onoff(t,EV['plq']); P(pqm)['Emission Strength'].default_value=(1.3+.7*math.sin(t*5.2))*k; P(pqm)['Alpha'].default_value=k; return {}
EXTRA.append(_pq)
_plq=place; OFQ=[None]
def place(ph,amp=1.,beat=0.,breath=0.):
    r=_plq(ph,amp,beat,breath); G=rig(ph,amp); z=lbs(SOLE[0],SOLE[1],G)[:,2].min(); o_=A3([1.5*amp*math.cos(2*math.pi*(ph-.28)),OY,-z])
    for i,(x,y,z_,s,b) in enumerate(SP): r[f'q{i}']=(lbs(A3([[x,y,z_]]),[(b,1.)],G)[0]+o_)*K
    return r
'''
# the places where alcohol raises the risk of cancer: mouth, throat, voice box, food pipe, liver, bowel
CAN='''
cam_=[mat('cs%d'%i,(.78,.012,.045),.3,.6,emit=.0,ec=(1,.03,.08),alpha=.95) for i in range(6)]; _bv,_bf=ball(18,12,1); _bv=A3(_bv); el=lambda c,s:(_bv*A3(s)+A3(c),A3(_bf),wfix(_bv,0))
mk([el((0,-14.2,147.3),(1.9,2.4,.85))],cam_[0],'mouth'); mk([el((0,-10.9,146.2),(1.1,.75,2.2))],cam_[1],'throat'); mk([one('FMA55099')],cam_[2],'larynx'); mk([one('FMA7131')],cam_[3],'esoph'); mk([one('FMA7197')],cam_[4],'liver2'); mk([one('FMA14543nsn'),one('FMA14544')],cam_[5],'bowel')
only(liver=False,gut=False,muscles=False,hem=False); P(shm)['Alpha'].default_value=.16; P(thor)['Alpha'].default_value=.10; P(lungm)['Alpha'].default_value=.07; P(heartm)['Alpha'].default_value=.55
_pl=place; OFC=[None]
def place(ph,amp=1.,beat=0.,breath=0.):
    r=_pl(ph,amp,beat,breath)
    if OFC[0] is None: G=rig(ph,amp); OFC[0]=A3([1.5*amp*math.cos(2*math.pi*(ph-.28)),OY,-lbs(SOLE[0],SOLE[1],G)[:,2].min()])
    o_=OFC[0]; r|=dict(mouth=(A3([0,-17,147.3])+o_)*K,throat=(A3([-.6,-11.5,146])+o_)*K,voice=(A3([0,-14.5,142])+o_)*K,eso=(A3([0,-9,128])+o_)*K,liver=(A3([-5.5,-13,117])+o_)*K,bowel=(A3([7,-13,97])+o_)*K,breast=(A3([8,-17,126])+o_)*K); return r
def _cn(t,r):
    for i,m in enumerate(cam_): a=EV['site'][i]; k=sm(t,a-.05,a+.15); P(m)['Emission Strength'].default_value=(.20+.09*math.sin(t*5+i))*k*(1+3.0*max(0,1-abs(t-a-.12)/.25)); P(m)['Alpha'].default_value=(.10+.80*k) if i not in(4,5) else (.10+.62*k)
    return {}
EXTRA.append(_cn)
'''
def body(rnd,n,step,cam,code='',ev=None,**o): rnd(n,'w_body.py',step,dict(dict(bpm=72,still=.12,amp=0),**(ev or {}),cam=cam,SHOTCODE=KC+code),**o)
def walk(rnd,n,step,cam,code='',ev=None,**o): rnd(n,'w_body.py',step,dict(dict(bpm=96),**(ev or {}),cam=cam,SHOTCODE=KC+code),**o)
