# the sugar's real route (BodyParts3D organs of one body). 1 unit = 10 cm
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); from bpgeo import *; import pickle; K=.1; O0=A3([0,-11,115]); L_=lambda X:(A3(X,float)-O0)*K; rnd=random.Random(3)
SV,SF=outer(); SV,SF=sub(SV,SF,(SV[:,2]>78)&(np.abs(SV[:,0])<24)); skin=glass('skin',(.12,.50,1),.50,.22,.010); SK=mesh('skin',L_(SV),SF.tolist(),skin)
def organ(n,m): V,F=part(n); return mesh(n,L_(V),F.tolist(),m)
AL=lambda a:a
eso=mat('eso',(.78,.36,.32),.4,.5,.3,5,bd=.03,alpha=.42); sto=mat('sto',(.80,.34,.30),.35,.6,.4,4,bd=.04,alpha=.42); duo=mat('duo',(.86,.46,.36),.35,.6,.4,6,bd=.03,alpha=.55); jej=mat('jej',(.88,.46,.40),.35,.6,.5,7,bd=.03); col=mat('col',(.62,.34,.30),.45,.4,.4,5,bd=.03,alpha=.16); liv=mat('liv',(.42,.09,.06),.32,.6,.3,4,bd=.03,col2=(.50,.13,.08),cs=2.5,alpha=.95,emit=.01,ec=(1,.35,.08)); pan=mat('pan',(.92,.62,.34),.45,.4,.9,14,bd=.04,col2=(.84,.48,.24),cs=9,emit=.01,ec=(1,.75,.15)); gb=mat('gb',(.12,.30,.10),.3,.6); pvm=mat('pv',(.10,.16,.55),.3,.6,emit=.25,ec=(.1,.3,1),alpha=.42); spl=mat('spl',(.36,.05,.10),.35,.5)
OB={n:organ(n,m) for n,m in(('FMA7131',eso),('FMA7148',sto),('FMA7206',duo),('FMA7207',jej),('FMA7208',jej),('FMA14543nsn',col),('FMA7197',liv),('FMA7198nsn',pan),('FMA7202',gb),('FMA7196',spl)) if os.path.exists(N+n+'.npz')}
CF=GEO+'gut.pkl'
if not os.path.exists(CF):
    G={}; V,F=part('FMA7131'); G['eso']=centre(V,F,(.3,-7.5,141.5),26)[0]; V,F=part('FMA7206'); G['duo']=centre(V,F,(-2.6,-15.2,109.5),34)[0]; V,F=part('FMA7207'); G['jej']=centre(V,F,G['duo'][-1],420)[0]; pickle.dump(G,open(CF,'wb'))
