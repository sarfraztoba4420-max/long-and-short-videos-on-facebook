# cut-open real heart for the scenes: H=CutHeart('fourhole'); H.pose(squeeze, atrial squeeze, valve open 0..1)
HF='/tmp/claude-0/s/403302907423/scratchpad/hf/'
def _mix2(m,inner,outer):      # inside surface and outside surface in two colours, from the 'inn' attribute
    nt=m.node_tree; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='inn'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; n=nt.nodes.new('ShaderNodeTexNoise'); tc=nt.nodes.new('ShaderNodeTexCoord'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    def two(c1,c2,lo,hi): r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=lo; r.color_ramp.elements[1].position=hi; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); nt.links.new(n.outputs['Fac'],r.inputs['Fac']); return r.outputs['Color']
    nt.links.new(a.outputs['Fac'],mx.inputs['Factor']); nt.links.new(two(*outer),mx.inputs['A']); nt.links.new(two(*inner),mx.inputs['B']); nt.links.new(mx.outputs['Result'],P(m)['Base Color']); return m
def hmats():
    M={}
    M['vent']=_mix2(mat('vent',(.4,.05,.04),.30,.75,.55,5.5,bd=.10,stretch=(1.6,1.6,.5)),((.36,.028,.024),(.52,.075,.055),.35,.7),((.46,.07,.05),(.80,.52,.28),.42,.66))
    M['atr']=_mix2(mat('atr',(.6,.2,.16),.28,.75,.32,4.5,bd=.07),((.60,.17,.13),(.74,.30,.23),.35,.7),((.50,.10,.075),(.80,.55,.32),.45,.68))
    M['cap']=mat('cap',(.60,.105,.075),.40,.55,.55,9,bd=.030,col2=(.76,.21,.155),cs=7,stretch=(1.7,1,.75)); M['valve']=mat('valve',(.90,.76,.62),.26,.8,.25,9,bd=.02,col2=(.95,.87,.76),cs=4); M['pap']=mat('pap',(.50,.07,.055),.30,.7,.4,6,bd=.05,stretch=(2,2,.6)); M['cho']=mat('cho',(.96,.90,.80),.3,.7,emit=.10,ec=(1,.95,.85))
    M['fat']=mat('fat',(.86,.58,.22),.40,.5,.5,7,bd=.03,col2=(.93,.72,.38),cs=8); M['aor']=mat('aor',(.74,.12,.085),.28,.75,.25,6,bd=.04,col2=(.84,.28,.20),cs=3); M['pul']=mat('pul',(.17,.21,.52),.28,.75,.25,6,bd=.04,col2=(.27,.33,.64),cs=3); M['cav']=mat('cav',(.10,.15,.44),.28,.75,.25,6,bd=.04,col2=(.20,.27,.58),cs=3); M['pv']=mat('pv',(.60,.13,.10),.28,.75,.25,6,bd=.04); M['cor']=mat('corn',(.82,.16,.08),.28,.75); return M
def hclass(k):
    if k=='chordae': return 'cho'
    if k=='fat': return 'fat'
    if 'valve' in k: return 'valve'
    if 'papillary' in k: return 'pap'
    if 'atrium' in k or k=='rim': return 'atr'
    if 'ventric' in k: return 'vent'
    if k.startswith('pulmonary_vein'): return 'pv'
    if k.startswith('pulmonary'): return 'pul'
    if 'vena' in k or 'vein' in k or 'sinus' in k: return 'cav'
    if 'coronary' in k or 'branch' in k or 'marginal' in k or 'descending_artery' in k: return 'cor'
    return 'aor'
