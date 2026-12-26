# see-through walking man: real anatomy (BodyParts3D, one body) on a measured walking cycle. metres, ground z=0, he faces -y, x = his left
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); from bpgeo import part as _p1,outer,sub; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp3d'); import want as WT
N2='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz2/'; K=.0107; OY=7.0; rnd=random.Random(5)
def prt(i):
    if os.path.exists(N2+i+'.npz'): d=np.load(N2+i+'.npz'); return d['V'].astype(float)*100,d['F']
    return _p1(i)
ss=lambda v,a,b:(lambda q:q*q*(3-2*q))(np.clip((np.asarray(v,float)-a)/(b-a),0,1))
JH,JK,JA,JS,JE,JW=(A3(q) for q in((8.09,-9.3,81.97),(7.3,-6.25,42.75),(7.24,-6.6,6.2),(16.27,-7.21,132.43),(20.97,-6.55,105.3),(26.2,-11.2,82.4))); MX=A3([-1,1,1])
def rx(d): a=math.radians(d); c,s=math.cos(a),math.sin(a); return A3([[1,0,0],[0,c,-s],[0,s,c]])
def ry(d): a=math.radians(d); c,s=math.cos(a),math.sin(a); return A3([[c,0,s],[0,1,0],[-s,0,c]])
def rz(d): a=math.radians(d); c,s=math.cos(a),math.sin(a); return A3([[c,-s,0],[s,c,0],[0,0,1]])
def rax(ax,d): return np.array(Matrix.Rotation(math.radians(d),3,Vector(ax)))
# --- weights: 0 trunk, 1-3 left thigh/shank/foot, 4-6 right, 7-9 left upper arm/forearm/hand, 10-12 right
def wleg(V,side,hip=(90,78),knee=(48.0,37.5),ank=(10.5,5.0)):
    z=V[:,2]; W=np.zeros((len(V),13)); th=ss(z,*hip) if hip else np.ones(len(V)); sh=ss(z,*knee) if knee else np.zeros(len(V)); ft=ss(z,*ank) if ank else np.zeros(len(V)); k=1+3*side; W[:,0]=1-th; W[:,k]=th*(1-sh); W[:,k+1]=th*sh*(1-ft); W[:,k+2]=th*sh*ft; return W
def warm(V,side,a=None):
    z=V[:,2]; W=np.zeros((len(V),13)); a=np.ones(len(V)) if a is None else a; fa=ss(z,109,101.5); ha=ss(z,102,84); k=7+3*side; W[:,0]=1-a; W[:,k]=a*(1-fa); W[:,k+1]=a*fa*(1-ha); W[:,k+2]=a*fa*ha; return W
def wfix(V,b): W=np.zeros((len(V),13)); W[:,b]=1; return W
def xb(z): return np.interp(z,[60,72,84,92,100,105,112,120,128,138],[19.5,19.5,19.2,17.2,16.2,15.5,15.0,15.0,14.5,13.5])
def wskin(V):
    x,z=V[:,0],V[:,2]; ax=np.abs(x); W=np.zeros((len(V),13)); arm=np.where(z>112,ss(ax-xb(z),-2.2,3.0),((ax>xb(z))&(z>58)).astype(float))
    for s in(0,1):
        q=(x>0) if s==0 else (x<=0); 
        if not q.any(): continue
        zc=71+15*np.clip(ax[q]/13,0,1); th=ss(z[q],zc+7,zc-7); L=wleg(V[q],s,None); L=L*th[:,None]; L[:,0]=1-th; A_=warm(V[q],s); W[q]=L*(1-arm[q])[:,None]+A_*arm[q][:,None]
    return W
SK_=[]      # (object, rest vertices in cm, [(bone, weights)])
def add(o,V,W): SK_.append((o,V,[(b,W[:,b][:,None]) for b in range(13) if W[:,b].max()>1e-4])); return o
def mk(items,m,name='p'):      # join parts (V,F,W) that share a material into one object
    VV=[];FF=[];WW=[];k=0
    for V,F,W in items: VV.append(V); FF.append(np.asarray(F)+k); WW.append(W); k+=len(V)
    V=np.concatenate(VV); return add(mesh(name,V*K,np.concatenate(FF).tolist(),m),V,np.concatenate(WW))
def both(i,wf,cut=None):      # a left-side part and its mirror image
    V,F=prt(i)
    if cut: V,F=sub(V,F,V[:,2]<cut)
    return [(V,F,wf(V,0)),(V*MX,F[:,::-1],wf(V*MX,1))]
