import bpy,bmesh,sys,numpy as np
from mathutils import Vector
R='/tmp/claude-0/s/403302907423/scratchpad/hra/rel/'
def load(f):
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); bpy.context.view_layer.update(); O={}
    for o in bpy.data.objects:
        if o not in old and o.type=='MESH': w=np.array(o.matrix_world); X=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',X); O[o.name.replace('VH_M_','').replace('Allen_','')]=(X.reshape(-1,3)@w[:3,:3].T+w[:3,3],[tuple(p.vertices) for p in o.data.polygons])
    return O
def loops(V,F,p,n):     # closed outlines where a plane cuts the mesh
    bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]
    for f in F:
        try: bm.faces.new([vs[i] for i in f])
        except ValueError: pass
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-6); op=[e for e in bm.edges if e.is_boundary]
    g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=n)['geom_cut']; ed=[e for e in g if isinstance(e,bmesh.types.BMEdge)]; adj={}
    for e in ed:
        for a,b in((e.verts[0],e.verts[1]),(e.verts[1],e.verts[0])): adj.setdefault(a,[]).append(b)
    seen=set(); L=[]
    for v in adj:
        if v in seen: continue
        c=[v]; seen.add(v); cur=v
        while True:
            nx=[q for q in adj[cur] if q not in seen]
            if not nx: break
            cur=nx[0]; seen.add(cur); c.append(cur)
        L.append(np.array([q.co[:] for q in c]))
    return L,len(op)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    H=load(R+'v1.3/models/VH_M_Heart.glb'); mv=H['mitral_valve'][0].mean(0); lv=H['heart_left_ventricle'][0]; ap=lv[np.argmax(np.linalg.norm(lv-mv,axis=1))]; ax=(ap-mv)/np.linalg.norm(ap-mv); print('mitral',mv.round(3),'apex',ap.round(3),'len',np.linalg.norm(ap-mv).round(3))
    u=np.cross(ax,(0,0,1)); u/=np.linalg.norm(u); v=np.cross(ax,u); out={}
    for fr in(.35,.5):
        p=mv+(ap-mv)*fr
        for n in('heart_left_ventricle','interventricular_septum','heart_right_ventricle'):
            L,op=loops(*H[n],p,ax); L=[l for l in L if len(l)>8]; print(fr,n,'open edges',op,'outlines',[(len(l),np.ptp((l-p)@u).round(3),np.ptp((l-p)@v).round(3)) for l in L]); out[f'{fr}{n}']=[np.stack([(l-p)@u,(l-p)@v],1) for l in L]
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1200,600)); d=ImageDraw.Draw(im); col={'heart_left_ventricle':(255,80,80),'interventricular_septum':(255,220,80),'heart_right_ventricle':(90,150,255)}
    for k,(fr) in enumerate((.35,.5)):
        for n,c in col.items():
            for l in out[f'{fr}{n}']: P=[(300+600*k+x*5000,300-y*5000) for x,y in l]; d.line(P+[P[0]],fill=c,width=2)
    im.save('slice.png')
    B=load(R+'v2.0/models/3d-vh-m-allen-brain.glb')
    for n in('putamen_L','caudate','head_of_caudate_L','thalamus_L','external_segment_of_globus_pallidus_L','internal_segment_of_globus_pallidus_L','hypothalamus_L','frontal_agranular_insular_cortex_area_Fl_L','superior_temporal_gyrus_L','precentral_gyrus_L','basilar_part_of_pons_L','optic_chiasm','gyrus_rectus_straight_gyrus_L','inferior_frontal_gyrus_opercular_part_L','temporal_agranular_insular_cortex_area_Tl_L','posteroventral_putamen_L'):
        if n in B: X=B[n][0]; print(n,X.mean(0).round(3),X.min(0).round(3),X.max(0).round(3))
    print([n for n in B if any(k in n for k in('insul','optic','capsul','clau','ventric','callos','amygd','hippoc','accumb'))])
