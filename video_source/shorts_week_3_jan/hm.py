import bpy,sys,re,numpy as np
src=open('/tmp/claude-0/s/403302907423/scratchpad/bp/organs.py').read(); HRA='/tmp/claude-0/s/403302907423/scratchpad/hra/rel/'
bpy.ops.wm.read_factory_settings(use_empty=True); exec(src[src.index('def load('):src.index('def weld(')]); A3=np.array
B=load('v2.0/models/3d-vh-m-allen-brain.glb',lambda n:True); al=np.concatenate([v for v,_ in B.values()]); print('brain',al.min(0).round(3),al.max(0).round(3),len(B),sum(len(f) for _,f in B.values()))
for k in B:
    if re.search('pons|midbrain|medulla|chiasm|hypothal|insula|cerebellum',k): print(k,B[k][0].min(0).round(3),B[k][0].max(0).round(3))
S=max(load('v1.3/models/VH_M_Skin.glb').values(),key=lambda q:len(q[0]))[0]
for z in(.55,.60,.65,.70,.75,.80,.85,.90): s=S[(abs(S[:,2]-z)<.006)&(abs(S[:,0])<.13)]; print('skin z',z,s.min(0).round(3),s.max(0).round(3))
V=load('v1.4/models/3d-vh-m-blood-vasculature.glb',lambda n:bool(re.search('brachiocephalic_artery|carotid|subclavian|aortic_arch',n)))
for n,(X,F) in V.items():
    print(n,X.min(0).round(3),X.max(0).round(3)); 
    if 'b' in n[-1:]: 
        for z in np.linspace(X[:,2].min()+.004,X[:,2].max()-.004,6): s=X[abs(X[:,2]-z)<.004]; print('   z%.3f c'%z,s.mean(0).round(3))
print(sorted(B)[:200:4])