def flowmat(name,col,glow,n,base=.25,peak=2.2,alpha=1):
    m=mat(name,col,.3,.4,emit=.1,ec=glow,alpha=alpha); nt=m.node_tree; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='s'; v=nt.nodes.new('ShaderNodeValue'); v.name='ph'; g=nt.nodes.new('ShaderNodeValue'); g.name='gain'; g.outputs[0].default_value=1
    def M(op,a,b=None):
        q=nt.nodes.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: nt.links.new(x,q.inputs[i])
        return q.outputs[0]
    f=M('FRACT',M('SUBTRACT',M('MULTIPLY',at.outputs['Fac'],n),v.outputs[0])); w_=M('POWER',M('SINE',M('MULTIPLY',f,math.pi)),3.0); nt.links.new(M('MULTIPLY',M('ADD',M('MULTIPLY',w_,peak),base),g.outputs[0]),P(m)['Emission Strength']); return m
def setph(m,x,g=1): m.node_tree.nodes['ph'].outputs[0].default_value=x; m.node_tree.nodes['gain'].outputs[0].default_value=g
# --- materials
SKIN=glass('skin',(.12,.52,1),.62,.24,.014); bone=mat('bone',(.80,.73,.58),.5,.3,.12,60,bd=.002,alpha=.92); thor=mat('thor',(.80,.74,.62),.5,.3,alpha=.17); heartm=mat('hrt',(.62,.05,.05),.32,.6,emit=.55,ec=(1,.05,.03)); art=flowmat('art',(.72,.02,.03),(1,.10,.05),3.2,.35,2.0); vein=flowmat('vein',(.03,.10,.55),(.10,.38,1),2.4,.25,1.6); lungm=mat('lung',(.80,.42,.42),.5,.3,.3,40,bd=.004,alpha=.15); brm=mat('brain',(.86,.52,.48),.4,.5,emit=.06,ec=(1,.45,.35)); livm=mat('liv',(.42,.09,.06),.35,.5,alpha=.75); gutm=mat('gut',(.86,.46,.40),.4,.5,alpha=.26)
musm=mat('mus',(.50,.055,.045),.42,.4,.55,70,bd=.003,stretch=(5,5,.6)); tendm=mat('ten',(.88,.80,.66),.4,.4)
nt=musm.node_tree; at_=nt.nodes.new('ShaderNodeAttribute'); at_.attribute_name='act'; mu_=nt.nodes.new('ShaderNodeMath'); mu_.operation='MULTIPLY'; mu_.inputs[1].default_value=.62; nt.links.new(at_.outputs['Fac'],mu_.inputs[0]); nt.links.new(mu_.outputs[0],P(musm)['Emission Strength']); P(musm)['Emission Color'].default_value=(1,.10,.015,1); MUG=mu_
# --- body
SV,SF=outer(); SW=wskin(SV); _h=(SV[:,2]<76)&(np.abs(SV[:,0])>xb(SV[:,2])); _d=76-SV[_h][:,2]; _n=40; _q=(np.arange(_n)+.5)/_n; _a=np.radians(62)*ss(_d[:,None]*_q[None],0,13); SV[_h]=np.stack([SV[_h][:,0],SV[_h][:,1]-(np.sin(_a).mean(1)*_d),76-np.cos(_a).mean(1)*_d],1); _k=(SV[:,2]>95)|(SV[:,2]<66.5)|(np.abs(SV[:,0])>xb(SV[:,2])); _V,_F=sub(SV,SF,_k); SKO=add(mesh('skin',_V*K,_F.tolist(),SKIN),_V,wskin(_V))
legbone=[('FMA24475',lambda V,s:wfix(V,1+3*s)),('FMA24478',lambda V,s:wfix(V,2+3*s)),('FMA24481',lambda V,s:wfix(V,2+3*s)),('FMA24487',lambda V,s:.45*wfix(V,1+3*s)+.55*wfix(V,2+3*s))]+[(f'FMA{i}',lambda V,s:wfix(V,3+3*s)) for i in(24483,24498,24501,24508,24510,24512,24514,24516,24522,24524,24526,24529,32635,32637,32639,32641,32643,32645,32647,230988,32651,32653,32655,32657,32659,43254)]
armbone=[('FMA13323',lambda V,s:wfix(V,0)),('FMA13396',lambda V,s:wfix(V,0)),('FMA23131',lambda V,s:wfix(V,7+3*s)),('FMA23465',lambda V,s:warm(V,s)),('FMA23468',lambda V,s:warm(V,s))]
IT=[]
for i,wf in legbone+armbone: IT+=both(i,wf)
IT+=both('FMA16587',lambda V,s:wfix(V,0))+[(*prt(i),wfix(prt(i)[0],0)) for i in WT.spine+WT.disks]; BO=mk(IT,bone,'bones')
TH=mk([(*prt(i),wfix(prt(i)[0],0)) for i in WT.ribs+WT.cart],thor,'ribs')
# leg muscles: (part, hip blend, knee blend, ankle blend, activity windows in % of the step cycle: start, end, height)
CA=[(8,54,1.,1)]; HA=[(78,111,1.,0)]; VA_=[(88,119,1.,0)]; TA=[(57,111,.85,0)]
MU=[('FMA22329',(88,71),None,None,[(91,117,1.,0)]),('FMA22331',(90,76),None,None,[(94,138,.9,0)]),('FMA22426',(90,74),None,None,[(96,130,.5,0)]),('FMA38929',(90,76),(47,38),None,[(54,73,.6,0),(90,112,.4,0)]),('FMA38931',None,(47,38),None,VA_),('FMA38933',None,(47,38),None,VA_),('FMA38935',None,(47,38),None,VA_),('FMA22359',(78,66),(46,37),None,HA),('FMA22449',(78,66),(46,37),None,HA),('FMA45889',(78,66),(46,37),None,HA),('FMA45892',None,(46,37),None,HA),('FMA43884',(82,66),(46,37),None,[(60,80,.5,0)]),('FMA22355',(90,74),(46,37),None,[(60,80,.4,0)]),('FMA22457',(82,68),None,None,[(48,68,.6,0)]),('FMA22460',(80,66),None,None,[(48,68,.5,0),(90,112,.4,0)]),
 ('FMA45958',None,(47,36),(9,3),CA),('FMA45961',None,(47,36),(9,3),CA),('FMA22559',None,(200,199),(9,3),CA),('FMA22545',None,(200,199),(9,4),TA),('FMA22553',None,(200,199),(9,3),[(12,54,.6,1)]),('FMA22549',None,(200,199),(9,4),TA),('FMA22555',None,(200,199),(9,3),[(12,54,.5,1)])]
