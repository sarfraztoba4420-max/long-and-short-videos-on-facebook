import bpy,sys,math,os,random,time,json,bmesh
import numpy as np
from mathutils import Vector,Matrix,Euler,noise
HERE='/tmp/claude-0/s/403302907423/scratchpad/wk3/'; BPD='/tmp/claude-0/s/403302907423/scratchpad/bp/'; HRA='/tmp/claude-0/s/403302907423/scratchpad/hra/rel/'; sys.path.insert(0,HERE); sys.path.insert(0,BPD); sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/long')
SHOT,FR=sys.argv[1],sys.argv[2]; RX,RY=(int(v) for v in (sys.argv[3] if len(sys.argv)>3 else '576x1024').split('x')); OUT=sys.argv[5] if len(sys.argv)>5 else 'f'
TL=json.load(open(HERE+'timeline.json')); T=next((x['dur'] for x in TL['shots'] if x['name']==SHOT),4.0); EV=TL['ev'].get(SHOT,{}); A3=np.array
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def sm(x,a=0.0,b=1.0): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def mat(name,col,rough=.35,coat=.4,bump=0,bs=8,emit=0,ec=None,alpha=1,spec=.5,bd=.25,col2=None,cs=6,stretch=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; I=p.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.12; I['Specular IOR Level'].default_value=spec; I['Alpha'].default_value=alpha
    if emit: m.cycles.emission_sampling='NONE'; I['Emission Color'].default_value=(*(ec or col),1); I['Emission Strength'].default_value=emit
    if bump or col2:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); 
        if stretch: mp.inputs['Scale'].default_value=stretch
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bs; n.inputs['Detail'].default_value=4; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=bd
        nt.links.new(mp.outputs['Vector'],n.inputs['Vector']); nt.links.new(n.outputs['Fac'],b.inputs['Height']); nt.links.new(b.outputs['Normal'],I['Normal'])
    if col2:
        n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=cs; n2.inputs['Detail'].default_value=5; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.38; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(*col,1); r.color_ramp.elements[1].color=(*col2,1); nt.links.new(mp.outputs['Vector'],n2.inputs['Vector']); nt.links.new(n2.outputs['Fac'],r.inputs['Fac']); nt.links.new(r.outputs['Color'],I['Base Color'])
    return m
def P(m): return m.node_tree.nodes['Principled BSDF'].inputs
def glass(name,col=(.12,.55,1),strength=.6,blend=.3,base=.02):    # x-ray skin: clear in the middle, glowing at the rim
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value=(*col,1); em.inputs['Strength'].default_value=strength; lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=blend; mx=nt.nodes.new('ShaderNodeMixShader'); ad=nt.nodes.new('ShaderNodeMath'); ad.operation='ADD'; ad.inputs[1].default_value=base; ad.use_clamp=True
    nt.links.new(lw.outputs['Facing'],ad.inputs[0]); nt.links.new(ad.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs['Surface']); m.cycles.emission_sampling='NONE'; m['em']=em.name; m['ad']=ad.name; return m
def mesh(name,V,F,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(int(i) for i in f) for f in F]); me.update(); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def setv(o,V): o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update()
def light(loc,e,s,col,tgt=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
cam=bpy.data.cameras.new('c'); cam.lens=50; cam.sensor_width=36; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
def aim(pos,tgt,lens=50): co.location=[float(x) for x in pos]; co.rotation_euler=(Vector([float(x) for x in tgt])-co.location).to_track_quat('-Z','Y').to_euler(); cam.lens=lens; cam.dof.focus_distance=(Vector([float(x) for x in tgt])-co.location).length
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']; BG.inputs['Color'].default_value=(.003,.010,.025,1)
sc.render.engine='CYCLES'; sc.cycles.samples=int(sys.argv[4]) if len(sys.argv)>4 else 5; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.cycles.transparent_max_bounces=8; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
sc.render.use_persistent_data=True; sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.render.resolution_x,sc.render.resolution_y=RX,RY; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def studio(c0=(.020,.075,.145),c1=(.003,.012,.027),cy=.62,k=(1.55,1.10)):      # soft pool of light behind a floating object, fixed to the picture
    nt=w.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); a=nt.nodes.new('ShaderNodeVectorMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=(.5,cy,0); b=nt.nodes.new('ShaderNodeVectorMath'); b.operation='MULTIPLY'; b.inputs[1].default_value=(k[0],k[1],0); c=nt.nodes.new('ShaderNodeVectorMath'); c.operation='LENGTH'; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='EASE'; r.color_ramp.elements[0].position=.02; r.color_ramp.elements[0].color=(*c0,1); r.color_ramp.elements[1].position=.80; r.color_ramp.elements[1].color=(*c1,1)
    nt.links.new(tc.outputs['Window'],a.inputs[0]); nt.links.new(a.outputs[0],b.inputs[0]); nt.links.new(b.outputs[0],c.inputs[0]); nt.links.new(c.outputs['Value'],r.inputs['Fac']); nt.links.new(r.outputs['Color'],BG.inputs['Color'])
def disc(n=26,m=12,R=.36):
    V=[];F=[]
    for j in range(m+1):
        ph=-math.pi/2+math.pi*j/m; rr=math.cos(ph); h=math.sin(ph)*(.09+.46*rr**2)
        for i in range(n): a=2*math.pi*i/n; V.append((R*rr*math.cos(a),R*rr*math.sin(a),R*h*1.3))
    for j in range(m):
        for i in range(n): a=j*n+i; b=j*n+(i+1)%n; F.append((a,b,b+n,a+n))
    return V,F
def ball(n=12,m=8,r=1): return [(r*math.cos(p)*math.cos(a),r*math.cos(p)*math.sin(a),r*math.sin(p)) for p in [-math.pi/2+math.pi*j/m for j in range(m+1)] for a in [2*math.pi*i/n for i in range(n)]],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)]
class Batch:
    def __init__(b,name,V,F,n,m):
        b.V=np.asarray(V,float); k=len(b.V); b.n=n; F=[list(f) for f in F]; b.o=mesh(name,np.tile(b.V,(n,1)),[tuple(i+k*j for i in f) for j in range(n) for f in F],m)
    def set(b,R,L): setv(b.o,np.einsum('nij,kj->nki',R,b.V)+np.asarray(L)[:,None,:])
