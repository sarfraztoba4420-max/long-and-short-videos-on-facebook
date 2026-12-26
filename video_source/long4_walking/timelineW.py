# builds timelineW.json (line starts + every cut, tied to spoken words) and shots.json / qW.txt (what has to be rendered, with matching events)
import json,sys,os
sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/day'); os.chdir('/tmp/claude-0/s/403302907423/scratchpad/walk'); from words import pick
FPS=24; I=json.load(open('walk/info.json')); N=len(I)
GAP={1:.12,3:.26,4:.42,8:.32,11:.34,13:.34,16:.36,17:.24,19:.34,20:.28,23:.34,24:.38,28:.34,30:.28,32:.30,33:.40}; S={}; t=.20
for i in range(N): S[i]=t; t+=I[i]['dur']+GAP.get(i,.15)
T=round((S[N-1]+I[N-1]['dur']+1.25)*FPS)/FPS
def w(l,k,j=0): return S[l]+pick(I[l]['words'],k,j)
def we(l,k,j=0): return S[l]+pick(I[l]['words'],k,j,True)
q=lambda t:round(t*FPS)/FPS
R=[]
def A(n,t0,src,**o): R.append(dict(name=n,t0=q(t0),src=src,**o))
P_=lambda l,a=.10: S[l]-a
# ---- hook
A('pk1',0,'x:pk1',tr='none'); A('ft1',w(0,'No')-.06,'x:ft1',tr='whipL')
A('pk2',P_(1,.08),'x:pk2',tr='zoom'); A('gl1',w(1,'switch')-.10,'x:gl1',tr='none')
A('br1',P_(3,.08),'x:br1',tr='zoom'); A('crd',P_(4),'x:crd',tr='whipL'); A('miss',w(4,'So')-.06,'x:sh1',loop='rep',z=(1.02,1.16),tr='zoom',dim=2)
# ---- minute 1
A('leg1',P_(5,.14),'x:leg1',tr='zoom'); A('hr1',w(5,'and')-.05,'x:hr1',tr='zoom'); A('sh1',P_(6),'x:sh1',loop='rep',z=(1.0,1.07),tr='zoom'); A('mus1',P_(7),'x:mus1',tr='zoom'); A('cal1',P_(8),'x:cal1',tr='zoom')
# ---- minute 5
A('no1',P_(9,.14),'x:no1',tr='zoom'); A('no3',w(10,'So')-.06,'x:no3',tr='zoom'); A('no2',P_(11),'x:no2',tr='zoom')
# ---- minute 10
A('fac',P_(12,.16),'x:fac',tr='zoom'); A('st1',P_(13),'x:st1',tr='zoom'); A('st2',w(13,'down')-.08,'x:st2',tr='whipL'); A('st3',w(13,'Right')-.12,'x:st3',tr='whipR'); A('can',w(13,"That's")-.08,'d:soda2',z=(1.0,1.10),tr='zoom')
# ---- minute 20
A('mus2',P_(14,.16),'x:mus2',tr='zoom'); A('cel1',P_(15),'d:cel1',tr='zoom'); A('cel3',w(15,'But')-.06,'x:cel3',tr='zoom')
A('eat',P_(16),'d:soda1',off=.3,z=(1.02,1.10),tr='zoom'); A('sun1',w(16,'right')-.08,'x:sun1',tr='whipL'); A('sun2',w(16,'In')-.06,'x:sun2',tr='zoom')
# ---- minute 30
A('stp',P_(17,.18),'x:stp',tr='zoom'); A('bp1',P_(18),'x:bp1',tr='zoom'); A('slp',P_(19),'d:bed4',tr='zoom'); A('one',P_(20,.16),'x:stp',off=2.9,z=(1.04,1.12),tr='zoom')
t0=w(20,'watch')-.06; t1=S[21]-.10; d=(t1-t0)/4
for k,n in enumerate(('se1','se2','se3','se4')): A(n,t0+k*d,'x:'+n,tr='whipL')
# ---- 3 days, 3 months
A('gl3',P_(21),'x:gl3',loop='rep',z=(1.0,1.08),tr='zoom'); A('hb1',P_(22,.16),'x:hb1',tr='zoom'); A('hb2',w(22,'Across')-.08,'d:hrt1',off=.6,tr='zoom'); A('hb3',w(22,'And')-.08,'d:hrt2',off=.2,tr='zoom'); A('hb4',P_(23,.08),'d:hrt2',cont=1,z=(1.05,1.16),tr='cut')
A('sc1',P_(24,.16),'x:sc1',tr='zoom'); A('fat1',w(24,'In')-.06,'x:fat1',tr='zoom'); A('sc2',w(24,'Even')-.06,'x:sc1',off=1.75,rate=.45,z=(1.10,1.30),cx=.5,cy=.60,tr='zoom')
# ---- 1 year
A('br2',P_(25,.16),'x:br2',tr='zoom'); A('hip1',P_(26),'x:hip1',tr='zoom'); A('old1',P_(27),'x:old1',tr='zoom'); A('old2',w(27,'60',1)-.06,'x:old2',tr='whipL'); A('h2',w(27,'A')-.06,'x:h2',tr='zoom'); A('old3',P_(28),'x:old3',tr='zoom')
# ---- how much
A('ped',P_(29,.16),'x:ped',tr='zoom'); A('pk3',P_(30),'x:pk3',tr='zoom'); A('pk4',w(30,'That')-.06,'x:pk4',tr='zoom'); A('tri',P_(31),'x:tr1',tr='zoom'); A('tlk',P_(32),'x:tlk',tr='zoom'); A('wrn',P_(33,.14),'x:wrn',tr='zoom')
A('d1',P_(34,.18),'x:d1',tr='zoom'); A('end',w(35,'Then')-.06,'x:end',tr='zoom')
for a,b in zip(R,R[1:]+[dict(t0=T)]): a['dur']=q(b['t0']-a['t0']); assert a['dur']>.3,(a['name'],a['dur'])
BY={s['name']:s for s in R}; B=lambda n:BY[n]['t0']
def join():
    for i,b in enumerate(R):
        if b.get('cont'): a=[x for x in R[:i] if x['src']==b['src']][-1]; b['off']=round(a.get('off',0)+(b['t0']-a['t0'])*a.get('rate',1),4)
