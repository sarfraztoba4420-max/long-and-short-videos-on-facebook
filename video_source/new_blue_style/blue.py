# the bright blue studio look: flat blue behind, soft white light all round, glossy clay-like materials
exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read())
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=0
BLUE=((.010,.350,.800),(.0,.165,.485))
def studio(c0=None,c1=None,cy=.56,k=None,amb=.62,up=.55):      # camera sees the blue; everything else is lit by a soft white room, brighter above
    c0,c1=BLUE if c0 is None or max(c0)<.3 else (c0,c1); nt=w.node_tree; [nt.nodes.remove(q) for q in list(nt.nodes) if q.name!=BG.name]; N=nt.nodes.new; L=nt.links.new; out=N('ShaderNodeOutputWorld'); mx=N('ShaderNodeMixShader'); lp=N('ShaderNodeLightPath'); A=N('ShaderNodeBackground'); B=N('ShaderNodeBackground')
    tc=N('ShaderNodeTexCoord'); a=N('ShaderNodeVectorMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=(.5,cy,0); b=N('ShaderNodeVectorMath'); b.operation='MULTIPLY'; b.inputs[1].default_value=((1.5,1.0,0) if RX>RY else (1.0,1.0,0)); c=N('ShaderNodeVectorMath'); c.operation='LENGTH'; r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='EASE'; r.color_ramp.elements[0].position=.0; r.color_ramp.elements[0].color=(*c0,1); r.color_ramp.elements[1].position=.80; r.color_ramp.elements[1].color=(*c1,1)
    L(tc.outputs['Window'],a.inputs[0]); L(a.outputs[0],b.inputs[0]); L(b.outputs[0],c.inputs[0]); L(c.outputs['Value'],r.inputs['Fac']); L(r.outputs['Color'],A.inputs['Color'])
    sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-1; mr.inputs['From Max'].default_value=1; mr.inputs['To Min'].default_value=amb-up/2; mr.inputs['To Max'].default_value=amb+up/2; L(sp.outputs['Z'],mr.inputs['Value']); B.inputs['Color'].default_value=(.93,.96,1,1); L(mr.outputs['Result'],B.inputs['Strength'])
    L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(B.outputs[0],mx.inputs[1]); L(A.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs['Surface'])
def keyl(tg=(0,0,0),s=1.,k=1.): return [light((tg[0]-3.2*s,tg[1]-4.5*s,tg[2]+5.0*s),330*k*s*s,2.0*s,(1,.97,.92),tg),light((tg[0]+4.6*s,tg[1]-3.0*s,tg[2]+1.0*s),95*k*s*s,2.6*s,(.80,.90,1),tg),light((tg[0]+.5*s,tg[1]+4.6*s,tg[2]+3.6*s),160*k*s*s,2.4*s,(.75,.90,1),tg)]
def orb(az,el,d,tg,l=50): a,e=math.radians(az),math.radians(el); aim((tg[0]+d*math.sin(a)*math.cos(e),tg[1]-d*math.cos(a)*math.cos(e),tg[2]+d*math.sin(e)),tg,l)
lp=lambda a,b,u:A3(a,float)*(1-u)+A3(b,float)*u; away=A3([0,0,900.]); rng=np.random.default_rng(3)
ss=lambda v,a,b:(lambda q:q*q*(3-2*q))(np.clip((np.asarray(v,float)-a)/(b-a),0,1))
def itp(t,*k): return float(np.interp(t,[x[0] for x in k],[x[1] for x in k]))
def smk(t,K):      # smooth keyed value: [(time, value or tuple), ...]
    if t<=K[0][0]: return A3(K[0][1],float)
    for a,b in zip(K,K[1:]):
        if t<=b[0]: u=sm(t,a[0],b[0]); return A3(a[1],float)*(1-u)+A3(b[1],float)*u
    return A3(K[-1][1],float)
# --- clay palette
C=dict(skin=(.56,.272,.150),epi=(.80,.27,.25),derm=(.90,.56,.48),fat=(.93,.60,.11),red=(.74,.015,.012),blue=(.015,.055,.42),purple=(.165,.035,.80),teal=(.03,.62,.66),mus=(.60,.075,.06),bone=(.88,.80,.63),white=(.88,.88,.88),water=(.06,.36,.95),yel=(1,.62,.015),green=(.01,.50,.12),btn=(.92,.022,.018),dark=(.03,.035,.05))
def clay(n,c,rough=.30,coat=.45,bump=0,bs=8,bd=.05,**k): return mat(n,C.get(c,c) if isinstance(c,str) else c,rough,coat,bump,bs,bd=bd,**k)
def chrome(n='chr',c=(.62,.64,.68),r=.16): return metal(mat(n,c,r,0),1)
# --- a block of skin, cut open in front (front face at y=0, going back to y=D). x across, z up, skin surface at z=0
def wrinkles(m,s=1.):      # fine crossing skin lines
    nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=5.5*s; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3*s; n.inputs['Detail'].default_value=3; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.62,1); L(tc.outputs['Object'],mp.inputs[0]); a=N('ShaderNodeMixRGB'); a.inputs[0].default_value=.30; L(mp.outputs[0],a.inputs[1]); L(n.outputs['Color'],a.inputs[2]); L(a.outputs[0],v.inputs['Vector']); r=N('ShaderNodeMapRange'); r.inputs['From Max'].default_value=.10; L(v.outputs['Distance'],r.inputs['Value']); b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.10; b.inputs['Distance'].default_value=.020/s; L(r.outputs['Result'],b.inputs['Height']); b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.25; b2.inputs['Distance'].default_value=.10/s; L(n.outputs['Fac'],b2.inputs['Height']); L(b.outputs['Normal'],b2.inputs['Normal']); L(b2.outputs['Normal'],P(m)['Normal']); return m
