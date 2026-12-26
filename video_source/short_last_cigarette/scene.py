import bpy,sys,math,os,random,time,json
import numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/long')
SHOT=sys.argv[1]; FR=sys.argv[2]          # "a:b:step" of frame numbers, 24 fps
RX,RY=(int(v) for v in (sys.argv[3] if len(sys.argv)>3 else '576x1024').split('x')); SMP=int(sys.argv[4]) if len(sys.argv)>4 else (5 if SHOT in('now','day1','plaque') else 8)
HERE='/tmp/claude-0/s/403302907423/scratchpad/cig'
D=json.load(open(HERE+'/shots.json')) if os.path.exists(HERE+'/shots.json') else {}
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def sm(x,a=0.0,b=1.0): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def mat(name,col,rough=.35,coat=.4,bump=0,bs=8,emit=0,ec=None,alpha=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; I=p.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.12
    if emit: m.cycles.emission_sampling='NONE'; I['Emission Color'].default_value=(*(ec or col),1); I['Emission Strength'].default_value=emit
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bs; n.inputs['Detail'].default_value=4
        b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.25
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs['Fac'],b.inputs['Height']); nt.links.new(b.outputs['Normal'],I['Normal'])
    return m
def mesh(name,V,F,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],F); me.update()
    me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); me.materials.append(m)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def light(loc,e,s,col,tgt=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
cam=bpy.data.cameras.new('c'); cam.lens=50; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
def aim(pos,tgt): co.location=pos; co.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); cam.dof.focus_distance=(Vector(tgt)-Vector(pos)).length
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']; BG.inputs['Color'].default_value=(.003,.010,.025,1)
sc.render.engine='CYCLES'; sc.cycles.samples=SMP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2 if SHOT in('now','day1','plaque') else 3; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
sc.render.use_persistent_data=True; sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.render.resolution_x,sc.render.resolution_y=RX,RY
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def disc(n=30,m=14,R=.36):
    V=[];F=[]
    for j in range(m+1):
        ph=-math.pi/2+math.pi*j/m; rr=math.cos(ph); h=math.sin(ph)*(.09+.46*rr**2)
        for i in range(n): a=2*math.pi*i/n; V.append((R*rr*math.cos(a),R*rr*math.sin(a),R*h*1.3))
    for j in range(m):
        for i in range(n): a=j*n+i; b=j*n+(i+1)%n; F.append((a,b,b+n,a+n))
    return V,F
def ball(n=12,m=8,r=1):
    V=[(r*math.cos(p)*math.cos(a),r*math.cos(p)*math.sin(a),r*math.sin(p)) for p in [-math.pi/2+math.pi*j/m for j in range(m+1)] for a in [2*math.pi*i/n for i in range(n)]]
    return V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)]
def pair(name,r,m):   # a two-atom molecule
    V,F=ball(24,16,r); n=len(V)
    return mesh(name,[(x-r*.6,y,z) for x,y,z in V]+[(x+r*.6,y,z) for x,y,z in V],F+[tuple(i+n for i in f) for f in F],m)
def inst(o): c=o.copy(); sc.collection.objects.link(c); return c
rbc=mat('rbc',(.55,.004,.008),.22,.7); O2=mat('o2',(.01,.38,.95),.25,.6,emit=.28); CO_=mat('co',(.015,.015,.02),.3,.8); NIC=mat('nic',(.75,.85,.05),.25,.6,emit=.55)
from mathutils import Euler
class Batch:      # many copies of one shape as a single mesh; far quicker to update than separate objects
    def __init__(b,name,V,F,n,m):
        b.V=np.asarray(V,float); k=len(b.V); b.n=n; F=[list(f) for f in F]
        b.o=mesh(name,np.tile(b.V,(n,1)),[tuple(i+k*j for i in f) for j in range(n) for f in F],m)
    def set(b,R,L):   # R (n,3,3) rotation*scale, L (n,3)
        co=np.einsum('nij,kj->nki',R,b.V)+L[:,None,:]; me=b.o.data; me.vertices.foreach_set('co',co.astype(np.float32).ravel()); me.update()
