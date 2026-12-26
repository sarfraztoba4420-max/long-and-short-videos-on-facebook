# electrical storm in the brain (seizure): glass head from the side, real brain, lightning across its surface. EV: hit (time it starts), cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); K=10.0; from mathutils.bvhtree import BVHTree; exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read())
src=open(BPD+'organs.py').read(); exec(src[src.index('def load('):src.index('def weld(')])
V,F=max(load('v1.3/models/VH_M_Skin.glb').values(),key=lambda q:len(q[0])); keep=V[:,2]>.52; F=[f for f in F if all(keep[i] for i in f)]; SKIN=glass('skin',(.10,.50,1),.70,.22,.012); mesh('skin',V*K,F,SKIN)
W_=('gyr','cereb','pons','lobule','cune','pole','operc','medulla'); L_=load('v2.0/models/3d-vh-m-allen-brain.glb',lambda n:any(w in n for w in W_)); VV=[];FF=[];k=0
for n,(v,f) in L_.items(): VV.append(v*K); FF+=[tuple(i+k for i in g) for g in f]; k+=len(v)
BV=np.concatenate(VV); brm=mat('brain',(.84,.46,.42),.34,.6,.10,14,bd=.02); bo=mesh('brain',BV,FF,brm); ex=bo.data.attributes.new('ex','FLOAT','POINT'); nt=brm.node_tree; a_=nt.nodes.new('ShaderNodeAttribute'); a_.attribute_name='ex'; mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.0; nt.links.new(a_.outputs['Fac'],mu.inputs[0]); nt.links.new(mu.outputs[0],P(brm)['Emission Strength']); P(brm)['Emission Color'].default_value=(1,.10,.03,1); brm.cycles.emission_sampling='NONE'
BH=BVHTree.FromPolygons(BV.tolist(),FF); C0=(BV.max(0)+BV.min(0))/2; print('brain centre',C0.round(2),BV.min(0).round(2),BV.max(0).round(2))
em=mat('eye',(.92,.95,1),.15,.9,emit=.25); irm=mat('iris',(.05,.15,.30),.2,.8,emit=.2)
for s_ in(1,-1): ec=A3([.0365*s_,-.083,.810])*K; mesh('e',A3(ball(20,14,.115)[0])+ec,ball(20,14)[1],em); mesh('ir',A3(ball(16,10,.062)[0])*A3([1,.35,1])+ec+A3([0,-.10,0]),ball(16,10)[1],irm)
NB=34; bolt=mat('bolt',(1,.95,.8),.4,0,emit=9,ec=(1,.72,.30)); BT=[Tube('b',26,bolt,5) for _ in range(NB)]; bolt2=mat('bolt2',(.8,.9,1),.4,0,emit=8,ec=(.45,.70,1)); [setattr(BT[i].o.data.materials,'__len__',None) if False else BT[i].o.data.materials.__setitem__(0,bolt2) for i in range(0,NB,3)]
def surfp(d): h=BH.ray_cast(Vector(C0+d*3.),Vector(-d))[0]; return A3(h) if h else C0+d*.6
def rdir(r): a=r.uniform(-1.9,1.2); z=r.uniform(-.25,1.0); return A3([math.cos(a)*math.sqrt(max(0,1-z*z)),math.sin(a)*math.sqrt(max(0,1-z*z)),z])
BANK=[]
for i in range(150):
    r=random.Random(i*7+3); d0=rdir(r); d1=d0+A3([r.uniform(-1,1) for _ in range(3)])*.95; d1/=np.linalg.norm(d1); q=np.linspace(0,1,14); C=[]
    for f in q: d=d0*(1-f)+d1*f; d/=np.linalg.norm(d); C.append(surfp(d)+d*.030+A3([r.uniform(-1,1) for _ in range(3)])*.045*math.sin(math.pi*f)**.5)
    C=spline(A3(C),26); C[1:-1]+=np.array([[r.uniform(-.016,.016) for _ in range(3)] for _ in range(24)]); BANK.append(C)
BM=np.array([c.mean(0) for c in BANK]); studio((.030,.070,.145),(.004,.010,.028),.52,(1.0,1.1)); light((9,-7,13),900,4,(1,.95,.90),tuple(C0)); light((8,6,6),240,5,(.55,.75,1),tuple(C0)); light((-6,2,12),900,4,(.35,.60,1),tuple(C0)); FL=light((4,-4,10),0,2,(1,.70,.40),tuple(C0)); sc.cycles.transparent_max_bounces=12; sc.cycles.max_bounces=3; rs=np.random.default_rng(5); FD=rs.normal(size=(9,3)); FD/=np.linalg.norm(FD,axis=1)[:,None]; DN=(BV-C0)/np.linalg.norm(BV-C0,axis=1)[:,None]
def pose(t):
    h=EV['hit']; k=sm(t,h-.25,h+.25); E_=np.zeros(len(BV),np.float32); g=0
    for i,b in enumerate(BT):
        f=t*(7.0+i%4)+i*.37; j=int(f); f-=j; r=random.Random(j*131+i); on=r.random()<(.06+.80*k); b.o.hide_render=not on
        if on: b.set(BANK[r.randrange(150)],np.linspace(.020,.006,26)*(1.15-f)*(1. if i%3 else 1.25)); g+=1
    for i,d in enumerate(FD): E_+=np.clip((DN@d-.72)/.28,0,1)*max(0,math.sin(t*(13+i*2.3)+i*1.9))**2
    ex.data.foreach_set('value',(.03+E_*(.06+.62*k)).astype(np.float32)); bo.data.update(); FL.data.energy=300*k*(max(0,math.sin(t*31))**3+max(0,math.sin(t*47+1))**4); keys([(a,b_,c_,d,tuple(g_),h_) for a,b_,c_,d,g_,h_ in EV['cam']],t); s=.030*k; co.location=Vector(A3(co.location)+A3([s*math.sin(t*61),s*math.sin(t*53+1),s*math.sin(t*71+2)])); return dict(brain=tuple(C0+A3([0,0,.75])),mid=tuple(C0))
run(pose)