IT=[];AR=[]
for i,h,k,a,win in MU:
    for s,q in enumerate(both(i,lambda V,s:wleg(V,s,h,k,a),70 if i not in('FMA22329','FMA22331','FMA22426') else 999)): IT.append(q); AR.append((len(q[0]),s,win,q[0][:,2]))
MO=mk(IT,musm,'muscles'); AC=MO.data.attributes.new('act','FLOAT','POINT'); mk(both('FMA264844',lambda V,s:wleg(V,s,None,(200,199),(9,3))),tendm,'tendon')
def activity(p,win):
    y=0
    for a,b,h,late in win:
        u=((p*100-a)%100)/(b-a)
        if u<1: y=max(y,h*(math.sin(math.pi*u)**.8 if not late else (u**2.0*(1-u)**.55)/.2936))
    return min(1,y)
# --- vessels
def tube(C,r,m,wf,n=90,q=10,s0=0):
    C=spline(A3(C,float),n); t_=Tube('v',n,m,q); t_.set(C,np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r)); V=np.empty(n*q*3,np.float32); t_.o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); L_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))])*K+s0; a=t_.o.data.attributes.new('s','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(L_,q).astype(np.float32)); add(t_.o,V,wf(V)); return L_[-1]
AO=[]
for i,m in(('FMA3736',art),('FMA3768',art),('FMA3784',art),('FMA14765',art),('FMA14766',art),('FMA18806',art),('FMA18807',art),('FMA3941',art),('FMA4058',art),('FMA3953',art),('FMA4694',art),('FMA4720',vein),('FMA10951',vein)):
    V,F=prt(i); o=mesh('gv',V*K,F.tolist(),m); a=o.data.attributes.new('s','FLOAT','POINT'); hz=np.where(V[:,2]>128,V[:,2]-128+np.abs(V[:,0]),0); d=(130-V[:,2])*(V[:,2]<=128)+hz; a.data.foreach_set('value',((d if m is art else -d)*K).astype(np.float32)); add(o,V,wfix(V,0))
FA=[(5.0,-15.3,82.8),(6.3,-15.4,78),(6.9,-14.2,72),(7.0,-12.4,66),(6.8,-10.0,60),(7.1,-7.6,55),(7.7,-5.3,50),(7.9,-4.2,46),(8.0,-3.5,42),(8.1,-3.7,38),(8.2,-4.3,33),(8.1,-4.9,26),(7.6,-4.9,18),(6.8,-4.1,10),(6.1,-4.2,5),(6.4,-6.6,2.6)]; ATA=[(8.4,-4.9,37),(8.9,-5.3,34.6),(9.8,-6.4,32.5),(9.7,-6.8,24),(9.4,-7.5,15),(8.4,-9.0,8.6),(7.9,-11.3,5.7),(7.9,-14,4.2)]; DFA=[(6.9,-13.6,75),(9.0,-11.6,70),(9.9,-9.4,62),(9.6,-8.0,54)]
BRA=[(8.5,-10.1,134.6),(12.5,-9.6,132.5),(15.8,-8.6,127.5),(18.0,-8.4,119),(19.4,-8.6,110),(20.8,-9.2,104.5),(23.4,-11.4,96),(25.2,-13.0,86)]; ULN=[(20.8,-9.2,104.5),(21.4,-9.4,97),(22.6,-11.0,89),(23.6,-12.4,83)]
V0=[(-1.4,-11.8,98),(.2,-11.0,95.6),(2.4,-10.6,93),(4.2,-12.6,87),(4.5,-14.6,82.8),(5.5,-14.6,78),(6.2,-13.4,72),(6.4,-11.6,66),(6.3,-9.2,60),(6.7,-6.9,55),(7.2,-4.6,50),(7.3,-3.5,46),(7.4,-2.9,42),(7.5,-3.1,38),(7.4,-3.8,33),(7.3,-4.4,26),(6.8,-4.4,18),(6.1,-3.6,10),(5.6,-3.8,5)]
wl=lambda s:(lambda V:wleg(V,s,(84,74),(47,37.5),(9,4))); wa=lambda s:(lambda V:warm(V,s,ss(np.abs(V[:,0]),11,17)))
for s in(0,1):
    q=A3 if s==0 else (lambda C:A3(C,float)*MX)
    tube(q(FA),[.50,.46,.36,.30,.24,.20,.14],art,wl(s),150,12,.50); tube(q(ATA),[.20,.18,.12],art,wl(s),70,10,.98); tube(q(DFA),[.30,.22,.14],art,wl(s),40,10,.56); tube(q(BRA),[.36,.30,.24,.16],art,wa(s),90,10,.12); tube(q(ULN),[.2,.15],art,wa(s),40,10,.42)
    tube(q(V0)[::-1],[.16,.24,.30,.40,.52,.62],vein,wl(s),150,12,0)
    # neck and head arteries: carotids through the skull base (canal, siphon beside the pituitary), cerebral branches, vertebrals through the real holes of C6-C1, basilar
    W0=lambda V:wfix(V,0); CV=prt(('FMA4058','FMA3941')[s])[0]; c0=CV[CV[:,2]>CV[:,2].max()-.35].mean(0); c0=c0 if s==0 else c0*A3([-1,1,1]); SU=prt(('FMA4694','FMA3953')[s])[0]*(1 if s==0 else A3([-1,1,1])); v0=SU[np.abs(SU[:,0]-3.3)<.35].mean(0)
    s1=tube(q([tuple(c0-A3([0,0,.4])),(2.2,-10.75,140.3),(2.45,-10.35,142.4),(2.75,-9.75,145),(2.78,-9.35,148),(2.6,-9.35,150.5),(2.3,-9.65,151.5),(1.5,-10.35,152.0),(1.06,-10.75,152.7),(1.0,-11.35,153.35),(.95,-12.1,153.42),(.95,-12.58,153.85),(1.05,-12.32,154.35),(1.12,-11.95,154.68),(1.2,-11.65,154.95)]),[.30,.31,.24,.21,.20,.19,.18,.17],art,W0,150,12,.12)
    if EV.get('cere',2)!=1: tube(q([(2.4,-10.4,142.2),(2.3,-11.0,144.2),(2.95,-11.0,146.6),(4.3,-10.2,149.2),(5.5,-9.9,151.4),(6.3,-10.0,153.6),(6.62,-10.5,156),(6.45,-11.5,158.6),(5.9,-12.4,160.6)]),[.19,.17,.13,.09,.05],art,W0,90,10,.165)
    va=tube(q([tuple(v0),(2.35,-8.75,137.0),(1.85,-8.3,139.3),(1.75,-8.24,140.6),(1.6,-8.66,141.9),(1.61,-8.72,143.2),(1.65,-8.6,144.6),(2.05,-8.5,146.1),(2.8,-8.36,147.6),(2.95,-7.7,148.7),(2.3,-6.95,149.15),(1.45,-7.05,149.35),(.85,-7.95,149.9),(.42,-9.05,150.75),(.04,-9.95,151.5)]),[.17,.15,.15,.14,.13],art,W0,130,10,.10)
    if s==0: tube([(0,-9.85,151.4),(0,-10.55,152.0),(0,-10.85,152.8),(0,-10.6,153.9)],[.16,.17,.16],art,W0,30,10,va)
    HB=EV.get('cere',2)
    if HB>0:
        tube(q([(1.2,-11.65,154.95),(2.0,-11.9,155.05),(2.9,-11.9,155.25),(3.7,-11.6,155.6),(4.3,-10.95,156.3),(4.6,-9.8,157.0),(4.95,-8.5,157.8),(5.5,-7.2,158.4),(6.05,-6.2,159.0)][:4 if HB==1 else None]),[.15,.13,.10,.07] if HB>1 else [.15,.12,.09],art,W0,70,8,s1)
        tube(q([(1.2,-11.65,154.95),(.75,-12.2,155.1),(.24,-12.6,155.2),(.16,-13.6,155.6),(.16,-14.5,156.8),(.16,-14.4,158.2),(.16,-13.2,159.3),(.16,-11.4,159.9),(.16,-9.4,160.0),(.16,-7.6,159.7)]),[.11,.11,.09,.06],art,W0,70,8,s1)
        tube(q([(1.13,-11.8,154.8),(1.0,-11.0,154.35),(.85,-10.45,154.0)]),[.05,.05],art,W0,16,7,s1)
        if HB>1: tube(q([(0,-10.6,153.9),(.7,-10.5,154.0),(1.5,-9.6,154.2),(1.75,-8.3,154.5),(1.5,-6.8,154.9),(1.15,-5.3,155.3),(.8,-3.6,155.8),(.5,-2.2,156.2)]),[.11,.11,.09,.06],art,W0,60,8,va+.03)
        if HB>1: tube(q([(3.7,-11.6,155.6),(4.4,-11.9,156.9),(5.0,-11.6,158.3),(5.5,-11.0,159.6),(5.6,-10.1,160.9)]),[.10,.08,.05],art,W0,40,8,s1+.03); tube(q([(4.3,-10.95,156.3),(5.3,-10.2,156.3),(6.15,-9.0,155.95),(6.65,-7.6,155.7)]),[.09,.07,.05],art,W0,36,8,s1+.04)
# --- organs
HV=[(prt(i)[0],prt(i)[1],None) for i in('FMA7274',)]; HVV=HV[0][0]; HO=mesh('heart',HVV*K,HV[0][1].tolist(),heartm); HC=HVV.mean(0); add(HO,HVV,wfix(HVV,0)); HI=len(SK_)-1
CO_=mk([(*prt(i),wfix(prt(i)[0],0)) for i in('FMA3802','FMA4685','FMA3862nsn','FMA3840nsn','FMA3895')],mat('cor',(.85,.12,.06),.3,.5,emit=.5,ec=(1,.2,.05)),'coronaries'); CI=len(SK_)-1; mk([(*prt('FMA66326'),wfix(prt('FMA66326')[0],0))],mat('pa',(.12,.16,.55),.35,.5,emit=.15,ec=(.1,.3,1)),'pulmonary')
LU=mk([(*prt(i),wfix(prt(i)[0],0)) for i in WT.lung[:5]],lungm,'lungs'); LI=len(SK_)-1; LUV=SK_[LI][1]; mk([(*prt(i),wfix(prt(i)[0],0)) for i in('FMA7394','FMA7409')],mat('tra',(.75,.80,.85),.4,.4,alpha=.5),'trachea')
mk([(*prt(i),wfix(prt(i)[0],0)) for i in WT.brain if i not in('FMA72713','FMA72714')],brm,'brain'); HPM=mat('hippo',(1,.62,.10),.3,.5,emit=.2,ec=(1,.50,.05)); mk([(*prt(i),wfix(prt(i)[0],0)) for i in('FMA72713','FMA72714')],HPM,'hippocampus')
mk([(*prt(i),wfix(prt(i)[0],0)) for i in('FMA7197',)],livm,'liver'); mk([(*prt(i),wfix(prt(i)[0],0)) for i in('FMA7148','FMA7206','FMA7207','FMA7208','FMA14543nsn')],gutm,'gut')
ew=mat('eye',(.62,.78,.90),.2,.9,emit=.08,alpha=.55); ei=mat('iris',(.03,.10,.20),.2,.8,emit=.08); bv,bf=ball(18,12,1); EC=A3([3.15,-16.9,152.6]); mk([(A3(bv)*1.18+EC*A3([s,1,1]),bf,wfix(bv,0)) for s in(1,-1)],ew,'eyes'); mk([(A3(bv)*A3([.60,.22,.60])+EC*A3([s,1,1])+A3([0,-1.06,0]),bf,wfix(bv,0)) for s in(1,-1)],ei,'iris')
# --- shorts and shoes made from the body's own surface, pushed outward and smoothed
def shell(keep,off,it,thick=None):
    V,F=sub(SV,SF,keep); W=wskin(V)
    for _ in range(1):      # one round of midpoint subdivision for a smoother outline
        E_={}; nv=[tuple(v) for v in V]; nw=[w_ for w_ in W]; nf=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in E_: E_[k]=len(nv); nv.append(tuple((A3(nv[a])+A3(nv[b]))/2)); nw.append((nw[a]+nw[b])/2)
            return E_[k]
        for a,b,c in F.tolist(): x,y,z=mid(a,b),mid(b,c),mid(c,a); nf+=[(a,x,z),(x,b,y),(z,y,c),(x,y,z)]
        V,F,W=A3(nv),A3(nf),A3(nw)
    n=np.zeros_like(V); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(n,F[:,i],fn) for i in range(3)]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; ed=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0); X=V.copy(); dg=np.zeros(len(V)); np.add.at(dg,ed[:,0],1); np.add.at(dg,ed[:,1],1)
    for _ in range(it): s_=np.zeros_like(X); np.add.at(s_,ed[:,0],X[ed[:,1]]); np.add.at(s_,ed[:,1],X[ed[:,0]]); X=X*.4+.6*s_/dg[:,None]
    n2=np.zeros_like(X); fn=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]); [np.add.at(n2,F[:,i],fn) for i in range(3)]; n2/=np.linalg.norm(n2,axis=1)[:,None]+1e-9; return X+n2*np.asarray(off(X)).reshape(-1,1),F,W