SK_COL2=(.63,.335,.20)
def lumpy(m,s=3.0,st=.8,d=.16):      # fat: many small round lobules
    nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.feature='SMOOTH_F1'; v.inputs['Scale'].default_value=s; v.inputs['Smoothness'].default_value=.35; v2=N('ShaderNodeTexVoronoi'); v2.feature='SMOOTH_F1'; v2.inputs['Scale'].default_value=s*2.3; L(tc.outputs['Object'],v.inputs['Vector']); L(tc.outputs['Object'],v2.inputs['Vector']); a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.35; L(v2.outputs['Distance'],a.inputs[0]); L(v.outputs['Distance'],a.inputs[2]); b=N('ShaderNodeBump'); b.invert=True; b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=d; L(a.outputs[0],b.inputs['Height']); L(b.outputs['Normal'],P(m)['Normal']); return m
def skinmat(n='skin',s=1.): return wrinkles(mat(n,C['skin'],.46,.13,0,col2=SK_COL2,cs=1.1*s),s)
def gridf(nu,nv): return [(i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)]
class Block:
    def __init__(s,W=3.4,D=3.6,ep=.15,dm=1.25,ft=1.15,cut=False,nx=150,fatm=None,back=False):
        s.p=[]; s.W,s.D,s.ep,s.dm,s.ft=W,D,ep,dm,ft; s.M=dict(skin=skinmat(),epi=clay('epi','epi',.34,.5),derm=clay('derm','derm',.36,.45,.55,2.6,.09,stretch=(.55,1,2.6),col2=(.95,.66,.58),cs=1.5),fat=fatm or lumpy(clay('fat','fat',.32,.55,col2=(.98,.72,.22),cs=3.2)),raw=clay('raw',(.50,.055,.035),.40,.45,.8,7,.05,col2=(.66,.13,.08),cs=6)); s.cut=cut
        for x0,x1 in(((-W,0),(0,W)) if cut else ((-W,W),)):
            x=np.linspace(x0,x1,nx//(2 if cut else 1)+1); s.half(x,x0,x1)
    def zl(s,x,k):      # resting height of the layer borders
        x=np.asarray(x,float)
        if k==0: return 0*x
        if k==1: return -s.ep*(.62+.38*np.sin(x*9.5+.8*np.sin(x*2.3))*(.75+.25*np.sin(x*3.1+1)))
        if k==2: return -s.ep-s.dm-.07*np.sin(x*2.1+.5)-.035*np.sin(x*6.3)
        return -s.ep-s.dm-s.ft-.09*np.sin(x*1.7)-.06*np.sin(x*4.6+1)-.045*np.sin(x*11.3)-.03*np.sin(x*19+2)
    def add(s,n,V,F,m,sm_=True): V=A3(V,float); o=mesh(n,V,F,m,sm_); s.p.append((o,V)); return o
    def half(s,x,x0,x1):
        nx=len(x); y=np.linspace(0,1,44)**1.35*s.D; X,Y=np.meshgrid(x,y,indexing='ij'); s.add('top',np.stack([X,Y,0*X],-1).reshape(-1,3),gridf(nx,len(y)),s.M['skin'])
        for k,(m,q,bul) in enumerate((('epi',5,.012),('derm',26,.0),('fat',26,.10))):
            a,b=s.zl(x,k),s.zl(x,k+1); u=np.linspace(0,1,q); Z=a[:,None]*(1-u)+b[:,None]*u; X=np.repeat(x[:,None],q,1); Yb=-bul*np.clip(np.sin(np.pi*u),0,1)[None]**.5
            if m=='fat': Yb=Yb*(1+.9*np.array([[noise.noise(Vector((xx*2.6,zz*2.6,3.3))) for zz in zr] for xx,zr in zip(x,Z)]))
            s.add(m,np.stack([X,0*X+Yb,Z],-1).reshape(-1,3),gridf(nx,q),s.M[m])
        yb=np.linspace(0,1,8)*s.D; X,Y=np.meshgrid(x,yb,indexing='ij'); Z=np.repeat(s.zl(x,3)[:,None],8,1)-.08*np.sin(Y*3); s.add('bot',np.stack([X,Y,Z],-1).reshape(-1,3),gridf(nx,8),s.M['fat'])
        if s.cut:      # raw wound wall at x=0
            z=np.linspace(0,-s.ep-s.dm-s.ft,40); Y,Z=np.meshgrid(yb,z,indexing='ij'); e=1e-3*(1 if x0==0 else -1); s.add('raw',np.stack([0*Y+e,Y,Z],-1).reshape(-1,3),gridf(8,40),s.M['raw'])
        for xe in({x0,x1}-({0} if s.cut else set())):      # outer side faces
            for k,m in enumerate(('epi','derm','fat')):
                a,b=float(s.zl(xe,k)),float(s.zl(xe,k+1)); Y,Z=np.meshgrid(yb,np.linspace(a,b,6),indexing='ij'); s.add('sd',np.stack([0*Y+xe,Y,Z],-1).reshape(-1,3),gridf(8,6),s.M[m])
    def warp(s,f):      # f(V) -> new positions, applied to every part
        for o,V in s.p: setv(o,f(V))
def vtube(pts,r,m,n=90,q=14,name='v'): o=Tube(name,n,m,q); o.set(spline(pts,n),r); return o
class Balls:      # many small glossy spheres
    def __init__(s,n,m,r=1.,q=(12,8),name='b'): s.n=n; s.b=Batch(name,*ball(q[0],q[1],r),n,m)
    def set(s,X,r): r=np.broadcast_to(np.asarray(r,float),(s.n,)); s.b.set(np.eye(3)[None]*np.maximum(r,1e-5)[:,None,None],np.where(r[:,None]>2e-5,X,away))
def rots(e): c,s_,cb,sb=np.cos(e[:,0]),np.sin(e[:,0]),np.cos(e[:,1]),np.sin(e[:,1]); R=np.zeros((len(e),3,3)); R[:,0,0]=cb; R[:,0,2]=sb; R[:,1,0]=s_*sb; R[:,1,1]=c; R[:,1,2]=-s_*cb; R[:,2,0]=-c*sb; R[:,2,1]=s_; R[:,2,2]=c*cb; return R
def arrow3(m=None,L=1.,wd=.34,th=.16):      # solid arrow lying along +x in the xz plane
    m=m or clay('arr','yel',.35,.4,emit=.35); h=wd; b=.42*wd; pts=[(-L/2,-b),(L/2-h*1.05,-b),(L/2-h*1.05,-h),(L/2,0),(L/2-h*1.05,h),(L/2-h*1.05,b),(-L/2,b)]; bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,-th/2,z)) for x,z in pts]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [v.co.__setitem__(1,th/2) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.018*L,segments=2,profile=.5,affect='EDGES'); me=bpy.data.meshes.new('a'); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new('a',me); sc.collection.objects.link(o); return o
