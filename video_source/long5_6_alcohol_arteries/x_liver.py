# the whole liver (real shape, BodyParts3D) with the gallbladder: healthy, pale and swollen, or back again. EV: f0,f1 = fatty at start and end, k0,k1 = when, ghost = outline of the normal size, cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); from bpgeo import part as _p1
N2='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz2/'
def prt(i):
    if os.path.exists(N2+i+'.npz'): d=np.load(N2+i+'.npz'); return d['V'].astype(float)*100,d['F']
    return _p1(i)
V,F=prt('FMA7197'); C0=(V.max(0)+V.min(0))/2; V=(V-C0)/4.; GV,GF=prt('FMA7202'); GV=(GV-C0)/4.; print('liver',len(V),V.min(0).round(2),V.max(0).round(2))
ed=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0); dg=np.zeros(len(V)); np.add.at(dg,ed[:,0],1); np.add.at(dg,ed[:,1],1); VS=V.copy()
for _ in range(14): q=np.zeros_like(VS); np.add.at(q,ed[:,0],VS[ed[:,1]]); np.add.at(q,ed[:,1],VS[ed[:,0]]); VS=VS*.5+.5*q/np.maximum(dg,1)[:,None]
n=np.zeros_like(V); fn=np.cross(VS[F[:,1]]-VS[F[:,0]],VS[F[:,2]]-VS[F[:,0]]); [np.add.at(n,F[:,i],fn) for i in range(3)]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
if ((V-V.mean(0))*n).sum()<0: n=-n
lm=mat('liv',(.30,.035,.022),.26,.75,.35,9,bd=.02,col2=(.38,.055,.032),cs=3.5); RP=[q for q in lm.node_tree.nodes if q.type=='VALTORGB'][0].color_ramp; LO=mesh('liver',V,F.tolist(),lm); gb=mat('gb',(.10,.26,.06),.25,.8,.2,10,bd=.01); GO=mesh('gb',GV,GF.tolist(),gb); gh=glass('ghost',(.30,.80,1),.95,.18,.0); GH_=mesh('gh',V*1.003,F.tolist(),gh); GH_.hide_render=not EV.get('ghost')
nt=lm.node_tree; vr=nt.nodes.new('ShaderNodeTexVoronoi'); vr.inputs['Scale'].default_value=17; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],vr.inputs['Vector']); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.0; mr.inputs['From Max'].default_value=.55; mr.inputs['To Min'].default_value=1; mr.inputs['To Max'].default_value=0; nt.links.new(vr.outputs['Distance'],mr.inputs['Value']); mm=nt.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=0; nt.links.new(mr.outputs['Result'],mm.inputs[0]); nt.links.new(mm.outputs[0],P(lm)['Emission Strength']); P(lm)['Emission Color'].default_value=(1,.72,.30,1)
studio((.032,.095,.170),(.004,.014,.032),.52,(.95,1.1)); light((-4,-6,6),520,3,(1,.95,.90)); light((5,-5,-1),190,4,(.70,.82,1)); light((2,5,5),620,3,(.45,.68,1)); light((-5,3,1),240,3,(1,.60,.45)); sc.cycles.max_bounces=3
def pose(t):
    f=EV['f0']+(EV['f1']-EV['f0'])*sm(t,EV['k0'],EV['k1']); w_=1+.012*math.sin(t*3.2); X=V*w_*(1+.035*f)+n*(.150*f)[...,None] if isinstance(f,np.ndarray) else (V*w_*(1+.035*f)+n*(.150*f)); setv(LO,X); setv(GO,GV*w_*(1+.035*f)+A3([0,-.10*f,-.12*f])); a,b=mixc((.30,.035,.022),(.80,.47,.17),f),mixc((.38,.055,.032),(.90,.62,.29),f); RP.elements[0].color=(*a,1); RP.elements[1].color=(*b,1); mm.inputs[1].default_value=.10*f; P(lm)['Roughness'].default_value=.26+.10*f
    keys([(a_,b_,c_,d,tuple(g),h) for a_,b_,c_,d,g,h in EV['cam']],t); return dict(liver=(-.6,-1.0,.5),edge=tuple(X[int(np.argmin(X[:,2]))]),top=tuple(X[int(np.argmax(X[:,2]))]),right=tuple(X[int(np.argmax(X[:,0]))]))
run(pose)