ax_=np.abs(SV[:,0]); TV=SV[(SV[:,2]>58)&(SV[:,2]<100)&(ax_<np.minimum(xb(SV[:,2])-.2,18.4))]
def ring(z,side,off,n=56,h=2.4):      # support outline of the body at height z, pushed out by off
    q=TV[np.abs(TV[:,2]-z)<h]; q=q[(np.abs(q[:,0])>4.5)|(q[:,2]>87)|(q[:,1]>-6)]; q=q if side is None else q[q[:,0]*side>.3]; c=A3([(q[:,0].max()+q[:,0].min())/2,(q[:,1].max()+q[:,1].min())/2]); a=2*np.pi*np.arange(n)/n; d=np.stack([np.cos(a),np.sin(a)],1); sup=((q[:,:2]-c)@d.T).max(0); r=np.array([min(sup[k]/max(.25,d[i]@d[k]) for k in range(n) if d[i]@d[k]>.25) for i in range(n)]); 
    for _ in range(3): r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
    return np.c_[c+d*(r+off)[:,None],np.full(n,z)]
IT=[]
for side,zs,of in((None,np.linspace(97.5,75,16),lambda z:.9+.25*ss(z,90,78)),(1,np.linspace(82,64.5,15),lambda z:.9+1.0*ss(z,76,64)),(-1,np.linspace(82,64.5,15),lambda z:.9+1.0*ss(z,76,64))):
    V=np.concatenate([ring(z,side,float(of(z))) for z in zs]+([ring(75,None,-2.0)] if side is None else [])); n=56; m=len(V)//n; V=V.reshape(m,n,3)
    for _ in range(4): V[1:-1]=(V[:-2]+2*V[1:-1]+V[2:])/4
    V=V.reshape(-1,3); F=[(a*n+b,a*n+(b+1)%n,(a+1)*n+(b+1)%n) for a in range(m-1) for b in range(n)]+[(a*n+b,(a+1)*n+(b+1)%n,(a+1)*n+b) for a in range(m-1) for b in range(n)]; W=wskin(V*A3([.985,1,1])) if side is None else wleg(V,0 if side>0 else 1,(88,73),None,None); IT.append((V,A3(F),W))
