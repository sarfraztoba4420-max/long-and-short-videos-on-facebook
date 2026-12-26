import bpy,numpy as np,os
from human import *
T=A+'textures/'
def tmat(name,img,alpha=False,rough=.6,spec=.3,normal=None,col=None,sss=0,sheen=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=spec
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img if '/' in img else T+img,check_existing=True); src=t.outputs['Color']
        if col:
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; nt.links.new(src,mx.inputs['A']); mx.inputs['B'].default_value=(*col,1); src=mx.outputs['Result']
        nt.links.new(src,p.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs['Alpha'],p.inputs['Alpha'])
    elif col: p.inputs['Base Color'].default_value=(*col,1)
    if normal:
        t2=nt.nodes.new('ShaderNodeTexImage'); t2.image=bpy.data.images.load(T+normal,check_existing=True); t2.image.colorspace_settings.name='Non-Color'; n=nt.nodes.new('ShaderNodeNormalMap'); n.inputs['Strength'].default_value=1; nt.links.new(t2.outputs['Color'],n.inputs['Color']); nt.links.new(n.outputs['Normal'],p.inputs['Normal'])
    if sss: p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Scale'].default_value=.004; p.inputs['Subsurface Radius'].default_value=(1,.35,.2)
    if sheen: p.inputs['Sheen Weight'].default_value=sheen
    return m
class Person:
    def __init__(s,body,mats={}):
        s.b=body; s.lap=None; a=body.a; s.obs=[]; fv=a['faceVerts'].reshape(-1,4); fu=a['faceUVs'].reshape(-1,4); reg=a['regions']; body_v=reg!=255
        keep=np.array([all(body_v[f]) and not all(body.hide[f]) for f in fv]); s.used=np.unique(fv[keep]); rm=-np.ones(len(reg),int); rm[s.used]=np.arange(len(s.used))
        s.body=s.mk('body',rm[fv[keep]],fu[keep],a['uvs'].reshape(-1,2),len(s.used),mats.get('body') or tmat('skin',f'skin_{body.skin}_bare.jpg' if os.path.exists(T+f'skin_{body.skin}_bare.jpg') else f'skin_{body.skin}.jpg',rough=.5,spec=.35)); s.po=[]
        for q in body.parts:
            mt=q['meta'].get('material') or {}; k=q['kind']
            if k in mats: m=mats[k]
            elif k=='eyes': m=tmat('eyes',f'eyes_{body.eyesname}.png',alpha=True,rough=.08,spec=.6)
            else: m=tmat(q['name'],mt.get('diffuse'),alpha=mt.get('alpha')=='mask',rough=mt.get('roughness',.7),spec=.2,normal=mt.get('normal'))
            s.po.append((s.mk(q['name'],q['F'],q['U'],q['uv'],q['meta']['vertexCount'],m),q))
    def mk(s,n,F,U,uv,nv,m):
        me=bpy.data.meshes.new(n); me.from_pydata([(0,0,0)]*nv,[],[tuple(int(i) for i in f) for f in F]); l=me.uv_layers.new(name='uv'); l.data.foreach_set('uv',uv[np.concatenate([np.asarray(u,int) for u in U])].astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); s.obs.append(o); return o
    def update(s,G,face={}):
        b=s.b; V=b.V+b.delta(face) if face else b.V; R,P=b.skel(G); X=b.skin_(toB(V[s.used]),b.W[s.used],R,P); s.put(s.body,X)
        for o,q in s.po:
            X=b.skin_(toB(b.fit(q['meta'],q['a'],V)),q['W'],R,P)
            if q['kind']=='outfit' and s.lap is not None: X=s.lap(X,q,R,P)
            s.put(o,X)
        return R,P
    def put(s,o,X): o.data.vertices.foreach_set('co',X.astype(np.float32).ravel()); o.data.update()