def E(x,y,z): return np.array(Euler((x,y,z)).to_matrix())
def pairV(r):
    V,F=ball(12,8,r); n=len(V); return [(x-r*.6,y,z) for x,y,z in V]+[(x+r*.6,y,z) for x,y,z in V],F+[tuple(i+n for i in f) for f in F]
random.seed(4)
# =============================================================== artery, long enough to travel down
if SHOT in('now','day1','plaque'):
    NT,NZ,L=60,200,26.0; TH=np.linspace(0,np.pi,NT+1); Z=np.linspace(-L/2,L/2,NZ+1)
    wob=np.array([[noise.noise(Vector((math.cos(t)*2,math.sin(t)*2,z*.8))) for t in TH] for z in Z])
    pn=np.array([[noise.noise(Vector((t*3,z*1.6,3))) for t in TH] for z in Z]); PZ=-5.2
    PH=np.maximum(0,np.exp(-((Z[:,None]-PZ)/2.0)**2)*(.12+.88*np.exp(-((TH[None]-.35)/1.15)**2))*1.75*(1+.22*pn)-.02)
    outer=mat('outer',(.42,.025,.03),.38,.5,.55,5); media=mat('media',(.62,.12,.11),.42,.3,.5,11); intima=mat('int',(.85,.36,.33),.28,.6,.25,9)
    plqc=mat('plq',(.98,.78,.25),.45,.2,.8,13); endo=mat('endo',(.55,.09,.09),.3,.6,.25,8)
    ct,st_=np.cos(TH),np.sin(TH)
    def radii(s):   # s = spasm: the muscle layer contracts, the wall thickens and the channel narrows
        ro=(2.55+wob*.10)*(1-.09*s); rm=(2.34+wob*.05)*(1-.10*s); ri=(1.98+wob*.03)*(1-.34*s); rp=ri+.05-PH*1.04*(1-.15*s); return ro,rm,ri,rp
    grid=[(j*(NT+1)+i,j*(NT+1)+i+1,(j+1)*(NT+1)+i+1,(j+1)*(NT+1)+i) for j in range(NZ) for i in range(NT)]
    def shell(R): return np.stack([R*ct,R*st_,np.repeat(Z[:,None],NT+1,1)],-1).reshape(-1,3)
    K=5
    def cut(R0,R1,side,b):
        i=0 if side==0 else NT; a,c=R0[:,i],R1[:,i]; k=np.arange(K)/(K-1); r=a[:,None]+(c-a)[:,None]*k
        y=-b*np.sin(np.pi*k)[None]*np.minimum(1,np.abs(c-a)*3)[:,None]; sg=1 if side==0 else -1
        return np.stack([sg*r,y,np.repeat(Z[:,None],K,1)],-1).reshape(-1,3)
    cgrid=[(j*K+k,j*K+k+1,(j+1)*K+k+1,(j+1)*K+k) for j in range(NZ) for k in range(K-1)]
    parts={}
    def setp(n,co_,F,m):
        if n not in parts: parts[n]=mesh(n,co_,F,m)
        else: me=parts[n].data; me.vertices.foreach_set('co',co_.astype(np.float32).ravel()); me.update()
    def artery(s):
        ro,rm,ri,rp=radii(s); mi=ri+.09; cap=np.minimum(mi,rp+.14)
        setp('o',shell(ro),grid,outer); setp('e',shell(rp),[f[::-1] for f in grid],endo)
        for sd in(0,1):
            setp(f'c1{sd}',cut(rm,ro,sd,.10),cgrid,outer); setp(f'c2{sd}',cut(mi,rm,sd,.14),cgrid,media)
            setp(f'c3{sd}',cut(rp,cap,sd,.10),cgrid,intima); setp(f'c4{sd}',cut(cap,mi,sd,.14),cgrid,plqc)
        return rp
    cells=[];coK=[];oK=[]      # gases bind to haemoglobin: mostly oxygen, a minority carbon monoxide in a smoker
    for i in range(150):
        th=random.uniform(.12,math.pi-.12) if random.random()<.78 else random.uniform(-1.2,-.3)
        for q in range(4):
            a=q*1.571+i; (coK if (SHOT in('now','day1') and i%2==0 and q==0) else oK).append((i,np.array([.24*math.cos(a),.24*math.sin(a),.10*(1 if q%2 else -1)]),E(a,a*2,0)))
        cells.append((random.random(),random.uniform(.05,1)**.6,th,random.uniform(0,6.3),random.uniform(0,6.3),random.uniform(.8,1.1)))
    nic=[(random.random(),random.uniform(.1,1)**.5,random.uniform(.1,math.pi-.1) if random.random()<.7 else random.uniform(-1.3,-.2),random.uniform(.7,1.25),random.random()) for _ in range(170 if SHOT!='plaque' else 0)]
    BR=Batch('cells',*disc(),len(cells),rbc); BO=Batch('o2s',*pairV(.058),len(oK),O2); BC=Batch('cos',*pairV(.085),len(coK),CO_) if coK else None; BN=Batch('nics',*ball(10,7,.085),len(nic),NIC) if nic else None
    light((-6,-8,6),900,4,(1,.95,.9)); light((7,-5,-2),350,5,(.75,.85,1)); light((0,-4,-9),420,4,(1,.9,.8),(0,0,-5)); light((4,6,3),700,3,(.4,.6,1))
    cam.dof.use_dof=True; cam.dof.aperture_fstop=1.1
    def pose(t,T):
        u=t/T
        if SHOT=='now': s=.35+.65*sm(t,.7,2.2); fade=1
        elif SHOT=='day1': s=1-sm(t,.5,T-.6); fade=1-sm(t,.9,T-1.2)
        else: s=0; fade=0
        rp=artery(s)
        base={'now':0,'day1':8,'plaque':16}[SHOT]; tt=base+t
        def lum(th,z): i=int(round(abs(th)/math.pi*NT)); j=int(np.clip(round((z+L/2)/L*NZ),0,NZ)); return rp[j,min(i,NT)]
        RR=[];LL=[]
        for ph,rad,th,rx,ry,k in cells:
            z=((ph*L-tt*2.0*(1.25-rad*.5))%L)-L/2; r=rad*max(0,lum(th,z)-.33); LL.append((r*math.cos(th),r*math.sin(th),z)); RR.append(E(rx+tt*.8,ry+tt*.55,0)*k)
        RR,LL=np.array(RR),np.array(LL); BR.set(RR,LL)
        for bt,ks in((BO,oK),(BC,coK)):
            if bt: bt.set(np.array([RR[i]@r for i,p,r in ks]),np.array([RR[i]@p+LL[i] for i,p,r in ks]))
        if BN:
            R2=[];L2=[]
            for ph,rad,th,k,cutv in nic:
                z=((ph*L-tt*1.7*(1.2-rad*.4))%L)-L/2; r=rad*max(0,lum(th,z)-.12); L2.append((r*math.cos(th),r*math.sin(th),z)); R2.append(np.eye(3)*max(k*min(1,max(0,(fade-cutv*.8)/.2)),1e-4))
            BN.set(np.array(R2),np.array(L2))
        if SHOT=='now': e=sm(t,0,1.1); z0=9.5-5.0*e-.9*u; aim((1.6-1.2*u,-4.5-9*e+1.2*u,z0+1.2),(0,0,z0))
        elif SHOT=='day1': aim((-1.6+2.6*u,-12.2-1.4*u,4.6-1.2*u),(0,0,3.6-1.0*u))
        else: e=sm(t,.1,1.5); z0=2.6-7.6*e; d=12.8-4.0*sm(t,1.3,T); aim((1.8*(1-e)-1.0*sm(t,2,T),-d,z0+.9),(.75*e,0,z0))