G=pickle.load(open(CF,'rb')); print('eso',G['eso'][0].round(1),G['eso'][-1].round(1),'duo',G['duo'][0].round(1),G['duo'][-1].round(1),'jej',G['jej'][0].round(1),G['jej'][-1].round(1),len(G['jej']))
mouth=[(0,-22.5,146.8),(0,-19.5,146.6),(0,-15.5,146.2),(0,-11.8,144.6)]; stom=[(2.6,-9.6,116.0),(5.6,-11.6,115.2),(7.4,-13.0,113.0),(6.6,-14.6,110.6),(4.2,-15.8,109.0),(1.4,-16.6,108.2),(-1.2,-16.4,108.2),(-2.3,-15.6,108.6)]
PATH=spline(A3(mouth+[tuple(p) for p in G['eso'][::3]]+stom+[tuple(p) for p in G['duo'][1::3]]+[tuple(p) for p in G['jej'][2:150:3]]),1400); S_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(PATH,axis=0),axis=1))]); at=lambda s:np.stack([np.interp(s,S_,PATH[:,c]) for c in range(3)],-1); sE=S_[np.argmin(np.linalg.norm(PATH-A3(stom[0]),axis=1))]; sP=S_[np.argmin(np.linalg.norm(PATH-A3(stom[-1]),axis=1))]; sD=S_[np.argmin(np.linalg.norm(PATH-G['duo'][-1],axis=1))]; print('path cm',S_[-1].round(1),'stomach at',sE.round(1),'pylorus',sP.round(1),'end of duodenum',sD.round(1))
# portal route: small veins of the bowel -> superior mesenteric vein (right of the midline, behind the neck of the pancreas) -> portal vein -> liver
PV=spline(A3([(1.5,-14.2,93),(.4,-14.0,97),(-.3,-13.8,101),(-.3,-13.7,104.5),(-.6,-13.4,107),(-1.8,-13.0,109.6),(-3.2,-12.6,111.8)]),90); LB=[spline(A3([PV[-1]]+q),50) for q in([(-4.6,-12.4,112.8),(-6.6,-12.2,113.2),(-8.6,-11.6,113.6)],[(-2.4,-13.2,113.2),(.2,-14.4,114.0),(3.0,-15.0,114.8)],[(-4.8,-12.2,113.8),(-6.0,-11.4,115.6),(-6.6,-10.6,117.2)])]; TR=[spline(A3([p0,((A3(p0)+A3(p1))/2+A3([0,.5,0])),p1]),40) for p0,p1 in(((8,-14,100),PV[34]),((-6.4,-14,97),PV[20]),((5.5,-14,95),PV[16]),((-2.5,-14.4,92),PV[4]))]
VS=[]
for C,r0,r1 in [(PV,.42,.62)]+[(q,.42,.16) for q in LB]+[(q,.14,.26) for q in TR]: v=Tube('pv',len(C),pvm,12); v.set(L_(C),np.linspace(r0,r1,len(C))*K); VS.append(v)
glu=mat('glu',(1,.72,.12),.3,.5,emit=1.0,ec=(1,.50,.03)); fru=mat('fru',(1,.10,.62),.3,.5,emit=1.0,ec=(1,.04,.42)); ins=mat('ins',(.15,.9,1),.3,.5,emit=1.1,ec=(.02,.70,1))
light((-7,-10,8),900,4,(1,.94,.88)); light((8,-8,1),420,5,(.65,.8,1)); light((0,9,6),700,5,(.35,.6,1)); BG.inputs['Color'].default_value=(.003,.010,.026,1); sc.cycles.transparent_max_bounces=11
def look(p,tg,l=50): aim(L_(p),L_(tg),l)
if SHOT=='d3':
    NP=300; B1=Batch('s',*ball(8,6,.019),NP,glu); q=A3([rnd.random() for _ in range(NP)]); jit=A3([[rnd.gauss(0,1) for _ in range(3)] for _ in range(NP)]); [setattr(P(m)['Alpha'],'default_value',a) for m,a in((liv,.14),(pan,.0),(jej,1),(pvm,.0),(spl,.0),(gb,.0),(col,.0))]
    def head(t): return np.interp(t,[0,.25,1.9,EV['sto']+.25,EV['si']-.12,EV['si']+.35,T],[4,8,sE*.86,sE+9,sP-1,sP+14,sP+78])
    def pose(t):
        h=head(t); s=h-q**1.2*np.interp(t,[0,1.5,EV['si'],T],[8,30,sP-sE+8,62]); X=at(np.clip(s,0,S_[-1])); w_=np.where((s>sE)&(s<sP),1.05,.26)*np.clip((s-2)/6,.4,1); X=X+jit*w_[:,None]*.62+.12*np.sin(t*5+jit*3); k=np.where(s<=.5,1e-4,1.0)*(1+.25*np.sin(t*9+jit[:,0]*5)); B1.set(np.eye(3)[None]*k[:,None,None],L_(X))
        P(sto)['Emission Strength'].default_value=0; z=np.interp(t,[0,.5,1.9,EV['sto'],EV['si'],T],[146,143,122,113,109,101.5]); r=np.interp(t,[0,.5,EV['sto'],EV['si'],T],[46,50,40,39,40]); a=math.radians(np.interp(t,[0,T],[-34,16])); look((r*math.sin(a),-12-r*math.cos(a),z+4),(np.interp(t,[0,1.9,EV['sto'],T],[0,.5,3.2,.6]),-12,z))
        return dict(sto=L_((6.6,-16,112)),si=L_((2.0,-17,99)),eso=L_((.4,-9,128)),front=L_(at(np.array([h]))[0]))
