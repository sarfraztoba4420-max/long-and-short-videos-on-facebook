# lay.py <video[_t]> from to : layout check with the quick test pictures (pv/) instead of the final ones -> lay_<n>.png. two moments a shot: the pv frames
import sys,json,glob,os,cv2,re
V=sys.argv[1]; v=V.replace('_t',''); a,b=int(sys.argv[2]),int(sys.argv[3]); T=json.load(open('timeline.json')); ts=[]
for x in [x for x in T['shots'] if x['video']==v][a:b]:
    for f in sorted(glob.glob(f"pv/{x['name']}/*.png"))[-1:]: ts.append(x['t0']+int(f[-8:-4])/24+.02)
s=open('v.py').read(); k="exec(K_); OV="
assert s.count(k)==1
sys.argv=['v.py',V,f'lay_{a}.png']+['%.2f'%t for t in ts]; exec(compile("import re\n"+s,'v','exec'))
