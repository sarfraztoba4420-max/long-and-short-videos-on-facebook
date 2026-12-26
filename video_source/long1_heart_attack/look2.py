import bpy,sys,math
sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/long')
bpy.ops.wm.read_factory_settings(use_empty=True)
import heart2 as H
H.load(True); co=H.stage(); sc=bpy.context.scene; sc.render.resolution_x=sc.render.resolution_y=600
for n,a in (('front',0),('left',60),('back',180)):
    r=math.radians(a); H.aim(co,(15*math.sin(r),-15*math.cos(r),1.0)); sc.render.filepath=n+'.png'; bpy.ops.render.render(write_still=True)
