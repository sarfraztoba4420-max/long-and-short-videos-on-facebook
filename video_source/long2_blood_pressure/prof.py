exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/person.py').read())
sc.render.resolution_x,sc.render.resolution_y=800,450; sc.cycles.samples=12; k=int(sys.argv[1])
C={0:(dict(sleeve=1),(-1.35,-3.1,1.25),(.18,-.1,.78),42),1:(dict(sleeve=0,legs=1,back=1,arm=1,phone=1),(-1.35,-3.1,1.25),(.18,-.1,.78),42),2:(dict(sleeve=1),(1.9,-1.9,1.35),(.1,-.1,.80),42),3:(dict(sleeve=0,legs=1,back=1,arm=1,phone=1),(1.55,-1.7,1.35),(.30,-.25,.85),50)}[k]

setup(t=1.0,talk=0 if k%2 else 1,**C[0]); aim(*C[1:]); sc.render.filepath=HERE+f'p{k}.png'
def go(l):
    t0=time.time(); bpy.ops.render.render(write_still=False); print('PROF',k,l,round(time.time()-t0,2))
go('first'); go('again 12spp'); sc.cycles.samples=1; go('1spp'); sc.cycles.use_denoising=False; go('1spp nodenoise'); sc.cycles.samples=12; go('12 nodenoise')
if k==0:
    for m in bpy.data.materials:
        if m.name.startswith('shade'): m.cycles.emission_sampling='NONE'
    go('no lamp sampling')
    for o in bpy.data.objects:
        if o.name.startswith('lf'): o.hide_render=True
    go('no plant')
else:
    for o in PS.obs+PL.obs:
        if 'short04' in o.name or 'eye' in o.name: o.hide_render=True
    go('no hair/lashes'); sc.cycles.use_light_tree=False; go('no light tree'); sc.cycles.max_bounces=1; go('1 bounce')
sc.cycles.max_bounces=2; sc.cycles.use_denoising=True
