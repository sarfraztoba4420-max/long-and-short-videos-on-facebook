# R.py <shot> <a:b:step|meta> [WxH] [spp] [out] : renders one shot of the January 17-23 week in the bright blue look (shots.json: scene file, length, events)
import bpy,sys,json,os,re
RT='/tmp/claude-0/s/403302907423/scratchpad/'; WD=RT+'wk4/'
LN=sys.argv[1]; Q=json.load(open(WD+'shots.json'))[LN]; F_=next(RT+d+Q['py'] for d in('wk4/','lng/','walk/','wk3/','wk2/') if os.path.exists(RT+d+Q['py'])); S_=open(F_).read()
sys.argv=[F_,Q.get('base',LN),sys.argv[2],sys.argv[3] if len(sys.argv)>3 else Q.get('res','576x1024'),sys.argv[4] if len(sys.argv)>4 else '5',sys.argv[5] if len(sys.argv)>5 else 'f']
B_=open(RT+'wk3/base.py').read()
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
i=B_.index("TL=json.load("); j=B_.index("A3=np.array"); B_=B_[:i]+f"T={Q['dur']!r}; EV={Q.get('ev',{})!r}; PAR={Q.get('par',{})!r}; "+B_[j:]
B_=rep(B_,"out=HERE+OUT+'/'+SHOT",f"out={WD!r}+OUT+'/'+{LN!r}"); B_=rep(B_,"os.makedirs(HERE+'f/'+SHOT,exist_ok=True); json.dump(M,open(HERE+f'f/{SHOT}/meta.json','w'))",f"os.makedirs({WD!r}+'f/'+{LN!r},exist_ok=True); json.dump(M,open({WD!r}+'f/'+{LN!r}+'/meta.json','w'))")
B_=rep(B_,"print('TIME',SHOT",f"print('TIME',{LN!r}")
B_+=f'''
WD_={WD!r}
_aim0=aim; LENS,ROLL,SX_,SY_={Q.get('lens',1.0)!r},{Q.get('roll',0)!r},{Q.get('sx',0)!r},{Q.get('sy',0)!r}; WIDE=RX>RY
cam.shift_x,cam.shift_y=SX_,SY_
sc.cycles.samples={Q.get('spp',0)!r} or sc.cycles.samples
def aim(pos,tgt,lens=50):
    _aim0(pos,tgt,lens*LENS)
    if ROLL: co.rotation_euler.rotate_axis('Z',math.radians(ROLL))
from bpy_extras.object_utils import world_to_camera_view as _wcv
def proj(X): bpy.context.view_layer.update(); q=_wcv(sc,co,Vector([float(v) for v in X])); return [float(q.x),float(1-q.y),float(q.z)]
exec(open({(WD+'blue.py')!r}).read())
sc.view_settings.exposure+=math.log2({Q.get('bright',1)!r})
'''
S_,n=re.subn(r"exec\(open\('[^']*wk[23]/base\.py'\)\.read\(\)\)","exec(B_)",S_)
S_,m_=re.subn(r"open\(f'[^']*wk3/\{q_\}\.py'\)\.read\(\)","SRCQ(q_)",S_); n+=m_
S_=re.sub(r"exec\(open\('[^']*lng/pre\.py'\)\.read\(\)\)","0",S_); SRCQ=lambda q:B_ if q=='base' else open(RT+f'wk3/{q}.py').read()
S_=S_.replace("'AgX - High Contrast'","'None'")
if Q['py']=='s_valve.py': S_=rep(rep(S_,"BG.inputs['Color'].default_value=(.075,.004,.004,1)","studio((.34,.02,.018),(.12,.004,.004))"),'exposure=-.80','exposure=-.30')
if Q['py']=='s_route.py': S_=S_.replace("exec(_s)","_s=_BR(_s); exec(_s)",1); n=1; _BR=lambda z:re.sub(r"exec\(open\('[^']*/base\.py'\)\.read\(\)\)","exec(B_)",z)
if Q['py']=='s_route.py' and Q.get('base') in('b3','b4','c5','d4','e7'):      # tubes that go in at the groin: arms straight at the sides, so that no hand lies over the way in
    _BR0=_BR; _BR=lambda z:rep(rep(rep(_BR0(z),"e=30+13*sw","e=10"),"@rax(hx,-sg*34)","@rax(hx,sg*6)"),"ry(sg*9)","ry(sg*3)")
if n==0: S_='exec(B_)\n'+S_
PATCH_='''
_pi0=Person.__init__
def _pi(s,body,mats={}):      # shoe tops and socks that would poke through the trousers are cut away
    _pi0(s,body,mats)
    for o,q in s.po:
        if q['kind']=='shoes' and any(p['kind']!='shoes' and p['kind'] in('clothes','outfit','suit','cloth') for p in body.parts):
            V=toB(body.fit(q['meta'],q['a'],body.V)); z=V[:,2]-V[:,2].min(); me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); d=[f for f in bm.faces if min(z[v.index] for v in f.verts)>.085]; bmesh.ops.delete(bm,geom=d,context='FACES_ONLY'); bm.to_mesh(me); bm.free(); print('shoe faces cut',len(d))
Person.__init__=_pi
'''
S_=S_.replace("from hblend import *","from hblend import *; import bmesh; print(set()); exec(PATCH_)")
for a,b in Q.get('sub',[]): S_=rep(S_,a,b)
exec(compile(S_,Q['py'],'exec'))
