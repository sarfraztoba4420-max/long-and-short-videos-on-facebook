import bpy,numpy as np,sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/tmp/claude-0/s/403302907423/scratchpad/hra/rel/v1.3/models/VH_M_Skin.glb')
bpy.context.view_layer.update()
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); M=np.array(o.matrix_world); V=V@M[:3,:3].T+M[:3,3]; print(o.name,len(V),len(o.data.polygons),V.min(0).round(3),V.max(0).round(3))
    F=np.array([p.vertices[:] for p in o.data.polygons]); np.savez('tex/skin_'+o.name[:20]+'.npz',V=V,F=F)
