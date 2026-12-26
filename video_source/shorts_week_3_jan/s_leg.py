# real leg anatomy (BodyParts3D): bones, calf muscles, deep and superficial veins, arteries. 1 unit = 10 cm
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); from bpgeo import *; from mathutils.bvhtree import BVHTree; K=.1
SV,SF=outer(); lk=(SV[:,0]>.4)&(SV[:,0]<19)&(SV[:,2]<(58 if SHOT!='t8' else 62)); SV,SF=sub(SV,SF,lk); BT=BVHTree.FromPolygons(SV.tolist(),SF.tolist())
def mk(n,m,smooth=True): V,F=part(n) if isinstance(n,str) else n; return mesh('p',V*K,F.tolist(),m,smooth)
def under(P,d=.45):      # keep a surface vein just beneath the skin
    o=[]
    for p in P: h=BT.find_nearest(Vector(p)); o.append(A3(h[0])-A3(h[1])*d)
    return A3(o)
def flowmat(name,col,glow,n,base=.25,peak=2.2,alpha=1):
    m=mat(name,col,.3,.4,emit=.1,ec=glow,alpha=alpha); nt=m.node_tree; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='s'; v=nt.nodes.new('ShaderNodeValue'); v.name='ph'
    def M(op,a,b=None,c=None):
        q=nt.nodes.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: nt.links.new(x,q.inputs[i])
        return q.outputs[0]
    f=M('FRACT',M('SUBTRACT',M('MULTIPLY',at.outputs['Fac'],n),v.outputs[0])); w_=M('POWER',M('SINE',M('MULTIPLY',f,math.pi)),3.0); nt.links.new(M('ADD',M('MULTIPLY',w_,peak),base),P(m)['Emission Strength']); m['ph']=1; return m