def thumb(m=None,L=3.0):      # a thumb: soft pad below, nail above; tip at the origin, going back along +x
    m=m or skinmat('thm',1.6); s_=np.linspace(0,1,46); w_=np.interp(s_,[0,.02,.06,.13,.25,.40,.52,.66,1],[.02,.22,.38,.50,.56,.53,.54,.60,.66]); h_=np.interp(s_,[0,.02,.06,.13,.25,.40,.52,.66,1],[.02,.17,.29,.38,.44,.43,.45,.50,.58]); w_=np.convolve(np.pad(w_,2,'edge'),[.1,.2,.4,.2,.1],'valid'); h_=np.convolve(np.pad(h_,2,'edge'),[.1,.2,.4,.2,.1],'valid'); w_[0]=h_[0]=.01; k=40; V=[]
    for s1,ww,hh in zip(s_,w_,h_):
        for i in range(k): a=2*math.pi*i/k; z=hh*math.sin(a); z*=(1.12 if z<0 and s1<.45 else 1); cr=.018*math.exp(-((s1-.47)/.012)**2)+.014*math.exp(-((s1-.52)/.010)**2); V.append((s1*L,ww*math.cos(a)*(1-cr),z*(1-cr)+.10*s1**2*L))
    F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(45) for i in range(k)]; o=mesh('thumb',V,F,m); N=[]; nu,nv=16,14
    for i in range(nu):
        u=i/(nu-1); s1=.028+.27*u; ww=np.interp(s1,s_,w_)*.80; hh=np.interp(s1,s_,h_)
        for j in range(nv): a=math.pi/2+(j/(nv-1)-.5)*1.72*(1-.35*max(0,(u-.75)/.25)**2); N.append((s1*L,np.interp(s1,s_,w_)*math.cos(a)*1.01,hh*math.sin(a)+.10*s1**2*L+.030*math.sin(math.pi*min(1,max(0,(j/(nv-1)))))**.4*(1-.8*max(0,(u-.9)/.1))+.004))
    nl=mesh('nail',N,gridf(nu,nv),clay('nail',(.90,.60,.52),.14,.9)); return empty((o,nl))