elif SHOT=='d6':
    NP=240; B1=Batch('i',*ball(8,6,.015),NP,ins); V,_=part('FMA7198nsn'); src=V[[rnd.randrange(len(V)) for _ in range(NP)]]; q=A3([rnd.random() for _ in range(NP)]); [setattr(P(m)['Alpha'],'default_value',a) for m,a in((liv,.10),(jej,.0),(sto,.09),(duo,.62),(spl,1),(gb,.0),(eso,.0),(col,.0))]; C=np.concatenate([PV[38:]]+[LB[0]]); jt=A3([[rnd.gauss(0,1) for _ in range(3)] for _ in range(NP)])
    def pose(t):
        a=sm(t,.0,EV['pan']+.2); P(pan)['Emission Strength'].default_value=.05+.55*a*(1+.35*math.sin(t*9)); g=np.clip((t-EV['ins']+.35-q*.9)/1.1,0,1); m=PV[40]; 
        X=[]
        for i in range(NP): f=g[i]; j=int(f**1.5*(len(C)-1)); w_=min(1,f*2.2); X.append(src[i]*(1-w_)+C[j]*w_+jt[i]*.16)
        k=np.where((g<=0)|(g>=.995),1e-4,np.minimum(1,g*8)); B1.set(np.eye(3)[None]*k[:,None,None],L_(A3(X))); u=t/T; b=math.radians(-20+34*u); r=41-7*sm(u); look((1+r*math.sin(b),-12-r*math.cos(b),108.5),(.6,-12.5,106.2)); return dict(pan=L_((3.2,-15,106.8)),duo=L_((-5.2,-13,105)))
else:      # d7: both sugars ride the portal vein; most of the fructose stays in the liver
    NP=320; Bg=Batch('g',*ball(8,6,.021),NP//2,glu); Bf=Batch('f',*ball(8,6,.023),NP//2,fru); q=A3([rnd.random() for _ in range(NP)]); jt=A3([[rnd.gauss(0,1) for _ in range(3)] for _ in range(NP)]); tr=[rnd.randrange(4) for _ in range(NP)]; br=[rnd.randrange(3) for _ in range(NP)]; [setattr(P(m)['Alpha'],'default_value',a) for m,a in((jej,.20),(sto,.0),(duo,.20),(spl,.0),(col,.0),(pan,.42),(eso,.0),(gb,1),(liv,.50))]
    RT=[]
    for i in range(NP): j=[34,20,16,4][tr[i]]; C=np.concatenate([TR[tr[i]],PV[j:],LB[br[i]]]); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); RT.append((C,s))
    lv=part('FMA7197')[0]; tgt=[lv[rnd.randrange(len(lv))]*.62+A3([-5.0,-12.4,113.0])*.38 for _ in range(NP)]
    def pose(t):
        u=t/T; X=[];k=[]; lit=sm(t,EV['liv']-.9,T)
        for i in range(NP):
            C,s=RT[i]; ph=(t*.52+.55-q[i]*1.35); f=ph%1.0 if ph>0 else -1; d=f*s[-1]; p=A3([np.interp(d,s,C[:,c]) for c in range(3)])+jt[i]*.17; kk_=1.0 if f>0 else 1e-4
            if i%2 and ph>1: g=min(1,(ph-1)*2.2); p=A3([np.interp(s[-1],s,C[:,c]) for c in range(3)])*(1-g)+tgt[i]*g+jt[i]*.1; kk_=1.15      # fructose settles in the liver
            X.append(p); k.append(kk_*min(1,max(1e-4,f*12 if ph<1 else 1)))
        X=L_(A3(X)); k=A3(k)*(1+.2*np.sin(t*8+q*20)); Bg.set(np.eye(3)[None]*k[::2,None,None],X[::2]); Bf.set(np.eye(3)[None]*k[1::2,None,None],X[1::2]); P(liv)['Emission Strength'].default_value=.02+.42*lit*(1+.25*math.sin(t*7)); b=math.radians(24-40*u); r=46-8*sm(u); look((-1.6+r*math.sin(b),-12-r*math.cos(b),107+4*u),(-1.8,-12.5,104.6+3.4*sm(u))); return dict(liv=L_((-6.0,-17.5,113.5)),pv=L_((-.4,-14,103.5)))
for o_ in bpy.data.objects:
    if o_.type=='MESH' and P(o_.data.materials[0])['Alpha'].default_value<=.001 if (o_.type=='MESH' and 'Principled BSDF' in o_.data.materials[0].node_tree.nodes) else False: o_.hide_render=True
if __name__=='__main__': run(pose)