shm=mat('shorts',(.030,.050,.12),.85,0,.35,30,bd=.006,stretch=(1,1,.35)); mk(IT,shm,'shorts'); nh=56; _hf=A3([(b,(b+1)%nh,nh+(b+1)%nh) for b in range(nh)]+[(b,nh+(b+1)%nh,nh+b) for b in range(nh)]); _out=lambda V:np.concatenate([r.mean(0)+(r-r.mean(0))*A3([1.022,1.022,1]) for r in V.reshape(-1,nh,3)]); hem=mat('hem',(.55,.75,.95),.7,0); mk([(_out(q[0][-nh*2:]),_hf,q[2][-nh*2:]) for q in IT[1:]]+[(_out(IT[0][0][:nh*2]),_hf,IT[0][2][:nh*2])],hem,'hem')
V,F,W=shell(SV[:,2]<9.6,lambda X:.55+0*X[:,2],3); lo=V[:,2]<1.9; V[lo,2]=np.minimum(V[lo,2],-1.2)*1.0; V[lo,2]=np.where(V[lo,2]<-1.2,-2.4,V[lo,2]); shu=mat('shoe',(.02,.33,.62),.55,.2,.25,120,bd=.002); so_=add(mesh('shoes',V*K,F.tolist(),shu),V,W); a_=so_.data.attributes.new('rz','FLOAT','POINT'); a_.data.foreach_set('value',V[:,2].astype(np.float32)); nt=shu.node_tree; q_=nt.nodes.new('ShaderNodeAttribute'); q_.attribute_name='rz'; g_=nt.nodes.new('ShaderNodeMapRange'); g_.inputs['From Min'].default_value=.55; g_.inputs['From Max'].default_value=.95; nt.links.new(q_.outputs['Fac'],g_.inputs['Value']); m_=nt.nodes.new('ShaderNodeMix'); m_.data_type='RGBA'; m_.inputs['A'].default_value=(.88,.88,.86,1); m_.inputs['B'].default_value=(.02,.33,.62,1); nt.links.new(g_.outputs['Result'],m_.inputs['Factor']); nt.links.new(m_.outputs['Result'],P(shu)['Base Color']); SOLE=(V[V[:,2]<.5],W[V[:,2]<.5])
# --- walking cycle (same as the park scene): hip, knee, ankle angles in degrees over one cycle, left heel strike at 0
_g=np.linspace(0,1,201)
def _s(k,v):
    k=np.array(k)/100; y=np.interp(_g,k,v)
    for _ in range(60): y[:-1]=(np.roll(y[:-1],1)+2*y[:-1]+np.roll(y[:-1],-1))/4; y[-1]=y[0]
    return y