class CutHeart:
    def __init__(s,mode,hide=()):
        Z=np.load(HF+f'cut_{mode}.npz'); s.M=hmats(); s.LM={k[3:]:Z[k] for k in Z.files if k.startswith('LM_')}; s.P={}; L=s.LM
        for k in [f[:-3] for f in Z.files if f.endswith('__V')]:
            if k in hide: continue
            V,F,C,I_=(Z[k+'__'+q] for q in 'VFCI'); c=hclass(k); o=mesh(k,V,F.tolist(),s.M[c]); me=o.data; me.materials.append(s.M['cap'] if c in('vent','atr','pap') else s.M[c]); me.polygons.foreach_set('material_index',C.astype(np.int32)); me.polygons.foreach_set('use_smooth',~C); a=me.attributes.new('inn','FLOAT','POINT'); a.data.foreach_set('value',np.ones(len(V),np.float32) if k=='rim' else I_); me.update()
            cap=np.zeros(len(V),bool); cap[np.unique(F[C])]=True; s.P[k]=dict(o=o,V=V.astype(float),cap=cap,c=c)
        base=(L['mitral']+L['tric'])/2; ax=L['apex']-base; AL=np.linalg.norm(ax); ax/=AL; s.base,s.ax,s.AL=base,ax,AL
        for k,q in s.P.items():
            V=q['V']; h=(V-base)@ax; q['w']=(lambda x:x*x*(3-2*x))(np.clip((h+.10*AL)/(.55*AL),0,1))[:,None]; q['rad']=(V-base)-h[:,None]*ax; q['lon']=h[:,None]*ax
            if k in('mitral_valve','tricuspid_valve'):
                c=L['mitral' if k[0]=='m' else 'tric']; a=ax; d=(V-c)@a; r=(V-c)-d[:,None]*a; lo,hi=np.percentile(d,8),d.max(); q['vw']=((lambda x:x*x*(3-2*x))(np.clip((d-lo)/(hi-lo),0,1)))[:,None]; q['vr']=r
            if c_a:=(q['c']=='atr' or k=='rim'): q['ac']=L['mitral']+np.array([0,.3,.9]) if 'left' in k else L['tric']+np.array([-.3,.3,.7])
    def pose(s,v,a=0.,op=0.,extra=None):      # v ventricular squeeze, a atrial squeeze, op valve leaflets: + swings open, - pressed shut; extra(name,V)->V for special shapes
        for k,q in s.P.items():
            V=q['V']; X=V-q['w']*((1.25*v)*q['rad']+(.75*v)*q['lon'])*(1 if q['c'] not in('atr','cav','pv','aor','pul') or k=='rim' else 1)
            if q['c'] in('atr',) and k!='rim': X=X-(1-q['w'])*a*(V-q['ac'])
            if 'vr' in q: X=X+q['vw']*(q['vr']*(.35*op)-s.ax*(.10*max(0,-op)))
            if extra: X=extra(k,X,q)
            X[q['cap'],1]=V[q['cap'],1]; setv(q['o'],X)
class Stream:      # blood cells along a path; rad = path radius at each control point
    def __init__(s,name,pts,rad,n,m,size=.05,seed=1):
        s.C=spline(np.asarray(pts,float),400); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(s.C,axis=0),axis=1))]); s.L=L[-1]; s.l=L; s.r=np.interp(np.linspace(0,1,400),np.linspace(0,1,len(rad)),rad); d=np.gradient(s.C,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; u=np.cross(d,[.31,.22,.93]); u/=np.linalg.norm(u,axis=1)[:,None]; s.d,s.u,s.v=d,u,np.cross(d,u); g=np.random.default_rng(seed); s.s0=g.random(n)*s.L; s.a=g.random(n)*2*np.pi; s.q=np.sqrt(g.random(n)); s.sp=.8+.4*g.random(n); s.e=g.random((n,3))*6.28; s.w=(g.random((n,3))-.5)*3; V,F=disc(12,6,size); s.b=Batch(name,V,F,n,m); s.n=n; s.sc=.8+.4*g.random(n)
    def set(s,dist,t,gain=1.0,vis=None):      # dist = distance travelled so far
        x=(s.s0+dist*s.sp)%s.L; i=np.searchsorted(s.l,x).clip(1,399); j=i; f=((x-s.l[i-1])/(s.l[i]-s.l[i-1]+1e-9))[:,None]; g=lambda A:A[i-1]*(1-f)+A[j]*f; r=(s.r[i]*s.q)[:,None]; X=g(s.C)+r*(np.cos(s.a)[:,None]*g(s.u)+np.sin(s.a)[:,None]*g(s.v)); fade=np.clip(np.minimum(x,s.L-x)/(.10*s.L),0,1)*gain*s.sc
        if vis is not None: fade=fade*vis(x/s.L)
        E_=s.e+s.w*t; ca,sa,cb,sb=np.cos(E_[:,0]),np.sin(E_[:,0]),np.cos(E_[:,1]),np.sin(E_[:,1]); R=np.zeros((s.n,3,3)); R[:,0,0]=cb; R[:,0,2]=sb; R[:,1,0]=sa*sb; R[:,1,1]=ca; R[:,1,2]=-sa*cb; R[:,2,0]=-ca*sb; R[:,2,1]=sa; R[:,2,2]=ca*cb; s.b.set(R*fade[:,None,None],X); return X
def hlights(k=1.0,rim=(.35,.58,1)): return [light((-4.5,-8,6.5),820*k,3.2,(1,.94,.87)),light((6,-7,-2),260*k,4,(.72,.84,1)),light((3,6.5,5),1100*k,3,rim),light((-6,3,-2),420*k,3,rim),light((0,-3.2,.3),26*k,.8,(1,.85,.75))]