class Confetti:
    def __init__(s,n=130,seed=4):
        g=np.random.default_rng(seed); s.g=[g.normal(size=(n,3)),g.random((n,4))]; s.n=n; cols=['btn','yel','green','purple','water','white']; s.b=[Batch('cf',[(-.055,0,-.035),(.055,0,-.035),(.055,0,.035),(-.055,0,.035)],[(0,1,2,3)],n//6+1,clay('cf'+c,c,.4,.2,emit=.25)) for c in cols]
    def set(s,t,c=(0,0,0),v=4.2):
        k=s.n//6+1
        for i,b in enumerate(s.b):
            d=s.g[0][(np.arange(k)*6+i)%s.n]; q=s.g[1][(np.arange(k)*6+i)%s.n]; d=d/np.linalg.norm(d,axis=1)[:,None]; d[:,2]=np.abs(d[:,2])*.9+.25; sp=v*(.35+.75*q[:,0]); tt=max(0,t); X=A3(c)+d*(sp*(1-np.exp(-2.6*tt))/2.0)[:,None]; X[:,2]-=1.15*tt*tt; R=rots(np.stack([q[:,1]*6+t*(3+6*q[:,2]),q[:,3]*6+t*4],1)); b.set(R*(0 if t<=0 else 1.35),X if t>0 else X+away)
def pillm(wd,ht,dp,bev,m,k=26,q=9):      # stadium shape with a rounded front edge, front face at y=-dp/2
    o=[]; r=ht/2; a=wd/2-r
    for sx,a0 in((1,-90),(-1,90)): o+=[(sx*a,math.radians(a0+180*i/k)) for i in range(k+1)]
    R=[]
    for j in range(q): t=math.pi/2*j/(q-1); R.append((r-bev+bev*math.sin(t),-dp/2+bev*(1-math.cos(t))))
    R=[(1e-3,-dp/2-.05*bev),(.45*r,-dp/2-.04*bev)]+R+[(r,dp/2-.05),(r-.05,dp/2)]; n=len(o); V=[(c+rr*math.cos(t),y,rr*math.sin(t)) for rr,y in R for c,t in o]; F=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(len(R)-1) for i in range(n)]+[tuple(range(n)),tuple(range((len(R)-1)*n,len(R)*n))[::-1]]; return mesh('pill',V,F,m)
class Button:      # 3D FOLLOW button facing the camera: white tray, red pill; press(p) 0..1 pushes it in, on -> green
    def __init__(s,wd=3.3,ht=1.36,a='FOLLOW',b='FOLLOWING'):
        s.tray=pillm(wd+.42,ht+.42,.42,.13,clay('tray','white',.25,.5)); s.tray.location=(0,.36,0); s.red=clay('btnr','btn',.18,.8,emit=.10); s.pill=pillm(wd,ht,.62,.17,s.red); s.w1=clay('wt','white',.3,.3,emit=.35); s.ta=text(a,.62,s.w1,(0,-.33,0),ext=.05); s.tb=text(b,.43,s.w1,(-.30,-.33,0),ext=.05); s.tk=Tube('tk',30,s.w1,12); s.tk.set(spline([(1.02,-.34,.02),(1.16,-.34,-.15),(1.46,-.34,.24)],30),.062); s.e=empty((s.tray,s.pill,s.ta,s.tb,s.tk.o)); s.i=empty((s.pill,s.ta,s.tb,s.tk.o)); s.i.parent=s.e
    def press(s,p,on): s.i.location=(0,.24*p,0); base(s.red,C['green'] if on else C['btn']); emi(s.red,C['green'] if on else C['btn'],.10); s.ta.hide_render=on; s.tb.hide_render=s.tk.o.hide_render=not on
def glass(name,col=(.12,.55,1),strength=.6,blend=.3,base=.02):      # see-through skin in this look: soft tan, clearer in the middle
    m=clay(name,(.80,.50,.33),.34,.35); nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; em=N('ShaderNodeEmission'); lw=N('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value=.42; ad=N('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.62; ad.inputs[2].default_value=.10; ad.use_clamp=True; L(lw.outputs['Facing'],ad.inputs[0]); L(ad.outputs[0],P(m)['Alpha']); m['em']=em.name; m['ad']=ad.name; return m
def skinalpha(m,k): m.node_tree.nodes[m['ad']].inputs[2].default_value=k
def floor(*a,**k): pass
def attrmix(m,name,col):      # paint: where the point value 'name' is 1 the colour becomes col
    nt=m.node_tree; b=P(m)['Base Color']; N=nt.nodes.new; mx=N('ShaderNodeMix'); mx.data_type='RGBA'; a=N('ShaderNodeAttribute'); a.attribute_name=name; nt.links.new(a.outputs['Fac'],mx.inputs['Factor']); mx.inputs['B'].default_value=(*col,1)
    if b.is_linked: nt.links.new(b.links[0].from_socket,mx.inputs['A'])
    else: mx.inputs['A'].default_value=b.default_value[:]
    nt.links.new(mx.outputs['Result'],b); return m
def seta(o,name,v):
    a=o.data.attributes.get(name) or o.data.attributes.new(name,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(v,np.float32)); o.data.update()
def vnorm(V,F):
    n=np.zeros_like(V); F=np.asarray(F); fn=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,-1]]-V[F[:,1]]) if F.shape[1]==4 else np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(n,F[:,i],fn) for i in range(F.shape[1])]; return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
