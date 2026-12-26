import sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/long')
import bpy,math,json
from mathutils import Vector
R='/tmp/claude-0/s/403302907423/scratchpad/hra/rel/'
which=sys.argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True); import heart2 as H
fs={'body':['v1.3/models/VH_M_Skin.glb','v1.4/models/3d-vh-m-blood-vasculature.glb','v1.3/models/VH_M_Heart.glb'],'kidney':['v1.3/models/VH_M_Kidney_L.glb'],'brain':['v2.0/models/3d-vh-m-allen-brain.glb'],'eye':['v1.4/models/3d-vh-m-eye-l.glb'],'heart':['v1.3/models/VH_M_Heart.glb']}[which]
for f in fs: bpy.ops.import_scene.gltf(filepath=R+f)
bpy.context.view_layer.update(); obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
def bb(os_):
    p=[o.matrix_world@Vector(c) for o in os_ for c in o.bound_box]; return Vector([min(q[i] for q in p) for i in range(3)]),Vector([max(q[i] for q in p) for i in range(3)])
lo,hi=bb(obs); print('BB',which,[round(x,3) for x in lo],[round(x,3) for x in hi])
if which in('body','eye','heart','kidney'):
    for o in obs: a,b=bb([o]); print('O',o.name,len(o.data.vertices),[round(x,3) for x in (a+b)/2],[round(x,3) for x in b-a])
if which=='brain': print('N',sorted(o.name for o in obs if o.name.endswith('_L') and any(k in o.name for k in('putamen','thalam','caud','pons','pallid','gyrus','cerebell','capsule'))))
co=H.stage(); c=(lo+hi)/2; s=max(hi-lo)
import random; random.seed(1)
hide={'body':['skin'],'eye':['sclera','cornea','conjunctiva','vitreous','aqueous'],'kidney':[]}.get(which,[])
for o in obs:
    if any(h in o.name for h in hide): o.hide_render=True
    o.data.materials.clear(); o.data.materials.append(H.mat(o.name,(random.uniform(.1,.8),random.uniform(.05,.5),random.uniform(.05,.6)),bump=0))
for l in bpy.data.lights: l.energy*=(s/8)**2
for o in bpy.context.scene.objects:
    if o.type=='LIGHT': o.location=Vector(o.location)*(s/8)+c
co.data.clip_start=s/1000; co.data.clip_end=s*20
sc=bpy.context.scene; sc.render.resolution_x,sc.render.resolution_y=640,640; sc.cycles.samples=8
for i,d in enumerate([(0,-1,0),(-1,0,0),(0,1,0)]):
    H.aim(co,c+Vector(d)*s*2.0,c); sc.render.filepath=f'/tmp/claude-0/s/403302907423/scratchpad/bp/look_{which}{i}.png'; bpy.ops.render.render(write_still=True)
