import bpy, math
from mathutils import Vector
P='/tmp/claude-0/s/403302907423/scratchpad/anat/HeartAtlas/public/models/heart.glb'
def mat(n,c,r=0.38,coat=0.4,bump=0.25,sc=14):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=r; p.inputs['Coat Weight'].default_value=coat
    g=nt.nodes.new('ShaderNodeNewGeometry'); z=nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sc
    b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=0.1
    nt.links.new(g.outputs['Position'],z.inputs['Vector']); nt.links.new(z.outputs['Fac'],b.inputs['Height']); nt.links.new(b.outputs['Normal'],p.inputs['Normal'])
    return m
def load(highlight=False):
    bpy.ops.import_scene.gltf(filepath=P)
    obs={o.name:o for o in bpy.context.scene.objects if o.type=='MESH'}
    bpy.context.view_layer.update()
    pts=[o.matrix_world@Vector(c) for o in obs.values() for c in o.bound_box]
    lo=Vector([min(p[i] for p in pts) for i in range(3)]); hi=Vector([max(p[i] for p in pts) for i in range(3)])
    ctr=(lo+hi)/2; k=8/max(hi-lo)
    root=bpy.data.objects.new('root',None); bpy.context.scene.collection.objects.link(root)
    for o in obs.values():
        w=o.matrix_world.copy(); o.parent=None; o.data.transform(w); o.matrix_world.identity()
        for v in o.data.vertices: v.co=(v.co-ctr)*k
        o.parent=root
        for p in o.data.polygons: p.use_smooth=True
    M=dict(muscle=mat('mus',(0.33,0.035,0.035)), atr=mat('atr',(0.30,0.05,0.06)), art=mat('art',(0.55,0.015,0.02),0.3,0.5,0.1),
           cor=mat('cor',(0.75,0.04,0.02),0.25,0.6,0.05), vein=mat('vein',(0.05,0.07,0.22),0.35), pa=mat('pa',(0.10,0.12,0.30),0.35),
           lad=mat('lad',(1.0,0.45,0.02),0.3), lcx=mat('lcx',(0.05,0.55,1.0),0.3), rca=mat('rca',(0.1,0.85,0.25),0.3))
    cor={'lad':('left_anterior_descending_artery','diagonal_branch_of_left_anterior_descending_artery'),
         'lcx':('left_circumflex_artery','left_marginal_branch','left_posterior_descending_branch_of_circumflex_branch_of_left_coronary_artery','posterior_left_ventricular_branch'),
         'rca':('right_coronary_artery','right_marginal_artery')}
    for n,o in obs.items():
        key='muscle'
        g=next((k for k,v in cor.items() if n in v),None)
        if g: key=g if highlight else 'cor'
        elif n=='left_coronary_artery': key='cor'
        elif 'vein' in n or 'vena' in n or 'sinus' in n: key='art' if n.startswith('pulmonary_vein') else 'vein'
        elif n.startswith('pulmonary_artery') or n=='pulmonary_trunk': key='pa'
        elif 'aort' in n or 'carotid' in n or 'subclavian' in n or 'brachio' in n: key='art'
        elif 'atrium' in n: key='atr'
        o.data.materials.clear(); o.data.materials.append(M[key])
    return obs,root,M
def stage():
    sc=bpy.context.scene
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.003,0.010,0.025,1)
    def light(loc,e,s,col):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc
        o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    light((-7,-9,6),1100,4,(1,0.95,0.9)); light((8,-6,-2),400,5,(0.75,0.85,1)); light((3,8,4),1300,3,(0.4,0.6,1))
    cam=bpy.data.cameras.new('c'); cam.lens=60; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
    sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.render.use_persistent_data=True
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    return co
def aim(co,pos,tgt=(0,0,0)):
    co.location=pos; co.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
