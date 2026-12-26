import bpy, json, math
from mathutils import Vector
A='/tmp/claude-0/s/403302907423/scratchpad/anat/CardioScope/assets/anatomy'
MAN=json.load(open(A+'/manifest.json'))
C=Vector(MAN['assembly']['center']); SC=MAN['assembly']['scale']*3
def ids(node,out):
    if isinstance(node,str):
        if node.startswith('FJ'): out.add(node[:6])
    elif isinstance(node,dict):
        for k,v in node.items():
            if k.startswith('FJ'): out.add(k[:6])
            ids(v,out)
    elif isinstance(node,list):
        for v in node: ids(v,out)
    return out
GROUPS={g:ids(v,set()) for g,v in MAN['groups'].items()}
def load(fid,m):
    V=[];F=[]
    for line in open(f'{A}/meshes/{fid}.obj'):
        p=line.split()
        if not p: continue
        if p[0]=='v': V.append((Vector(map(float,p[1:4]))-C)*SC)
        elif p[0]=='f': F.append([int(x.split('/')[0])-1 for x in p[1:]])
    me=bpy.data.meshes.new(fid); me.from_pydata(V,[],F); me.update()
    for q in me.polygons: q.use_smooth=True
    me.materials.append(m); o=bpy.data.objects.new(fid,me); bpy.context.scene.collection.objects.link(o); return o
