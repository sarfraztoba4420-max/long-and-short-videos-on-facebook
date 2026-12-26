import sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp')
import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
from hblend import *
sc=bpy.context.scene; k=int(sys.argv[1])
def light(loc,e,s,col,tgt):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=Vector(tgt)+Vector(loc); o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
sq={'head/head-square':.5,'chin/chin-width-incr':.4,'chin/chin-jaw-drop-incr':.0}
V=[(dict(old=.55,weight=.45,muscle=.35),sq,'short02','eyebrow006','middleage_caucasian_male'),(dict(old=.6,weight=.5,muscle=.45),{**sq,'head/head-fat-incr':.4},'short04','eyebrow010','middleage_caucasian_male'),(dict(old=.55,weight=.5,muscle=.45,race='african'),{'head/head-fat-incr':.3},'short04','eyebrow008','middleage_african_male'),(dict(old=.7,weight=.45,muscle=.4),sq,'short03','eyebrow011','old_caucasian_male')][k]
f={'expression/units/caucasian/mouth-corner-puller':.3}; m,a=pack('targets.pack'); ex={q:v for q,v in V[1].items() if q in m['targets']}
import hblend; b=Body({**macro(**V[0]),**ex},outfit='male_casualsuit04',hair=V[2],brows=V[3],skin=V[4]); p=Person(b); p.update({},f); h=Vector(b.J['head'][0])+Vector((0,-.03,.06))
light((-1.2,-1.8,1.2),30,.8,(1,.94,.88),h); light((1.4,-1,.3),8,1,(.8,.9,1),h); light((.5,1.4,1),25,.6,(.7,.8,1),h)
cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; co.location=h+Vector((-.45,-1.25,.05)); co.rotation_euler=(h-co.location).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(.03,.05,.08,1)
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.cycles.max_bounces=3; sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.render.resolution_x=sc.render.resolution_y=480; sc.view_settings.view_transform='AgX'; sc.render.filepath=f'/tmp/claude-0/s/403302907423/scratchpad/bp/face{k}.png'; bpy.ops.render.render(write_still=True)
