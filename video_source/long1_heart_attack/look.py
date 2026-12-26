import bpy,sys,math
sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/long')
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
import heartlib as H
def mat(n,c,r=0.35):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=r; p.inputs['Coat Weight'].default_value=0.4; return m
M={'LAD':mat('lad',(1,0.45,0.05)),'LCX':mat('lcx',(0.1,0.6,1)),'RCA':mat('rca',(0.2,0.9,0.3))}
base=mat('b',(0.35,0.03,0.035),0.4)
import os
allf=[f[:-4] for f in os.listdir(H.A+'/meshes')]
for f in allf:
    g=next((k for k in M if f in H.GROUPS.get(k,())),None); H.load(f,M[g] if g else base)
print({k:len(v) for k,v in H.GROUPS.items()})
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.004,0.012,0.028,1)
def light(loc,e,s,col):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-7,-9,6),1100,4,(1,0.95,0.9)); light((8,-6,-2),400,5,(0.75,0.85,1)); light((3,8,4),1200,3,(0.4,0.6,1))
cam=bpy.data.cameras.new('c'); cam.lens=60; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=480,480
for n,a in (('front',0),('back',180),('left',60)):
    r=math.radians(a); pos=Vector((13*math.sin(r),-13*math.cos(r),1.5)); co.location=pos; co.rotation_euler=(-pos).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=n+'.png'; bpy.ops.render.render(write_still=True)
