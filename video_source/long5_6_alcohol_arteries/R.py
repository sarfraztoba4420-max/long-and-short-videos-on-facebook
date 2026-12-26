# R.py <shot> <a:b:step|meta> [1024x576] [spp] [out] : renders one shot of the two January long videos (shots.json says which scene file, length, events and framing)
import bpy,sys,json,os,re
RT='/tmp/claude-0/s/403302907423/scratchpad/'; WD=RT+'lng/'
LN=sys.argv[1]; Q=json.load(open(WD+'shots.json'))[LN]; F_=next(RT+d+Q['py'] for d in('lng/','walk/','wk3/','wk2/') if os.path.exists(RT+d+Q['py']) and (Q.get('dir') in(None,d[:-1]))); S_=open(F_).read(); W2=RT+('wk3/' if 'wk3/base.py' in S_ else 'wk2/')
sys.argv=[W2+Q['py'],Q.get('base',LN),sys.argv[2],sys.argv[3] if len(sys.argv)>3 else '1024x576',sys.argv[4] if len(sys.argv)>4 else '5',sys.argv[5] if len(sys.argv)>5 else 'f']
B_=open(W2+'base.py').read()
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
i=B_.index("TL=json.load("); j=B_.index("A3=np.array"); B_=B_[:i]+f"T={Q['dur']!r}; EV={Q.get('ev',{})!r}; "+B_[j:]
B_=rep(B_,"out=HERE+OUT+'/'+SHOT",f"out={WD!r}+OUT+'/'+{LN!r}"); B_=rep(B_,"os.makedirs(HERE+'f/'+SHOT,exist_ok=True); json.dump(M,open(HERE+f'f/{SHOT}/meta.json','w'))",f"os.makedirs({WD!r}+'f/'+{LN!r},exist_ok=True); json.dump(M,open({WD!r}+'f/'+{LN!r}+'/meta.json','w'))")
B_=rep(B_,"print('TIME',SHOT",f"print('TIME',{LN!r}")
B_+=f'''
_aim0=aim; LENS,ROLL,SX_,SY_={Q.get('lens',1.0)!r},{Q.get('roll',0)!r},{Q.get('sx',0)!r},{Q.get('sy',0)!r}
cam.shift_x,cam.shift_y=SX_,SY_
BRIGHT={Q.get('bright',1)!r}; sc.view_settings.exposure+=math.log2(BRIGHT); sc.cycles.samples={Q.get('spp',0)!r} or sc.cycles.samples
def aim(pos,tgt,lens=50):
    _aim0(pos,tgt,lens*LENS)
    if ROLL: co.rotation_euler.rotate_axis('Z',math.radians(ROLL))
from bpy_extras.object_utils import world_to_camera_view as _wcv
def proj(X): bpy.context.view_layer.update(); q=_wcv(sc,co,Vector([float(v) for v in X])); return [float(q.x),float(1-q.y),float(q.z)]
'''
S_,n=re.subn(r"exec\(open\('[^']*wk[23]/base\.py'\)\.read\(\)\)","exec(B_)",S_); assert n==1,n
for a,b in Q.get('sub',[]): S_=rep(S_,a,b)
exec(compile(S_,Q['py'],'exec'))
