import bpy, math, random, sys, time
from mathutils import Vector, noise
mode=sys.argv[1]; SAMPLES=14
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(name,col,rough=0.35,coat=0.4,bump=0.0,bscale=8,sss=0.0,emit=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; p=nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value=(*col,1); p.inputs["Roughness"].default_value=rough
    p.inputs["Coat Weight"].default_value=coat; p.inputs["Coat Roughness"].default_value=0.12
    if emit: p.inputs["Emission Color"].default_value=(*col,1); p.inputs["Emission Strength"].default_value=emit
    if bump:
        tc=nt.nodes.new("ShaderNodeTexCoord"); nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=bscale; nz.inputs["Detail"].default_value=4
        bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump; bp.inputs["Distance"].default_value=0.25
        nt.links.new(tc.outputs["Object"],nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],p.inputs["Normal"])
    return m
outer=mat("outer",(0.42,0.025,0.03),0.38,0.5,0.55,5)
media=mat("media",(0.62,0.12,0.11),0.42,0.3,0.5,11)
intima=mat("intima",(0.85,0.36,0.33),0.28,0.6,0.25,9)
lumen=mat("lumen",(0.33,0.008,0.012),0.3,0.5,0.35,4)
plq=mat("plaque",(0.93,0.62,0.09),0.32,0.5,0.9,6)
plqc=mat("plaquecut",(0.98,0.78,0.25),0.45,0.2,0.8,13)
endo=mat("endo",(0.55,0.09,0.09),0.3,0.6,0.25,8)
rbc=mat("rbc",(0.55,0.004,0.008),0.22,0.7)
def mesh(name,verts,faces,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    for p in me.polygons: p.use_smooth=smooth
    me.materials.append(m); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
NT,NZ,L=72,150,16.0
ths=[math.pi*i/NT for i in range(NT+1)]           # back half only: y >= 0
zs=[-L/2+L*j/NZ for j in range(NZ+1)]
def surf(name,rf,m,flip=False):
    V=[]; F=[]
    for j,z in enumerate(zs):
        for i,th in enumerate(ths):
            r=rf(th,z); V.append((r*math.cos(th),r*math.sin(th),z))
    for j in range(NZ):
        for i in range(NT):
            a=j*(NT+1)+i; q=(a,a+1,a+NT+2,a+NT+1); F.append(q[::-1] if flip else q)
    return mesh(name,V,F,m)
def cutface(name,r0,r1,m,bulge=0.0):
    for th in (0.0,math.pi):
        V=[];F=[]
        for j,z in enumerate(zs):
            a,b=r0(th,z),r1(th,z)
            for k in range(5):
                r=a+(b-a)*k/4; V.append((r*math.cos(th),-bulge*math.sin(math.pi*k/4)*min(1,abs(b-a)*3),z))
        for j in range(NZ):
            for k in range(4):
                p=j*5+k; F.append((p,p+1,p+6,p+5))
        mesh(name,V,F,m)
def wob(th,z,a): return a*noise.noise(Vector((math.cos(th)*2,math.sin(th)*2,z*0.8)))
R_o=lambda th,z: 2.55+wob(th,z,0.10)
R_m=lambda th,z: 2.34+wob(th,z,0.05)
R_i=lambda th,z: 1.98+wob(th,z,0.03)
def plaque_h(th,z):
    g=math.exp(-((z+0.2)/2.0)**2); side=0.12+0.88*math.exp(-((th-0.35)/1.15)**2)
    return max(0,g*side*1.75*(1+0.22*noise.noise(Vector((th*3,z*1.6,3))))-0.02)
GROW=[1.0]
R_p=lambda th,z: R_i(th,z)+0.05-plaque_h(th,z)*1.04*GROW[0]
surf("o",R_o,outer)
cutface("c1",R_m,R_o,outer,0.10); cutface("c2",lambda t,z:R_i(t,z)+0.09,R_m,media,0.14)
def plaque_meshes():
    for o in [o for o in sc.collection.objects if o.get("pl")]:
        me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    before=set(sc.collection.objects)
    media_in=lambda t,z: R_i(t,z)+0.09                     # inner edge of the media
    cap=lambda t,z: min(media_in(t,z),R_p(t,z)+0.14)        # endothelium + fibrous cap (part of intima)
    surf("endo",R_p,endo,True)
    cutface("cap",R_p,cap,intima,0.10)
    cutface("core",cap,media_in,plqc,0.14)                  # lipid core, between cap and media
    for o in set(sc.collection.objects)-before: o["pl"]=1
plaque_meshes()
# red cells
def cell_mesh():
    V=[];F=[];n,m=28,14
    for j in range(m+1):
        phi=-math.pi/2+math.pi*j/m; rr=math.cos(phi)
        h=math.sin(phi)*(0.10+0.22*rr**2) if True else 0
        for i in range(n):
            a=2*math.pi*i/n; V.append((0.36*rr*math.cos(a),0.36*rr*math.sin(a),0.36*h*1.3))
    for j in range(m):
        for i in range(n):
            a=j*n+i; b=j*n+(i+1)%n; F.append((a,b,b+n,a+n))
    return V,F
V,F=cell_mesh(); base=mesh("rbc0",V,F,rbc); random.seed(3); cells=[]
for i in range(95):
    o=base.copy(); sc.collection.objects.link(o)
    cells.append((o,random.random(),random.uniform(0.05,1)**0.6,random.uniform(0.12,math.pi-0.12) if random.random()<0.75 else random.uniform(-1.2,-0.3),
                  random.uniform(0,6.3),random.uniform(0,6.3),random.uniform(0.75,1.1)))
base.location=(0,0,-50)
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; bgn=w.node_tree.nodes["Background"]; bgn.inputs["Color"].default_value=(0.004,0.012,0.028,1)
def light(loc,energy,size,col):
    l=bpy.data.lights.new("a","AREA"); l.energy=energy; l.size=size; l.color=col
    o=bpy.data.objects.new("a",l); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=Vector((-loc[0],-loc[1],-loc[2])).to_track_quat('-Z','Y').to_euler()
light((-6,-8,6),900,4,(1,0.95,0.9)); light((7,-5,-2),350,5,(0.75,0.85,1)); light((4,6,3),900,3,(0.4,0.6,1)); light((0,-3,0),70,1.5,(1,0.8,0.7))
cam=bpy.data.cameras.new("c"); cam.lens=58; co=bpy.data.objects.new("c",cam); sc.collection.objects.link(co); sc.camera=co
cam.dof.use_dof=True; cam.dof.aperture_fstop=0.5
sc.render.engine='CYCLES'; sc.cycles.samples=SAMPLES; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4
sc.render.use_persistent_data=True
sc.render.resolution_x,sc.render.resolution_y=(720,1280) if mode=="still" else (540,960)
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def pose(t,u,grow=1.0):
    GROW[0]=grow; plaque_meshes()
    for o,ph,rad,th,rx,ry,s in cells:
        z=((ph*L - t*2.2*(1.25-rad*0.5))%L)-L/2
        rmax=max(0.0,R_p(abs(th),z)-0.3); r=rad*rmax
        o.location=(r*math.cos(th),r*math.sin(th),z); o.rotation_euler=(rx+t*0.9,ry+t*0.6,0); o.scale=(s,s,s)
    e=u*u*(3-2*u)
    pos=Vector((3.2-2.2*e,-19+5.5*e,3.2-2.4*e)); tgt=Vector((0,0,-0.1))
    co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler()
    cam.dof.focus_distance=(tgt-pos).length
t0=time.time()
if mode=="still":
    pose(1.0,0.55); sc.render.filepath="still.png"; bpy.ops.render.render(write_still=True)
else:
    N=96
    for f in range(N):
        g=min(1,f/(N*0.78)); pose(f/24,f/(N-1),0.05+0.95*g*g*(3-2*g)); sc.render.filepath=f"fr/{f:04d}.png"; bpy.ops.render.render(write_still=True)
print("TIME",time.time()-t0)
