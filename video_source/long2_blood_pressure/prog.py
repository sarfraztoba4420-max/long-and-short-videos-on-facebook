import json,glob
T=json.load(open('/tmp/claude-0/s/403302907423/scratchpad/bp/timeline.json')); o=[];L={'P':0,'A':0}
for s in T['shots']:
    if s['name']=='gauge': continue
    n=len(range(0,round(s['dur']*24),s['step'])); h=len(glob.glob(f"/tmp/claude-0/s/403302907423/scratchpad/bp/f/{s['name']}/*.png")); k='P' if s['kind']=='P' else 'A'; L[k]+=max(0,n-h)
    if h<n: o.append(f"{s['name']}:{h}/{n}")
print('left',L,' '.join(o))