join()
def need(n): return max([s.get('off',0)+max(0,s['dur']*s.get('rate',1)) for s in R if s['src']==f'x:{n}' and not s.get('loop')]+[.5])
V={}; e=lambda s,**k:{a:round(v-B(s),3) for a,v in k.items()}
def rnd(n,py,step,ev=None,**o): V[n]=dict(py=py,step=step,ev=ev or {},**o)
# ---- people outdoors (every frame is rendered: arms and legs move fast)
def park(n,who,sky,cam,ev=None,**o): rnd(n,'w_park.py',1,dict(ev or {},who=who,sky=sky,cam=cam),**o)
M=[['man',0,0,0]]
park('pk1',M,'morning',"orb(-36+16*u,4.0-.9*u,1.05+.1*u,(0,0,.93))",sx=.12); park('ft1',M,'morning',"orb(-60+24*u,1.30-.2*u,.17,(0,-.06,.15),45)",sx=.10)
GO=B('gl1')-B('pk2'); park('pk2',M,'morning',f"orb(-84+20*sm(t,0,{GO-.1:.3f}),3.6,1.02,(0,-.05,.90))")
park('crd',[['woman',-.95,.5,.3],['oldm',.95,.2,.6],['man',0,-.35,0]],'noon',"orb(-14+16*u,4.9-.6*u,1.15,(0,0,1.02))",sy=.06)
park('fac',[['girl',0,0,0]],'morning',"orb(-24+18*u,1.30-.16*u,1.62,(0,-.06,1.57),58)",dict(e('fac',awake=w(12,'can')),nod=0),sx=.13)
park('sun1',[['woman',-.34,0,0],['friend',.36,.06,.5]],'sunset',"orb(-30+12*u,3.6-.4*u,1.05,(0,0,.98))"); park('sun2',[['woman',-.34,0,.2],['friend',.36,.06,.7]],'sunset',"orb(-74+34*sm(u),3.5,1.10,(0,0,.95))",sx=.20)
park('stp',M,'morning',"orb(-30+14*u,3.3-1.0*u,1.2+.12*u,(0,0,1.02+.18*u))",dict(e('stp',stop=w(17,'done')-.25),smile=1),sx=.10)
park('se1',[['woman',0,0,.1]],'spring',"orb(-44+14*u,3.0,1.05,(0,0,.95))"); park('se2',[['girl',0,0,.4]],'noon',"orb(38-14*u,3.0,1.05,(0,0,.95))"); park('se3',[['man',0,0,.2]],'autumn',"orb(-60+18*u,3.0,1.05,(0,0,.95))"); park('se4',[['friend',0,0,.6]],'winter',"orb(-20+12*u,3.0,1.05,(0,0,.95))")
park('old1',[['oldm',-.36,0,0],['oldw',.36,.05,.5]],'spring',"orb(-40+22*u,3.8-.6*u,1.10,(0,0,.92))",sx=.12); rnd('old2','w_park.py',2,dict(who=[['oldw',-.55,0,0],['oldm',.55,0,.4]],mode='stretch',sky='noon',cam="orb(-16+14*u,3.9-.3*u,1.15,(0,0,.98))"),sx=-.12)
park('old3',[['oldm',-.33,0,0],['oldw',.33,.05,.5]],'spring',"orb(-14+16*u,2.5-.3*u,1.45,(0,0,1.32),50)",dict(smile=1),sy=.05)
park('pk3',[['oldw',-.95,.45,.3],['friend',.95,.25,.6],['girl',0,-.3,0]],'noon',"orb(-34+22*u,4.3-.4*u,1.15,(0,0,.98))",sx=.20); park('pk4',[['woman',0,0,0]],'autumn',"orb(-52+30*u,3.4-.5*u,1.10,(0,0,.98))",sx=.14)
for n,k,x in(('tr1','morning',0),('tr2','noon',.35),('tr3','sunset',.65)): park(n,[['man' if 1 else '',0,0,x]],k,f"orb(-34+14*u,3.5,1.05,(0,0,.92))",res='384x576')
park('tlk',[['man',-.36,0,0],['woman',.36,.05,.5]],'noon',"orb(-18+14*u,2.6-.2*u,1.48,(0,0,1.34),50)",dict(talk=[0,1]),sy=.05)
park('d1',M,'morning',"orb(20-12*u,2.15-.30*sm(t,0,GOX),.52-.10*sm(t,0,GOX),(0,-.72,.17),38)".replace('GOX',f"{w(35,'shoes')-B('d1')-.2:.2f}"),dict(go=round(w(35,'shoes')-B('d1')+.1,3),paint=['day1.png',1.5,-.98,'them'],smile=0)); park('end',[['man',-.36,0,0],['woman',.36,.05,.5]],'morning',"orb(196-12*u,3.4+1.0*u,1.35,(0,0,1.05))")
# ---- stairs
rnd('st1','w_stairs.py',1,dict(dir=1,az=118,daz=-14,r=2.9),sx=.10); rnd('st2','w_stairs.py',1,dict(dir=-1,az=58,daz=-12,r=3.0),sx=-.10); rnd('st3','w_stairs.py',1,dict(dir=1,az=64,daz=-12,r=3.2,dz=1.15,tired=0),sx=-.20)
# ---- the see-through man
def body(n,step,code='',ev=None,**o): rnd(n,'w_body.py',step,dict(ev or {},SHOTCODE=code),**o)
KC='''
def KEYS(K):      # camera moves between key views: (time, azimuth, distance, height, target, lens)
    def f(t,u):
        a=K[0]; b=K[-1]
        for p_,q_ in zip(K,K[1:]):
            if p_[0]<=t<=q_[0]: a,b=p_,q_; break
        else: a=b=(K[0] if t<K[0][0] else K[-1])
        k=0 if a is b else sm(t,a[0],b[0]); return orb(a[1]*(1-k)+b[1]*k,a[2]*(1-k)+b[2]*k,a[3]*(1-k)+b[3]*k,tuple(x*(1-k)+y*k for x,y in zip(a[4],b[4])),a[5]*(1-k)+b[5]*k)
    return f
'''
SCAN='''
pm_=mat('scan',(.1,.7,1),.5,0,emit=1.2,ec=(.08,.62,1),alpha=.10); PLN=mesh('scan',[(-.17,0,-.17),(.17,0,-.17),(.17,0,.17),(-.17,0,.17)],[(0,1,2,3)],pm_,False); em_=mat('scane',(.1,.7,1),.5,0,emit=5,ec=(.10,.72,1)); PE=Tube('pe',5,em_,6); PE.set([(-.17,0,-.17),(.17,0,-.17),(.17,0,.17),(-.17,0,.17),(-.17,0,-.17)],.0018); PE.o.parent=PLN; _pl=place; TC=[0.]
def place(ph,amp=1.,beat=0.,breath=0.):
    r=_pl(ph,amp,beat,breath); b_=A3(r['brain']); PLN.location=(b_[0],b_[1]+.02+.115*math.sin(TC[0]*SCV-1.2),b_[2]+.01); return r
_po=pose
def pose(t): TC[0]=t; return _po(t)
'''
HEAD="only(bones=False,shorts=False,hem=False,shoes=False,muscles=False)\nP(brm)['Alpha'].default_value=.18; P(HPM)['Emission Strength'].default_value=1.2\n"
g=lambda l,k,d=0: w(l,k)-B('gl1')+d
F0=f"(0,-64,3.6,1.02,(0,-.05,.90),50),({w(1,'inside')-B('gl1')+.25:.2f},-64,3.6,1.02,(0,-.05,.90),50)"
hk=g(2,'heart',-.05); ak=g(2,'arteries',-.05); mk=g(2,'muscles',-.05); bk=g(2,'brain',-.05); fk=g(2,'change',.1)
body('gl1',1,KC+f"CAMS['full']=KEYS([{F0},({hk:.2f},-34,1.25,1.36,(.01,-.02,1.28),50),({ak-.12:.2f},-30,1.18,1.36,(.01,-.02,1.28),50),({ak+.38:.2f},-8,1.75,1.18,(0,-.02,1.12),50),({mk-.12:.2f},-2,1.70,1.18,(0,-.02,1.12),50),({mk+.45:.2f},-72,1.85,.62,(0,0,.56),50),({bk-.22:.2f},-80,1.75,.62,(0,0,.56),50),({bk+.35:.2f},-62,.84,1.69,(0,0,1.63),50),({fk-.6:.2f},-56,.80,1.69,(0,0,1.63),50),({fk+.35:.2f},-26,3.5,1.10,(0,0,.92),50),(20,-14,3.2,1.10,(0,0,.92),50)])\n"+
'''
_po=pose; HKS=(%.2f,%.2f,%.2f,%.2f); 
def pose(t):
    r=_po(t); b=float(wave(t*EV.get('bpm',96)/60)); on=lambda a,b_:sm(t,a-.1,a+.2)*(1-sm(t,b_-.15,b_+.1)); P(heartm)['Emission Strength'].default_value=.45+.9*b+2.2*on(HKS[0],HKS[1])*(.5+.5*b); setph(art,t*EV.get('bpm',96)/60*.9,1+1.7*on(HKS[1],HKS[2])); return r
'''%(hk,ak,mk,bk),dict(bpm=96,ph0='SYNC'))
body('br1',2,"SCV=1.9\n"+HEAD+SCAN+"CAMS['full']=lambda t,u:mx(orb(-40,1.05,1.70,(0,0,1.60),50),orb(-74,.62,1.67,(0,.0,1.635),50),sm(u,0,.8))\n",dict(bpm=66,still=.12,amp=0,cere=1),sx=-.10)
body('br2',2,"SCV=3.4\n"+HEAD+SCAN+"CAMS['full']=lambda t,u:mx(orb(-30,.86,1.70,(0,0,1.62),50),orb(-72,.52,1.665,(0,.0,1.64),50),sm(u))\n",dict(bpm=66,still=.12,amp=0,cere=1))
hs=w(26,'shrinks')-B('hip1'); body('hip1',2,HEAD+f'''HO=[(o,V) for o,V,_ in SK_ if o.name.split('.')[0]=='hippocampus'][0]; _po=pose; HV0=HO[1].copy(); HCL=[HV0[HV0[:,0]>0].mean(0),HV0[HV0[:,0]<=0].mean(0)]; HIX=[i for i,x in enumerate(SK_) if x[0] is HO[0]][0]
def pose(t):
    k=1-.17*sm(t,{hs:.2f},{hs+.9:.2f}); V=HV0.copy()
    for s_,c_ in((HV0[:,0]>0,HCL[0]),(HV0[:,0]<=0,HCL[1])): V[s_]=c_+(HV0[s_]-c_)*k
    SK_[HIX]=(SK_[HIX][0],V,SK_[HIX][2]); g_=sm(t,{hs:.2f},{hs+.7:.2f}); P(HPM)['Base Color'].default_value=(1,.62-.38*g_,.10,1); P(HPM)['Emission Color'].default_value=(1,.50-.36*g_,.05,1); P(HPM)['Emission Strength'].default_value=1.0+.35*math.sin(t*4.2)-.3*g_; return _po(t)
CAMS['full']=lambda t,u:mx(orb(-72,.62,1.67,(0,.0,1.635),50),orb(-86,.33,1.655,(0,.015,1.632),50),sm(u,0,.42))
''',dict(bpm=66,still=.12,amp=0,cere=1))
body('leg1',1,"CAMS['full']=lambda t,u:orb(-104+18*u,1.85-.25*u,.58,(0,0,.52),50)\n",dict(bpm=100))
body('hr1',2,"CAMS['full']=lambda t,u:mx(orb(-34,1.30,1.40,(0,-.02,1.28),50),orb(-4,.74,1.34,(.015,-.02,1.285),50),sm(u))\n",dict(bpm=112))
LOOP="CY=1.0; SP=abs(VEL)*.98/2\ndef studio(d): y=((np.arange(40)*SP+d*.98+12)%(40*SP))-13; BA.set(np.tile(np.eye(3),(40,1,1)),np.stack([0*y,y,0*y+.001],-1))\n"
body('sh1',1,LOOP+"CAMS['full']=lambda t,u:orb(-30,3.35,1.08,(0,0,.92),50)\n",dict(bpm=120),sx=.17,dur=49/24); body('gl3',1,LOOP+"CAMS['full']=lambda t,u:orb(38,2.9,.92,(0,0,.80),50)\n",dict(bpm=120),sx=.21,dur=49/24)
body('cal1',1,"CAMS['full']=lambda t,u:orb(142+34*u,1.62-.2*u,.50,(0,0,.44),50)\n",dict(bpm=104),sx=.08)
body('bp1',3,"CAMS['full']=lambda t,u:orb(-26+22*u,1.65-.2*u,1.32,(0,-.02,1.22),50)\n",dict(bpm=72,still=.12,amp=0),sx=.20)
body('hb1',2,"CAMS['full']=lambda t,u:mx(orb(30,1.7,1.36,(0,-.02,1.26),50),orb(4,.66,1.33,(.015,-.02,1.285),50),sm(u))\n",dict(bpm=66,still=.12,amp=0))
body('wrn',3,"P(heartm)['Base Color'].default_value=(1,.05,.03,1); P(heartm)['Emission Color'].default_value=(1,.05,.02,1)\nCAMS['full']=lambda t,u:orb(-20+18*u,1.35-.2*u,1.40,(0,-.02,1.30),50)\n",dict(bpm=110,still=.12,amp=0),sx=.16)
old=json.load(open('shots.json')); FATC=old['fat1']['ev']['SHOTCODE'] if 'FATK=[1.0]' in old['fat1']['ev']['SHOTCODE'] else None; fs=w(24,'shrank')-B('fat1')
json.dump(FATC,open('fatcode.json','w')) if FATC and not os.path.exists('fatcode.json') else None; FATC=json.load(open('fatcode.json')); FATC=FATC[:FATC.index("\nCAMS['full']")]
body('fat1',3,FATC+f"\n_po=pose\ndef pose(t): FATK[0]=1-.13*sm(t,{fs:.2f},{fs+3.6:.2f}); return _po(t)\nCAMS['full']=lambda t,u:orb(-26+36*u,.86-.10*u,1.20,(0,-.03,1.125),50)\n",dict(bpm=66,still=.12,amp=0),sx=.20)
# ---- close-ups
rnd('mus1','w_musc.py',2,e('mus1',open=w(7,'open'))); rnd('mus2','w_musc.py',2,dict(open=-1.0,sugar=round(w(14,'hungry')-B('mus2'),3)))
rnd('no1','w_no.py',2,dict(e('no1',fast=w(9,'faster')-.2,feel=w(10,'feel')-.1),no=99,relax=99),base='n1',lens=1.22); rnd('no3','w_no.py',2,dict(feel=-1,fast=-1,**e('no3',no=w(10,'release')-.1,relax=w(10,'Relax')-.05)),base='n3',lens=1.75); rnd('no2','w_no.py',2,{},base='n2',lens=1.25)
own=json.load(open('owncode.json')) if os.path.exists('owncode.json') else old['c3']['sub']; json.dump(own,open('owncode.json','w')); rnd('cel3','s_cell.py',2,e('cel3',own=w(15,'open')-.25),base='d6b',lens=1.26,sub=own)
rnd('h2','w_hip.py',3,dict(e('h2',shrink=w(27,'shrunk')-.1,grow=w(27,'grown')-.1),amt=.17)); rnd('ped','w_ped.py',2,e('ped',ten=w(29,'steps')-.15)); rnd('sc1','w_scale.py',2,dict(on=.55))
for n,v in V.items(): v['dur']=v.get('dur') or round((round(need(n)*FPS)+4)/FPS,5)
V['pk2']['dur']=round((round((w(1,'inside')+.45-B('pk2'))*FPS)+3)/FPS,5)      # the outside view keeps running during the scan wipe
V['stp']['dur']=max(V['stp']['dur'],2.9+BY['one']['dur']+.2)
for n in('tr1','tr2','tr3'): V[n]['dur']=round(BY['tri']['dur']+.2,3)
V['gl1']['ev']['ph0']=round(((GO)/.98)%1,4)
if __name__=='__main__':
    for s in R:
        if s['src'].startswith('d:'): pass
    json.dump(dict(shots=R,starts=S,total=T),open('timelineW.json','w'),indent=0); tot={}; Q={}
    COST={'w_park.py':3.8,'w_stairs.py':3.4,'w_body.py':6.5,'w_musc.py':8,'w_no.py':8,'s_cell.py':6,'w_hip.py':12,'w_ped.py':3,'w_scale.py':3.5}; L=[]
    for n,v in V.items():
        x=dict(py=v['py'],base=v.get('base',n),dur=round(v['dur'],5),ev=v['ev'],step=v['step'],lens=v.get('lens',1.0),sub=v.get('sub',[]))
        for k in('sx','sy','roll','bright'):
            if k in v: x[k]=v[k]
        Q[n]=x; f=round(v['dur']*FPS)//v['step']+1; c=f*COST[v['py']]*(.45 if v.get('res') else 1); L.append((n,v['step'],v.get('res','1024x576'),f,c))
    json.dump(Q,open('shots.json','w'),indent=0); json.dump({s['name']:s for s in R},open('byname.json','w'))
    open('qW.txt','w').write('\n'.join(f'{n} {k} {r}' for n,k,r,f,c in L)+'\n')
    if len(sys.argv)>1:
        for s in R: print(f"{s['t0']:7.2f} {s['dur']:5.2f} {s['name']:6s} {s['src']:9s} off {s.get('off',0):5.2f} rate {s.get('rate',1):5.2f}")
    print('total',T,'shots',len(R),'renders',len(L),'frames',sum(x[3] for x in L),'est. worker minutes',round(sum(x[4] for x in L)/60)); print(' '.join(f'{n}:{f}' for n,k,r,f,c in L))
