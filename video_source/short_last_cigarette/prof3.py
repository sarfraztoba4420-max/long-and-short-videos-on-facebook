import sys
s=open('scene.py').read(); s=s[:s.index("a,b,s=(int(v)")]
sys.argv=['scene.py','now','0:1:1']; exec(s)
sc.render.filepath='/tmp/claude-0/s/403302907423/scratchpad/cig/prof.png'
pose(1,6.67); bpy.ops.render.render(write_still=True)
pose(1.1,6.67); T0=time.time(); last=['']
def h(st,*a):
    q=str(st).split('|')[-2:]; q='|'.join(q).strip()
    if q!=last[0]: last[0]=q; print('S',round(time.time()-T0,2),q[:110],flush=True)
bpy.app.handlers.render_stats.append(h); bpy.ops.render.render(write_still=True); print('S end',round(time.time()-T0,2))
for n,o in parts.items():
    co=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',co); print('G',n,len(o.data.polygons),'nan',int(np.isnan(co).sum()),'zero-area',sum(p.area<1e-9 for p in o.data.polygons))