def setph(m,x): m.node_tree.nodes['ph'].outputs[0].default_value=x
class FTube(Tube):
    def __init__(s,C,r,m,n=150,q=12):
        s.C=spline(C,n)*K; L_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(s.C,axis=0),axis=1))]); super().__init__('v',n,m,q); s.r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)) if np.ndim(r) else [0,1],r if np.ndim(r) else [r,r])*K; s.set(s.C,s.r); a=s.o.data.attributes.new('s','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(L_,q).astype(np.float32))
# --- course of the vessels, placed from the measured muscles and bones of this leg (left leg)
PT=A3([(7.4,-8.6,1.9),(6.5,-5.6,2.4),(5.95,-4.2,3.8),(5.9,-3.9,6),(6.6,-4.0,10),(7.2,-4.3,14),(7.7,-4.9,18),(8.1,-5.1,22),(8.5,-4.9,26),(8.6,-4.8,30),(8.4,-4.4,34),(8.1,-3.7,38),(8.0,-3.4,42),(7.9,-4.2,46),(7.7,-5.3,50),(7.2,-6.4,54),(6.9,-7.6,58)])
PE=A3([(9.9,-3.4,4.6),(9.75,-3.6,8),(9.6,-4.2,12),(9.7,-4.5,18),(9.8,-4.6,24),(9.5,-4.7,30),(8.8,-4.6,33.5),(8.3,-4.1,36)]); GS=under(A3([(6.6,-13.5,4.6),(5.4,-9.5,6.0),(5.0,-7.3,8.5),(5.5,-6.6,12),(5.4,-6.3,16),(4.8,-6.0,20),(4.0,-5.6,25),(3.4,-5.2,30),(3.5,-5.0,35),(3.0,-5.2,40),(2.4,-6.2,45),(2.2,-7.6,50),(2.0,-9.2,57)])); SS=np.concatenate([under(A3([(10.4,-5.0,3.6),(10.0,-3.0,7),(8.9,-1.4,13),(8.4,-.2,20),(8.1,.8,27),(8.0,.6,33)])),A3([(8.0,-.9,38),(8.0,-2.4,41.5),(8.0,-3.3,43.5)])]); AT=A3([(8.4,-4.9,37),(8.9,-5.3,34.6),(9.8,-6.4,32.5),(9.7,-6.8,24),(9.4,-7.5,15),(8.4,-9.0,8.6),(7.9,-11.3,5.7),(7.9,-14,4.2)])
off=lambda P_,dx,dy=0:P_+A3([dx,dy,0])
bone=mat('bone',(.82,.74,.58),.5,.3,.15,6,bd=.02); musc=mat('mus',(.52,.05,.04),.42,.4,.7,7,bd=.03,stretch=(5,5,.6),alpha=.34); tend=mat('ten',(.88,.80,.66),.4,.4,alpha=.55); deepm=mat('dm',(.45,.05,.045),.45,.3,.6,7,bd=.03,stretch=(5,5,.6),alpha=.22)
vein=flowmat('vein',(.03,.10,.55),(.10,.38,1),.62,.35,2.0); art=flowmat('art',(.70,.02,.03),(1,.10,.05),.42,.25,2.4); skin=glass('skin',(.12,.55,1),.55,.24,.012)
BONES=['FMA24475','FMA24478','FMA24481','FMA24487','FMA24483','FMA24498','FMA24501','FMA24508','FMA24510','FMA24512','FMA24514','FMA24516','FMA24522','FMA24524','FMA24526','FMA24529','FMA32635','FMA32637','FMA32639','FMA32641','FMA32643','FMA32645','FMA32647','FMA230988','FMA32651','FMA32653','FMA32655','FMA32657','FMA32659','FMA43254']
OB=[]; ANI={}
if SHOT!='t8':
    BV=[];BF=[];k=0
    for n in BONES:
        V,F=part(n); 
        if n=='FMA24475': V,F=sub(V,F,V[:,2]<60)
        BV.append(V); BF.append(F+k); k+=len(V)
    OB.append(mesh('bones',np.concatenate(BV)*K,np.concatenate(BF).tolist(),bone))
    for n,m in(('FMA45958',musc),('FMA45961',musc),('FMA22559',musc),('FMA264844',tend),('FMA65019',deepm),('FMA22545',deepm),('FMA22553',deepm)): o=mk(n,m); OB.append(o); ANI[n]=(o,part(n)[0]*K)
    VT=[FTube(off(PT,-.36,.05),[.10,.18,.21,.23,.26,.30,.33,.34],vein),FTube(np.concatenate([off(PT[:10],.40,.08),PT[10:12]+A3([.1,.05,0])]),[.09,.18,.22,.26],vein),FTube(np.concatenate([PE,PT[11:12]]),[.14,.18,.22],vein),FTube(GS,[.10,.14,.17,.20],vein),FTube(SS,[.10,.14,.16],vein)]
    ATs=[FTube(off(PT,.02,-.30)[::-1],[.30,.28,.24,.17,.14],art),FTube(AT,[.17,.16,.12],art),FTube(np.concatenate([off(PT[10:11],.2,-.3),PE[::-1]+A3([.0,-.25,0])]),[.15,.13,.10],art)]
    OB+=[v.o for v in VT+ATs]
skM=skin if SHOT!='t8' else mat('sk',(.78,.50,.38),.52,.25,.12,30,bd=.004); SK=mesh('skin',SV*K,SF.tolist(),skM); OB.append(SK); S0=SV*K
MIR=[]
for o in OB:
    c=o.copy(); c.data=o.data if SHOT!='t8' else o.data.copy(); sc.collection.objects.link(c); c.scale=(-1,1,1); MIR.append(c)
N0=np.cross(S0[SF[:,1]]-S0[SF[:,0]],S0[SF[:,2]]-S0[SF[:,0]]); VN=np.zeros_like(S0); [np.add.at(VN,SF[:,i],N0) for i in range(3)]; VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-12
if SHOT=='t8':
    nt=skM.node_tree; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='red'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(at.outputs['Fac'],mx.inputs['Factor']); mx.inputs['A'].default_value=(.78,.50,.38,1); mx.inputs['B'].default_value=(.72,.10,.07,1); nt.links.new(mx.outputs['Result'],P(skM)['Base Color']); P(skM)['Subsurface Weight'].default_value=.12; P(skM)['Subsurface Scale'].default_value=.05
    RA=SK.data.attributes.new('red','FLOAT','POINT'); MIR[-1].data.attributes.new('red','FLOAT','POINT')
light((-6,8,8),520,3,(1,.95,.9),(0,0,2.4)); light((6,7,2),240,4,(.6,.78,1),(0,0,2.4)); light((0,-7,6),420,4,(.4,.65,1),(0,0,2.4)); light((-5,-2,-1.5),80,3,(.5,.7,1),(0,0,1)); BG.inputs['Color'].default_value=(.003,.012,.03,1); sc.cycles.transparent_max_bounces=16
if SHOT=='t8': BG.inputs['Color'].default_value=(.02,.035,.05,1); mesh('fl',[(-60,-60,-.02),(60,-60,-.02),(60,60,-.02),(-60,60,-.02)],[(0,1,2,3)],mat('floor',(.05,.08,.10),.35,.3),False)
def belly(o,X,k,c,z0,z1):      # the muscle belly shortens and thickens around its own axis
    Y=X.copy(); z=X[:,2]; g=np.exp(-((z-(z0+z1)/2)/((z1-z0)*.30))**2); ax=np.stack([np.full(len(z),c[0]),np.full(len(z),c[1])],1); Y[:,:2]=ax+(X[:,:2]-ax)*(1+.20*k*g)[:,None]; Y[:,2]=z+k*.10*np.clip((z1-z)/(z1-z0),0,1); setv(o,Y)
def cam_(az,r,z,tg,l=50): a=math.radians(az); aim((tg[0]+r*math.sin(a),tg[1]+r*math.cos(a),z),tg,l)      # azimuth 0 = straight behind the legs
def pose(t):
    u=t/T; sq=0
    if SHOT=='t2':
        P(musc)['Alpha'].default_value=.30; setph(art,1.35*t); setph(vein,.33*t+.10*math.sin(t*4)); e=sm(t,EV['up']-.3,EV['up']+.5); P(art)['Alpha'].default_value=1; cam_(-34+38*u,7.4-.6*u,2.9,(0,-.55,2.45))
    if SHOT=='t3b':
        q=sm(t,.0,.35); P(musc)['Alpha'].default_value=.34+.60*q; P(tend)['Alpha'].default_value=.55+.4*q; sq=max(0,math.sin((t-.25)*5.2)) if t>.25 else 0; setph(vein,.4*t+.5*sq); setph(art,1.2*t); cam_(-16+16*u,5.2-.7*u,3.1,(.55,-.3,2.9))
        for n,c,z0,z1 in(('FMA45958',(.58,-.28),1.9,4.6),('FMA45961',(1.02,-.18),2.0,4.5),('FMA22559',(.83,-.42),1.2,3.8)): belly(*ANI[n],sq,c,z0,z1)
    if SHOT=='t5b':
        k=sm(t,.1,T); g=sm(t,EV['ank']-1.0,EV['ank']+.7); setph(vein,.10*t); setph(art,1.1*t); P(musc)['Alpha'].default_value=.22; z=S0[:,2]; w_=np.exp(-((z-.95)/.62)**2)*np.clip((z+.02)/.5,0,1); setv(SK,S0+VN*(.13*g*w_)[:,None]); skin.node_tree.nodes[skin['em']].inputs['Color'].default_value=(.12+.6*g*0,.55,1,1)
        for v in VT: z=v.C[:,2]; v.set(v.C,v.r*(1+.55*k*np.clip((3.6-z)/2.4,0,1)))
        P(vein)['Base Color'].default_value=(.03+.10*k,.10-.06*k,.55-.20*k,1); e=sm(u); cam_(-30+24*u,6.8-2.5*e,2.6-1.35*e,(.72*e,-.5,2.3-1.25*e))
    if SHOT=='t8':
        g=sm(t,EV['sw']-.35,EV['sw']+1.3); z=S0[:,2]; w_=np.exp(-((z-2.7)/1.25)**2)*(z>.3)+.55*np.exp(-((z-.9)/.5)**2); w_=np.clip(w_,0,1); br=.10*math.sin(t*5)*g; setv(SK,S0+VN*(.17*g*w_)[:,None]); RA.data.foreach_set('value',((.62+br)*g*w_).astype(np.float32)); SK.data.update(); cam_(20-34*u,8.2-1.0*sm(u),3.2-.3*u,(.25*sm(u),-.4,2.5))
    f=lambda x,y,z:(x*K,y*K,z*K); return dict(calf=f(8.1,.2,30),ank=f(8,-1.2,9),knee=f(8,-3,44),pv=f(7.9,-3.6,40),calfR=f(-8.1,.2,30),ach=f(7,-2,12),top=f(8,-4,52),vein=f(8.2,-5,24),anko=f(11.3,-3,8))
if __name__=='__main__': run(pose)