hip=_s([0,10,30,50,60,72,86,100],[31,28,6,-16,-6,20,34,31]); kne=_s([0,14,38,50,62,73,86,96,100],[5,17,5,12,40,62,34,4,5]); ank=_s([0,7,20,42,52,63,76,100],[0,6,-2,-10,-2,19,2,0]); I_=lambda y,x:float(np.interp(x%1,_g,y)); CY=.98
def rig(ph,amp=1.0):
    R=np.tile(np.eye(3),(13,1,1)); Q_=np.zeros((13,3)); C_=A3([0,-6,0]); tp,tt=-4.5*amp*math.cos(2*math.pi*ph),5.0*amp*math.cos(2*math.pi*ph)
    for s,q in((0,0.),(1,.5)):
        M=MX if s else A3([1,1,1]); h,k,a=(amp*I_(y,ph+q) for y in(hip,kne,ank)); jh,jk,ja=JH*M,JK*M,JA*M; Rt,Rs,Rf=rx(-h),rx(-(h-k)),rx(-(h-k)+a); jh2=C_+rz(tp)@(jh-C_); jk2=jh2+Rt@(jk-jh); ja2=jk2+Rs@(ja-jk)
        for b,(r,j,j2) in enumerate(((Rt,jh,jh2),(Rs,jk,jk2),(Rf,ja,ja2))): R[1+3*s+b]=r; Q_[1+3*s+b]=j2-r@j
        sg=-1 if s else 1; sw=-amp*math.cos(2*math.pi*(ph+q-.03)); f=22*sw+3; e=30+13*sw; js,je,jw=JS*M,JE*M,JW*M; hx=(js-je)/np.linalg.norm(js-je); Ru=rz(tt)@rx(-f)@ry(sg*9)@rax(hx,-sg*34); Re=Ru@rx(-e); fx=(je-jw)/np.linalg.norm(je-jw); Rh=Re@rax(fx,-sg*48); js2=C_+rz(tt)@(js-C_); je2=js2+Ru@(je-js)
        for b,(r,j,j2) in enumerate(((Ru,js,js2),(Re,je,je2),(Rh,je,je2))): R[7+3*s+b]=r; Q_[7+3*s+b]=j2-r@j
    return R,Q_,tp,tt