# =============================================================== one red cell, close up
if SHOT=='seats':
    V,F=disc(96,40,3.0); hero=mesh('hero',V,F,HM:=mat('h',(.55,.006,.01),.45,.0,.10,3)); HM.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.14; V,F=disc(); b0=mesh('r0',V,F,rbc); b0.location=(0,0,-99)
    cp=pair('co',.24,CO_); op=pair('o2',.20,O2); cp.location=op.location=(0,0,-99)
    pts=[]; ga=2.39996
    for i in range(20): r=2.55*math.sqrt((i+.6)/20); a=i*ga; pts.append((r*math.cos(a),r*math.sin(a)))
    def hz(r): rr=min(1,r/3.0); return 3.0*1.3*math.sqrt(max(0,1-rr*rr))*(.09+.46*rr**2)
    CO_IDX=[4,9,13]; seats=[]          # 3 of 20 = 15%, the upper end reported in smokers
    for i,(x,y) in enumerate(pts):
        a=inst(op); a.parent=hero; p=Vector((x,y,hz(math.hypot(x,y))+.13)); b=None
        if i in CO_IDX: b=inst(cp); b.parent=hero
        seats.append((a,b,p,random.uniform(0,3)))
    far=[(inst(b0),random.uniform(-6,6),random.uniform(4,11),random.uniform(-9,9),random.uniform(0,6),random.uniform(1.6,3)) for _ in range(26)]
    light((-6,-9,7),1100,4,(1,.95,.9)); light((7,-6,-3),500,5,(.7,.85,1)); light((2,7,5),1300,3,(.5,.65,1)); BG.inputs['Color'].default_value=(.05,.004,.006,1)
    cam.dof.use_dof=True; cam.dof.aperture_fstop=.35
    def pose(t,T):
        u=t/T; hero.rotation_euler=(1.02+.10*math.sin(t*.9),.12*math.sin(t*.7),t*.16)
        for q,(a,b,p,rz) in enumerate(seats):
            a.location=p; a.rotation_euler=(0,0,rz); a.scale=(1,1,1)
            if b:
                n=CO_IDX.index(q); off=D.get('off',1.3)+n*.42; on=D.get('on',3.6)+n*.32; e=sm(t,off,off+1.1); g=sm(t,on,on+.55)
                b.location=p+Vector((p.x*.9*e,p.y*.9*e,5.5*e*e+.05)); b.rotation_euler=(e*4,e*3,rz); b.scale=(max(1e-4,1-sm(t,off+.7,off+1.3)),)*3
                a.location=p+Vector((0,0,4.5*(1-g)**2)); a.scale=(max(1e-4,min(1,g*2.2)*(1+.35*math.sin(math.pi*min(1,g)))),)*3
        for o,x,y,z,r,k in far: o.location=(x,y,((z-t*1.6+9)%18)-9); o.rotation_euler=(r+t*.5,r*2+t*.4,0); o.scale=(k,)*3
        aim((.8-1.6*u,-13.5+3.2*u,1.2),(0,0,.1))
