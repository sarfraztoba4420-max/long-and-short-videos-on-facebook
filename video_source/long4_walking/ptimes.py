import sys,importlib.util,json
sys.argv=['x']
s=importlib.util.spec_from_file_location('vw','/tmp/claude-0/s/403302907423/scratchpad/walk/v_walk.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
P=5869/12/24; T=json.load(open('/tmp/claude-0/s/403302907423/scratchpad/walk/timelineW.json')); st=sorted((v,k) for k,v in T['starts'].items()) if isinstance(T['starts'],dict) else []
S=T['shots']; 
for a,amt,h,px,py in m.PUNCH:
    n=''
    print(f'{a:7.2f}s  part {int(a/P):2d}  +{amt:.2f} for {h}s centre {px},{py}')