def E(x,y,z): return np.array(Euler((x,y,z)).to_matrix())
class Tube:      # tube along a list of points with radius per point
    def __init__(s,n,k,m,q=12): s.k,s.q=k,q; s.o=mesh(n,[(0,0,0)]*(k*q),[(j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i) for j in range(k-1) for i in range(q)],m)
    def set(s,C,r):
        C=np.asarray(C,float); r=np.broadcast_to(np.asarray(r,float).reshape(-1,1,1) if np.ndim(r) else np.full((1,1,1),r),(len(C),1,1)); d=np.gradient(C,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; u=np.zeros_like(C); u0=np.cross(d[0],(.31,.22,.93)); u0/=np.linalg.norm(u0)
        for i in range(len(C)): u0=u0-d[i]*(u0@d[i]); u0=u0/np.linalg.norm(u0); u[i]=u0
        v=np.cross(d,u); a=2*np.pi*np.arange(s.q)/s.q; setv(s.o,C[:,None]+r*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*v[:,None]))
def spline(P,n):    # Catmull-Rom through points
    P=np.asarray(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); t=np.linspace(0,len(P)-1-1e-6,n); i=t.astype(int); f=(t-i)[:,None]; a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]; return .5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f**2+(-a+3*b-3*c+d)*f**3)
rbc=mat('rbc',(.55,.004,.008),.22,.7)
# arterial pressure over one beat: quick rise, systolic peak, dicrotic notch, slow fall. 0 = diastolic, 1 = systolic
_x=np.linspace(0,1,241); _w=np.where(_x<.16,np.sin(np.clip(_x/.16,0,1)*np.pi/2)**1.6,0)+np.where(_x>=.16,np.exp(-((_x-.16)/.30)**1.25),0)-.13*np.exp(-((_x-.40)/.035)**2)+.10*np.exp(-((_x-.47)/.06)**2); _w=(_w-_w[-1])/(_w.max()-_w[-1])
def wave(p): return np.interp(np.asarray(p)%1,_x,_w)
def proj(X): cl,ct=np.array(co.location),np.array(co.rotation_euler.to_matrix()); q=(np.array(X,float)-cl)@ct; k=cam.lens/36; return [float(.5+k*q[0]/-q[2]*RY/RX),float(.5-k*q[1]/-q[2]),float(-q[2])]
def run(pose):      # pose(t) sets up a frame and may return named 3D points for labels
    if FR=='meta':
        M=[]
        for i in range(round(T*24)+1): r=pose(i/24) or {}; M.append({k:proj(v) for k,v in r.items()})
        os.makedirs(HERE+'f/'+SHOT,exist_ok=True); json.dump(M,open(HERE+f'f/{SHOT}/meta.json','w')); print('META',SHOT,len(M)); return
    a,b,s=(int(v) for v in FR.split(':')); out=HERE+OUT+'/'+SHOT; os.makedirs(out,exist_ok=True); t0=time.time(); n=0
    NF=round(T*24)
    for i in sorted({k for k in range(a,min(b,NF),s)}|({NF-1} if b>=NF and a==0 else set())):
        p=f'{out}/{i:04d}.png'
        if os.path.exists(p): continue
        pose(i/24); sc.render.filepath=p; bpy.ops.render.render(write_still=True); n+=1
    print('TIME',SHOT,n,round((time.time()-t0)/max(1,n),2))