# =============================================================== whole heart
if SHOT in('beat','risk'):
    import heart2 as H
    keep=set(sc.objects); obs,root,M=H.load(False)
    light((-7,-9,6),1100,4,(1,.95,.9)); light((8,-6,-2),400,5,(.75,.85,1)); rim=light((3,8,4),1300,3,(.4,.6,1))
    vent=[o for n,o in obs.items() if ('ventricle' in n or 'septum' in n or 'descending' in n or 'circumflex' in n or 'marginal' in n or n in('left_coronary_artery','right_coronary_artery') or 'cardiac_vein' in n or 'left_marginal' in n) and 'aorta' not in n and 'atrium' not in n]
    atr=[o for n,o in obs.items() if 'atrium' in n]
    cors=M['cor'].node_tree.nodes['Principled BSDF']; BP=Vector((-.3,0,.9))   # contraction pulls toward the valve plane
    # one smooth contraction field for every structure, so tissue never slides through its neighbour:
    # the ventricles squeeze toward the base-apex axis and shorten, strongest near the apex, zero at the valve plane
    ctr=lambda n: np.mean([v.co[:] for v in obs[n].data.vertices],0)
    base=(ctr('mitral_valve')+ctr('aortic_valve')+ctr('pulmonary_valve')+ctr('tricuspid_valve'))/4
    lv=np.array([v.co[:] for v in obs['left_ventricle'].data.vertices]); apex=lv[np.argmax(np.linalg.norm(lv-ctr('mitral_valve'),axis=1))]; ax=apex-base; AL=np.linalg.norm(ax); ax=ax/AL
    rest={}
    for n_,o in obs.items():
        if o in atr: continue
        P_=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3).astype(float); q=(P_-base)@ax; W=np.clip(q/(.55*AL),0,1); W=W*W*(3-2*W)
        if W.max()>0: rest[o]=(P_,W[:,None],(P_-base)-q[:,None]*ax,q[:,None]*ax)
    def squeeze(s):
        for o,(P_,W,rad_,lon) in rest.items(): o.data.vertices.foreach_set('co',(P_-W*(1.35*s*rad_+.7*s*lon)).astype(np.float32).ravel()); o.data.update()
    def beatphase(t):       # returns beat position; the rate eases down in 'beat'
        if SHOT=='beat': r0,r1=1.6,1.15; Tq=D.get('beat',3.4); x=min(t,Tq); return r0*x+(r1-r0)*x*x/(2*Tq)+max(0,t-Tq)*r1
        return 1.1*t
    def sq(p,c,wd): d=(p-c+.5)%1-.5; return math.exp(-(d/wd)**2)
    def pose(t,T):
        u=t/T; p=beatphase(t)%1; s=.055*sq(p,.30,.11); a=.05*sq(p,.10,.07)
        squeeze(s)
        for o in atr: b=Vector((0,.4,1.2)); o.matrix_basis=Matrix.Translation(b)@Matrix.Diagonal((1-a,)*3+(1,))@Matrix.Translation(-b)
        if SHOT=='beat': an,d,z=-28+36*u,18.4-2.2*u,1.0; tg=(0,0,.1)
        else:
            an,d,z=2+46*u,11.5+7.0*sm(u,.3,1),.7; tg=(.55*(1-sm(u,.3,.9)),0,.35-.9*sm(u,.3,1))
            cors.inputs['Emission Color'].default_value=(1,.12,.01,1); cors.inputs['Emission Strength'].default_value=.1+.55*sm(t,.2,1.2)*(.75+.25*math.sin(t*4))
        r=math.radians(an); aim((d*math.sin(r)+tg[0],-d*math.cos(r),z),tg)
