exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/person.py').read())
sc.render.resolution_x,sc.render.resolution_y=960,540; sc.cycles.samples=5; k=int(sys.argv[1])
C={0:(dict(sleeve=1),(-1.35,-3.1,1.25),(.18,-.1,.78),42),1:(dict(sleeve=0,legs=1,back=1,arm=1,phone=1),(-1.35,-3.1,1.25),(.18,-.1,.78),42),2:(dict(sleeve=1),(1.9,-1.9,1.35),(.1,-.1,.80),42),3:(dict(sleeve=0,legs=1,back=1,arm=1,phone=1),(1.55,-1.7,1.35),(.30,-.25,.85),50)}[k]
t0=time.time(); R,P=setup(t=1.0,talk=0 if k%2 else 1,**C[0]); aim(*C[1:]); sc.render.filepath=HERE+f'p{k}.png'
if k==1: X=np.array([v.co[:] for v in PS.po[0][0].data.vertices]); q=(X[:,2]>.7)&(X[:,2]<1.0)&(abs(X[:,0])<.15); print('RESULT torso back y',X[q][:,1].max().round(3),'| elbow z',P['lowerarm01.L'][2].round(3),'wrist',P['wrist.L'].round(3),'foot z',P['foot.L'][2].round(3),'knee',P['lowerleg01.L'].round(3),'cuff mid z',((P['upperarm01.L']+P['lowerarm01.L'])/2)[2].round(3),'chest z',P['spine02'][2].round(3),'head top')
bpy.ops.render.render(write_still=True); t1=time.time(); setup(t=1.1,talk=0,**C[0]); bpy.ops.render.render(write_still=False); print('TIME 2nd frame',round(time.time()-t1,2))
