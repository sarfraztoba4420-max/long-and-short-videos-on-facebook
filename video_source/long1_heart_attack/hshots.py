import bpy,sys,math,os
sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/long')
from mathutils import Vector, kdtree
shot,MODE=sys.argv[1],sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
import heart2 as H
obs,root,M=H.load(shot=='cor'); co=H.stage(); sc=bpy.context.scene
sc.render.resolution_x,sc.render.resolution_y=960,540
if shot in('block','blockturn'):
    lad=[obs['left_anterior_descending_artery'],obs['diagonal_branch_of_left_anterior_descending_artery']]
    zs=sorted(v.co.z for v in lad[0].data.vertices); zc=zs[int(len(zs)*0.55)]
    dark=H.mat('dk',(0.05,0.006,0.02),0.5,0.2,0.05)
    tree=[]
    for o in lad:
        o.data.materials.append(dark)
        for p in o.data.polygons:
            if p.center.z<zc: p.material_index=1
        tree+=[v.co.copy() for v in o.data.vertices if v.co.z<zc]
    kd=kdtree.KDTree(len(tree))
    for i,p in enumerate(tree): kd.insert(p,i)
    kd.balance()
    m=M['muscle'].copy(); nt=m.node_tree; bs=nt.nodes['Principled BSDF']
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='isch'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    mx.inputs['A'].default_value=bs.inputs['Base Color'].default_value; mx.inputs['B'].default_value=(0.12,0.07,0.16,1)
    val=nt.nodes.new('ShaderNodeValue'); mul=nt.nodes.new('ShaderNodeMath'); mul.operation='MULTIPLY'
    nt.links.new(at.outputs['Fac'],mul.inputs[0]); nt.links.new(val.outputs[0],mul.inputs[1]); nt.links.new(mul.outputs[0],mx.inputs['Factor']); nt.links.new(mx.outputs['Result'],bs.inputs['Base Color'])
    for n in ('left_ventricle','right_ventricle','interventricular_septum'):
        o=obs[n]; a=o.data.attributes.new('isch','FLOAT','POINT')
        for i,v in enumerate(o.data.vertices):
            d=kd.find(v.co)[2]; a.data[i].value=max(0.0,min(1.0,(0.85-d)/0.45))
        o.data.materials.clear(); o.data.materials.append(m)
    top=max((v.co for v in lad[0].data.vertices if abs(v.co.z-zc)<0.08),key=lambda c:-c.y)
    q=[v.co for v in lad[0].data.vertices if abs(v.co.z-zc)<0.05]; cen=sum(q,Vector())/len(q)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.2,minor_radius=0.028,location=cen); ring=bpy.context.object
    wm=bpy.data.materials.new('ring'); wm.use_nodes=True; bp=wm.node_tree.nodes['Principled BSDF']
    bp.inputs['Emission Color'].default_value=(1,0.8,0.1,1); bp.inputs['Emission Strength'].default_value=3; ring.data.materials.append(wm)
N=48
def pose(f):
    u=f/(N-1)
    if shot=='turn': a,d,z=-35+70*u,25.5-1.5*u,1.4
    elif shot=='cor': a,d,z=-5+55*u,25-1.5*u,1.2
    else:
        a,d,z=5+25*u,25-3*u,1.0
        val.outputs[0].default_value=min(1.0,max(0.0,(u-0.15)/0.65))
    if shot=='blockturn': a,d,z=30-45*u,22,1.0; val.outputs[0].default_value=1.0
    r=math.radians(a); tgt=(0,0,0.3) if shot in('turn','cor') else (0.1,0,0.3-0.1*(u if shot=='block' else 1))
    H.aim(co,(d*math.sin(r),-d*math.cos(r),z),tgt)
os.makedirs(f'shots/{shot}',exist_ok=True)
for f in ([N-1] if MODE=='still' else range(N)):
    p=f'shots/{shot}/{f:03d}.png'
    if MODE!='still' and os.path.exists(p): continue
    pose(f); sc.render.filepath=p; bpy.ops.render.render(write_still=True)