# =============================================================== the cigarette
if SHOT=='cig':
    BG.inputs['Color'].default_value=(.004,.005,.009,1)
    def tube(name,x0,x1,r,m,n=64,k=60,rough=0,cap=False):
        V=[];F=[]
        for j in range(k+1):
            x=x0+(x1-x0)*j/k
            for i in range(n):
                a=2*math.pi*i/n; rr=r(x) if callable(r) else r; rr*=1+rough*noise.noise(Vector((x*3,math.cos(a)*2.2,math.sin(a)*2.2))); V.append((x,rr*math.cos(a),rr*math.sin(a)))
        for j in range(k):
            for i in range(n): a=j*n+i;b=j*n+(i+1)%n; F.append((a,b,b+n,a+n))
        if cap: F.append(tuple(range(k*n,(k+1)*n)))
        return mesh(name,V,F,m)
    paper=mat('paper',(.86,.84,.80),.75,0,.25,30); tan=mat('tan',(.72,.36,.10),.7,0,.35,18); band=mat('band',(.75,.5,.12),.3,.3); 
    burn=mat('burn',(.03,.02,.015),.9,0,.6,16); ash=mat('ash',(.30,.29,.28),.95,0,1.0,9)
    tube('p',-3.4,2.55,.40,paper); tube('f',-6.2,-3.4,.405,tan); tube('b',-3.42,-3.28,.409,band,k=2); tube('bu',2.53,2.80,lambda x:.402-.02*(x-2.53),burn,rough=.05)
    em=bpy.data.materials.new('ember'); em.use_nodes=True; nt=em.node_tree; P=nt.nodes['Principled BSDF']; P.inputs['Base Color'].default_value=(.16,.15,.145,1); P.inputs['Roughness'].default_value=.95
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=5.5; nz.inputs['Detail'].default_value=8; nz.inputs['Roughness'].default_value=.65
    cr=nt.nodes.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements; E[0].position=.47; E[0].color=(0,0,0,1); E[1].position=.72; E[1].color=(1,.30,.02,1); q=E.new(.57); q.color=(.8,.035,.0,1)
    nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],nz.inputs['Vector']); nt.links.new(nz.outputs['Fac'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],P.inputs['Emission Color'])
    bm=nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.9; bm.inputs['Distance'].default_value=.12; nt.links.new(nz.outputs['Fac'],bm.inputs['Height']); nt.links.new(bm.outputs['Normal'],P.inputs['Normal'])
    tube('em',2.76,3.45,lambda x:.385*math.sqrt(max(.0,1-((x-2.76)/.70)**2.6))+.004,em,rough=.16,k=50,cap=True)
    gl=bpy.data.lights.new('g','POINT'); gl.color=(1,.28,.05); gl.shadow_soft_size=.3; go=bpy.data.objects.new('g',gl); sc.collection.objects.link(go); go.location=(3.5,-.7,.35)
    for o in list(sc.collection.objects):
        if o.type=='MESH' or o is go: o.matrix_world=Matrix.Rotation(math.radians(-60),4,'Y')@o.matrix_world
    light((-7,-7,7),900,3,(.75,.86,1)); light((5,6,5),1300,2,(.45,.65,1)); light((-3,-9,-5),90,5,(1,.85,.7))
    tip=Matrix.Rotation(math.radians(-60),4,'Y')@Vector((3.2,0,0)); cam.dof.use_dof=True; cam.dof.aperture_fstop=.5
    def pose(t,T):
        g=1+.35*math.sin(t*5.1)*math.sin(t*2.3); P.inputs['Emission Strength'].default_value=2.1*g; gl.energy=45*g; mp.inputs['Location'].default_value=(t*.12,t*.05,0)
        e=sm(t,.0,T)*.18+.82*sm(t,D.get('dive',1.7),T)**1.5
        a=Vector((.2,-14.6,1.0)); b=tip+Vector((.55,-.62,.30)); pos=a.lerp(b,e); tg=Vector((-.35,0,-.75)).lerp(tip,min(1,e*2.2)); aim(pos,tg); cam.dof.focus_distance=(tip-pos).length
a,b,s=(int(v) for v in FR.split(':')); T=D.get(SHOT,4.0); os.makedirs(f'{HERE}/f/{SHOT}',exist_ok=True); t0=time.time(); n=0
for f in range(a,b,s):
    p=f'{HERE}/f/{SHOT}/{f:04d}.png'
    if os.path.exists(p): continue
    pose(f/24,T); sc.render.filepath=p; bpy.ops.render.render(write_still=True); n+=1
print('TIME',SHOT,n,round((time.time()-t0)/max(1,n),2))
