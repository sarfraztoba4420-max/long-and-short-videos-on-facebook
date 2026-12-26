import sys
which=sys.argv[1]
s=open('scene.py').read(); s=s[:s.index("a,b,s=(int(v)")]
sys.argv=['scene.py','now','0:1:1']; exec(s)
sc.render.filepath=f'/tmp/claude-0/s/403302907423/scratchpad/cig/prof{which}.png'
def go(tag,f):
    pose(f/24,6.67); t1=time.time(); bpy.ops.render.render(write_still=True); print('P',tag,'render',round(time.time()-t1,2),flush=True)
walls=list(parts.values()) if (pose(0,6.67) or True) else 0; cellsO=[b.o for b in (BR,BO,BC,BN)]
def hide(L,v):
    for o in L: o.hide_render=v
if which=='A':
    hide(cellsO,True); go('walls only',40); hide(cellsO,False); hide(walls,True); go('cells only',41); hide(walls,False)
    sc.cycles.use_denoising=False; go('no denoise',42)
else:
    sc.render.use_persistent_data=False; go('no persistent',40); sc.render.use_persistent_data=True
    cam.dof.use_dof=False; go('no dof',41); cam.dof.use_dof=True
    for m in bpy.data.materials:
        for n in m.node_tree.nodes:
            if n.type=='BUMP': n.inputs['Strength'].default_value=0; [m.node_tree.links.remove(l) for l in list(n.outputs['Normal'].links)]
    go('no bump',42)
