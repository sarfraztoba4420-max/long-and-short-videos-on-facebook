import sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp')
import bpy,time,math,numpy as np
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
from hblend import *
sc=bpy.context.scene; which=sys.argv[1]
def light(loc,e,s,col,tgt=(0,0,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-2,-3,3),120,1.5,(1,.95,.9)); light((3,-2,1.5),50,2,(.8,.88,1)); light((1,3,2.5),90,1.5,(.6,.75,1))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(.03,.05,.08,1)
cam=bpy.data.cameras.new('c'); cam.lens=60; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
t=time.time(); 
sets={'a':('male_casualsuit02','short02'),'b':('male_casualsuit04','short04'),'c':('male_casualsuit03','short01'),'d':('male_casualsuit06','short03')}
B=Body(macro(old=.30,weight=.18),outfit=sets[which][0],hair=sets[which][1],shoes='shoes01'); p=Person(B); print('regions',np.unique(B.a['regions'],return_counts=True)); print('build',time.time()-t); t=time.time(); p.update({}); print('upd',time.time()-t,'height',B.B[p.used][:,2].min(),B.B[p.used][:,2].max())
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.cycles.max_bounces=3; sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.render.resolution_x,sc.render.resolution_y=480,800; sc.view_settings.view_transform='AgX'
c=Vector((0,0,(B.B[p.used][:,2].min()+B.B[p.used][:,2].max())/2)); co.location=c+Vector((-1.6,-4.4,.2)); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/tmp/claude-0/s/403302907423/scratchpad/bp/h_{which}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('render',time.time()-t)