def lbs(V,WL,G):
    R,Q_,tp,tt=G; X=np.zeros_like(V)
    for b,w_ in WL:
        if b==0:
            th=np.radians(np.interp(V[:,2],[0,95,118,138,148],[tp,tp,tt,tt,0])); c,s=np.cos(th),np.sin(th); Y=V.copy(); y=V[:,1]+6; Y[:,0]=V[:,0]*c-y*s; Y[:,1]=V[:,0]*s+y*c-6
        else: Y=V@R[b].T+Q_[b]
        X+=w_*Y
    return X
SOLE=(SOLE[0],[(b,SOLE[1][:,b][:,None]) for b in range(13) if SOLE[1][:,b].max()>1e-4])
def place(ph,amp=1.0,beat=0.,breath=0.):
    G=rig(ph,amp); z=lbs(SOLE[0],SOLE[1],G)[:,2].min(); off=A3([1.5*amp*math.cos(2*math.pi*(ph-.28)),OY,-z])
    for n,(o,V,WL) in enumerate(SK_):
        if o.hide_render: continue
        if n in(HI,CI): V=HC+(V-HC)*(1-.085*beat)
        elif n==LI: V=V*A3([1+.05*breath,1+.05*breath,1])+A3([0,.05*breath*8,-.6*breath])
        setv(o,(lbs(V,WL,G)+off)*K)
    v=np.concatenate([np.full(n,activity(ph+(.5 if s else 0),win)*amp) for n,s,win,_ in AR]); AC.data.foreach_set('value',v.astype(np.float32)); MO.data.update()
    def pt(p,W): V=A3([p],float); return (lbs(V,[(b,W(V)[:,b][:,None]) for b in range(13)],G)[0]+off)*K
    lg=lambda s:(lambda V:wleg(V,s)); tr=lambda V:wfix(V,0)
    return dict(heart=pt(HC,tr),brain=pt((0,-14,157),tr),hippo=pt((2.6,-9.4,154.8),tr),calfL=pt((8,1.5,30),lg(0)),calfR=pt((-8,1.5,30),lg(1)),thighL=pt((9,-15,62),lg(0)),thighR=pt((-9,-15,62),lg(1)),hamL=pt((8.5,-1.5,60),lg(0)),shinL=pt((9,-10,26),lg(0)),footL=pt((8,-14,2),lg(0)),footR=pt((-8,-14,2),lg(1)),belly=pt((0,-17,103),tr),neck=pt((1.8,-11,140),tr),chest=pt((0,-16,125),tr),pelvis=pt((0,-8,86),tr),head=pt((0,-9,165),tr),lungL=pt((8,-14,128),tr),lungR=pt((-8,-14,128),tr))
