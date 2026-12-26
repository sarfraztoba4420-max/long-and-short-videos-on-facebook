# small helpers on top of base.py, shared by the scenes of the two January long videos
LNG='/tmp/claude-0/s/403302907423/scratchpad/lng/'; rnd=random.Random(11); rg=np.random.default_rng(11); FNT=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf')
nzv=lambda v,s=1.:noise.noise(Vector((float(v[0])*s,float(v[1])*s,float(v[2])*s)))
def back(x): x=min(1,max(0,x)); return 0. if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2      # springy entrance
def lathe(prof,m,k=48,f=None,cap=True):
    V=[];n=len(prof)
    for r,z in prof:
        for i in range(k): a=2*math.pi*i/k; v=(r*math.cos(a),r*math.sin(a),z); V.append(f(v,a) if f else v)
    return mesh('l',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(n-1) for i in range(k)]+([tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))] if cap else []),m)
def rbox(sz,m,bev=.08,loc=(0,0,0),rot=(0,0,0),seg=4):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=(v.co.x*sz[0],v.co.y*sz[1],v.co.z*sz[2])
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(sz)*.49),segments=seg,profile=.5,affect='EDGES'); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def rtile(wd,ht,dp,r,m,bev=.04):      # rounded tile standing upright in the xz plane, front face at y=-dp/2
    bm=bmesh.new(); P_=[]
    for cx,cz,a0 in((wd/2-r,ht/2-r,0),(-wd/2+r,ht/2-r,90),(-wd/2+r,-ht/2+r,180),(wd/2-r,-ht/2+r,270)):
        for k in range(7): a=math.radians(a0+15*k); P_.append((cx+r*math.cos(a),-dp/2,cz+r*math.sin(a)))
    f=bm.faces.new([bm.verts.new(p) for p in P_]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [v.co.__setitem__(1,dp/2) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); ed=[q for q in bm.edges if len(q.link_faces)==2 and abs(q.link_faces[0].normal.dot(q.link_faces[1].normal))<.5]; bmesh.ops.bevel(bm,geom=ed,offset=bev,segments=3,profile=.5,affect='EDGES'); me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new('t',me); sc.collection.objects.link(o); return o
def text(s,size,m,loc=(0,0,0),rot=(math.pi/2,0,0),ext=.01,al='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=FNT; c.size=size; c.align_x=al; c.align_y='CENTER'; c.extrude=ext; o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; return o
def empty(obs=(),loc=(0,0,0)): e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); e.location=loc; [setattr(o,'parent',e) for o in obs]; return e
def orbp(az,r,z,tg): q=math.radians(az); return A3([r*math.sin(q)+tg[0],-r*math.cos(q)+tg[1],z])      # azimuth 0 = from the front, 90 = from the right of the picture
def keys(K,t):      # smooth moves between views [time, azimuth, distance, height, target, lens]
    a,b=K[0],K[-1]
    for p,q in zip(K,K[1:]):
        if p[0]<=t<=q[0]: a,b=p,q; break
    else: a=b=(K[0] if t<K[0][0] else K[-1])
    k=0. if a is b else sm(t,a[0],b[0]); v=lambda i:a[i]*(1-k)+b[i]*k; tg=tuple(x*(1-k)+y*k for x,y in zip(a[4],b[4])); aim(orbp(v(1),v(2),v(3),tg),tg,v(5)); return k
def lk(ob,**k): [setattr(ob,x,y) for x,y in k.items()]; return ob
def emi(m,col=None,s=None):
    if col is not None: P(m)['Emission Color'].default_value=(*col,1)
    if s is not None: P(m)['Emission Strength'].default_value=s
def base(m,c): P(m)['Base Color'].default_value=(*c,1)
mixc=lambda a,b,k:tuple(x*(1-k)+y*k for x,y in zip(a,b))
def metal(m,x=1.): P(m)['Metallic'].default_value=x; return m
def floor(col=(.012,.028,.055),rough=.28,z=0,s=60,coat=.3,fade=(7,17),c=(0,0)):      # glossy floor that melts into the background far away
    m=mat('flr',col,rough,coat); mesh('flr',[(-s,-s,z),(s,-s,z),(s,s,z),(-s,s,z)],[(0,1,2,3)],m,False); nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs['Surface'].links[0].from_socket; g=nt.nodes.new('ShaderNodeNewGeometry'); d=nt.nodes.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=(c[0],c[1],z); nt.links.new(g.outputs['Position'],d.inputs[0]); r=nt.nodes.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs['From Min'].default_value=fade[0]; r.inputs['From Max'].default_value=fade[1]; nt.links.new(d.outputs['Value'],r.inputs['Value']); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(r.outputs['Result'],mx.inputs[0]); nt.links.new(src,mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs['Surface']); return m
