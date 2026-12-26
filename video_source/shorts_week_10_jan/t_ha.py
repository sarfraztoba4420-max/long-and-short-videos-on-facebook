import sys; sys.argv=['x','a2','1','64x64']
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/wk2'); import heart2 as H
obs,root,M=H.load(False); print('root',root.matrix_world if root else None); print({k:v.name for k,v in M.items()})
for n,o in obs.items():
    V=np.array([v.co[:] for v in o.data.vertices]); print(f"{n:42s} {len(V):6d} c{V.mean(0).round(2)} lo{V.min(0).round(2)} hi{V.max(0).round(2)} {o.data.materials[0].name}")