# --- studio: dark floor with light bars sliding past at walking speed
def speed():
    y=[]; F0=[(SOLE[0][SOLE[0][:,0]>0],)]
    for ph in np.linspace(.12,.42,16): G=rig(ph); V=SOLE[0]; X=lbs(V,SOLE[1],G); L=V[:,0]>0; j=np.argsort(X[L][:,2])[:30]; y.append((ph,X[L][:,1].mean()))
    a=A3(y); return float(np.polyfit(a[:,0],a[:,1],1)[0])/CY*K
VEL=speed(); print('walking speed m/s',round(VEL,2)); flo=mat('floor',(.012,.026,.052),.9,0,spec=0); mesh('floor',[(-30,-30,-.001),(30,-30,-.001),(30,30,-.001),(-30,30,-.001)],[(0,1,2,3)],flo,False); bar=mat('bar',(.05,.35,.8),.4,0,emit=1.6,ec=(.06,.42,1)); BA=Batch('bars',[(-1,-.012,0),(1,-.012,0),(1,.012,0),(-1,.012,0)],[(0,1,2,3)],40,bar); RL=[mesh('rail',[(x-.012,-30,.001),(x+.012,-30,.001),(x+.012,30,.001),(x-.012,30,.001)],[(0,1,2,3)],bar,False) for x in(-1.0,1.0)]
def studio(d): y=((np.arange(40)*.75+d+12)%30)-18; BA.set(np.tile(np.eye(3),(40,1,1)),np.stack([0*y,y,0*y+.001],-1))
light((-2.2,-2.6,2.8),75,1.4,(1,.94,.88),(0,0,1)); light((2.6,-1.4,1.4),34,1.6,(.55,.78,1),(0,0,1)); light((.4,3.0,2.4),70,1.8,(.35,.62,1),(0,0,1.1)); BG.inputs['Color'].default_value=(.003,.012,.030,1); sc.cycles.transparent_max_bounces=14
def orb(az,r,z,tg,l=50): q=math.radians(az); return A3([r*math.sin(q)+tg[0],-r*math.cos(q)+tg[1],z]),A3(tg,float),l      # azimuth 0 = in front of him, 90 = his left side
def mx(p,q,k): return tuple(p[i]*(1-k)+q[i]*k for i in range(3))
CAMS=dict(full=lambda t,u:mx(orb(-64,3.6,1.02,(0,-.05,.90)),orb(-26,3.2,1.18,(0,-.05,.96)),sm(u)))
def only(**k):      # keep(name=False) hides an object group
    for o,_,_ in SK_:
        for n,v in k.items():
            if o.name.split('.')[0]==n: o.hide_render=not v
def pose(t):
    u=t/T; ph=t/CY+EV.get('ph0',0); bpm=EV.get('bpm',96); b=wave(t*bpm/60); setph(art,t*bpm/60*.9); setph(vein,-t*.9 if False else t*.8); br=.5-.5*math.cos(2*math.pi*t/2.6); r=place(ph if 'still' not in EV else EV['still'],EV.get('amp',1.0),b,br); studio(VEL*t if 'still' not in EV else 0); P(heartm)['Emission Strength'].default_value=.45+.9*b; aim(*CAMS['full'](t,u)); return r
if 'SHOTCODE' in EV: exec(EV['SHOTCODE'])
run(pose)