def glow(c=(1,.05,.02),r=1.,s=1.):      # soft round patch of coloured light, always faces the camera: returns set(pos, radius, strength)
    m=bpy.data.materials.new('glow'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; o=N('ShaderNodeOutputMaterial'); tr=N('ShaderNodeBsdfTransparent'); em=N('ShaderNodeEmission'); em.inputs['Color'].default_value=(*c,1); em.inputs['Strength'].default_value=1.2; mx=N('ShaderNodeMixShader'); tc=N('ShaderNodeTexCoord'); ln=N('ShaderNodeVectorMath'); ln.operation='LENGTH'; mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs['From Min'].default_value=1; mr.inputs['From Max'].default_value=0; mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=0; L(tc.outputs['Object'],ln.inputs[0]); L(ln.outputs['Value'],mr.inputs['Value']); L(mr.outputs['Result'],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs['Surface']); m.cycles.emission_sampling='NONE'
    a=np.linspace(0,2*np.pi,41)[:-1]; ob=mesh('glow',[(math.cos(x),math.sin(x),0) for x in a],[tuple(range(40))],m); ob.visible_diffuse=ob.visible_glossy=ob.visible_shadow=False
    def f(p,rad,k,toward=.0): ob.hide_render=k<.01; d=A3(co.location)-A3(p,float); d/=np.linalg.norm(d); ob.location=[float(q) for q in A3(p,float)+d*toward]; ob.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler(); ob.scale=(rad,)*3; mu.inputs[1].default_value=k
    return f
studioB=studio
studio()
_run0=run
def run(pose):      # the first picture is posed twice, so glows face the camera from the very first frame
    st=[0]
    def p(t):
        if not st[0]: st[0]=1; pose(t)
        return pose(t)
    _run0(p)
