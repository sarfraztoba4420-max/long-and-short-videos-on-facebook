import sys,re
s=open('scene.py').read(); s=s[:s.index("a,b,s=(int(v)")]
sys.argv=['scene.py','now','0:1:1']; exec(s)
sc.render.filepath='/tmp/claude-0/s/403302907423/scratchpad/cig/prof.png'
def go(tag,f):
    t0=time.time(); pose(f/24,6.67); t1=time.time(); bpy.ops.render.render(write_still=True); print('P',tag,'pose',round(t1-t0,2),'render',round(time.time()-t1,2),flush=True)
go('first',40); go('base',42)
sc.cycles.samples=1; go('1spp',44); sc.cycles.samples=10
for m in bpy.data.materials:
    for n in m.node_tree.nodes:
        if n.type=='TEX_NOISE': n.inputs['Detail'].default_value=1
go('detail1',46)
sc.cycles.max_bounces=2; go('b2',48)
