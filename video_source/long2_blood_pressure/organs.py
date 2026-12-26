exec(open('/tmp/claude-0/s/403302907423/scratchpad/bp/base3.py').read())
import re; HR=1.15
def load(f,want=None):
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=HRA+f); bpy.context.view_layer.update(); O={}
    for o in [o for o in bpy.data.objects if o not in old]:
        n=o.name.replace('VH_M_','').replace('Allen_','')
        if o.type=='MESH' and (want is None or want(n)):
            w=np.array(o.matrix_world); X=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',X); O[n]=[X.reshape(-1,3)@w[:3,:3].T+w[:3,3],[tuple(p.vertices) for p in o.data.polygons]]
        bpy.data.objects.remove(o)
    return O
def weld(V,F):
    k=np.round(V*2e5).astype(np.int64); _,i,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); G=[]
    for f in F:
        g=[int(inv[x]) for x in f]; g=[x for j,x in enumerate(g) if x!=g[j-1]]
        if len(set(g))>2: G.append(tuple(g))
    return V[i],G
def split(V,F,p,n):      # cut a solid along a plane: returns ((wall,cap) on the side away from n, (wall,cap) on the n side)
    out=[]
    for sg in(1,-1):
        bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]
        for f in F:
            try: bm.faces.new([vs[i] for i in f])
            except ValueError: pass
        g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=A3(n)*sg,clear_outer=True)['geom_cut']; ed=[e for e in g if isinstance(e,bmesh.types.BMEdge)]; old=set(bm.faces); bmesh.ops.triangle_fill(bm,edges=ed,use_beauty=True,use_dissolve=False); bm.verts.index_update(); X=A3([v.co[:] for v in bm.verts]) if len(bm.verts) else np.zeros((0,3)); W=[tuple(v.index for v in f.verts) for f in bm.faces if f in old]; C=[tuple(v.index for v in f.verts) for f in bm.faces if f not in old]; bm.free()
        def sub(F):
            if not F: return (np.zeros((0,3)),[])
            u=np.unique(np.concatenate([list(f) for f in F])); mp={int(a):i for i,a in enumerate(u)}; return X[u],[tuple(mp[i] for i in f) for f in F]
        out.append((sub(W),sub(C)))
    return out
def dens(V,F,mx,n=3):      # finer triangles so a flat cut can bend and carry detail
    bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]
    for f in F:
        try: bm.faces.new([vs[i] for i in f])
        except ValueError: pass
    for _ in range(n):
        e=[e for e in bm.edges if e.calc_length()>mx]
        if not e: break
        bmesh.ops.subdivide_edges(bm,edges=e,cuts=1); bmesh.ops.triangulate(bm,faces=bm.faces[:])
    bmesh.ops.beautify_fill(bm,faces=bm.faces[:],edges=bm.edges[:]); bm.verts.index_update(); r=(A3([v.co[:] for v in bm.verts]),[tuple(v.index for v in f.verts) for f in bm.faces]); bm.free(); return r
P_=float
MM=.001
# =====================================================================================================================
if SHOT in('body','body2'):
    K=10.0       # metres -> scene units
    sk=load('v1.3/models/VH_M_Skin.glb'); V,F=max(sk.values(),key=lambda q:len(q[0])); keep=V[:,2]>.05; F=[f for f in F if all(keep[i] for i in f)]; V=V*K; gl=glass('skin',(.10,.50,1),.55,.22,.015); o=mesh('skin',V,F,gl)
    ves=load('v1.4/models/3d-vh-m-blood-vasculature.glb',lambda n:not re.search('retinal|ciliary|ophthal|opthal|rectal|puden|colic|sigmoid|mesent|gastr|splen|hepat|portal|pancre|vesic|obtur|glute|sacral|femor|iliac',n))
    art=mat('art',(.75,.02,.03),.3,.4,emit=.9,ec=(1,.05,.04)); vei=mat('vei',(.05,.10,.45),.3,.4,emit=.25,ec=(.1,.25,1))
    def join(it,m,name):
        VV=[];FF=[];k=0
        for v,f in it: v=v*K; ok=[g for g in f if max(v[i][2] for i in g)>.5]; VV.append(v); FF+=[tuple(i+k for i in g) for g in ok]; k+=len(v)
        return mesh(name,np.concatenate(VV),FF,m)
    AR=join([q for n,q in ves.items() if re.search('arter|aort|carot|trunk',n) and not re.search('pulmonary',n)],art,'arteries'); VE=join([q for n,q in ves.items() if re.search('vein|cava|sinus',n) and not re.search('pulmonary',n)],vei,'veins')
    hm=mat('heart',(.62,.05,.05),.35,.5,.3,3,emit=.3,ec=(1,.08,.05)); H=load('v1.3/models/VH_M_Heart.glb',lambda n:'ventricle' in n or 'atrium' in n); HO=join(H.values(),hm,'heart'); hv=np.empty(len(HO.data.vertices)*3,np.float32); HO.data.vertices.foreach_get('co',hv); hv=hv.reshape(-1,3).copy(); hc=hv.mean(0)
    km=mat('kid',(.55,.16,.09),.35,.5,.3,3,emit=.3,ec=(1,.25,.08)); kd={}; [kd.update(load(f'v1.3/models/VH_M_Kidney_{s}.glb',lambda n:'capsule' in n)) for s in 'LR']; KO=join(kd.values(),km,'kid')
    bmt=mat('brain',(.85,.52,.48),.4,.4,emit=.28,ec=(1,.45,.40)); B=load('v2.0/models/3d-vh-m-allen-brain.glb',lambda n:'gyr' in n or 'cereb' in n or 'pons' in n or 'lobule' in n or 'cune' in n or 'pole' in n or 'operc' in n or 'medulla' in n); BO=join(B.values(),bmt,'brain')
    em=mat('eye',(.95,.95,.95),.15,.9,emit=.5); ec_=A3([.0365,-.083,.810])*K; EY=[mesh('e',A3(ball(20,14,.115)[0])+ec_*A3([s,1,1]),ball(20,14)[1],em) for s in(1,-1)]; irm=mat('iris',(.05,.15,.30),.2,.8,emit=.3); [mesh('ir',A3(ball(16,10,.062)[0])*A3([1,.35,1])+ec_*A3([s,1,1])+A3([0,-.10,0]),ball(16,10)[1],irm) for s in(1,-1)]
    light((-6,-10,14),900,5,(1,.93,.88),(0,0,6)); light((7,-6,3),300,5,(.4,.65,1),(0,0,5)); light((0,8,9),700,5,(.3,.55,1),(0,0,5)); BG.inputs['Color'].default_value=(.002,.008,.02,1)
    kc=A3([.072,.027,.303])*K
    def pose(t):
        u=t/T; p=wave(t*HR); q=hc+(hv-hc)*(1-.07*p); setv(HO,q)
        gw=lambda a:(.25+1.3*sm(t,a,a+.35)*(1-.45*sm(t,a+.6,a+1.4)))
        if SHOT=='body': P(art)['Emission Strength'].default_value=.45+.9*p; P(hm)['Emission Strength'].default_value=gw(.9); P(bmt)['Emission Strength'].default_value=.8*gw(1.5); P(km)['Emission Strength'].default_value=gw(2.1); P(em)['Emission Strength'].default_value=2.2*gw(2.7); az=-26+34*u; r=19.8-1.7*u; z=5.58
        else: d=1-.75*sm(t,1.6,T); P(art)['Emission Strength'].default_value=(.45+.9*p)*d; [setattr(P(m)['Emission Strength'],'default_value',.8*d) for m in(hm,km,bmt,em)]; az=16-26*u; r=15-3.0*u; z=6.2+.4*u
        a=math.radians(az); aim((r*math.sin(a),-r*math.cos(a),z+.6),(0,0,z-.05),50)
        return dict(heart=hc,brain=(0,-.1,8.45),kidney=kc,kidneyR=kc*A3([-1,1,1]),eye=ec_+A3([0,-.12,0]),artery=A3([.021,-.025,.633])*K,shoulder=(1.9,0,5.6))
# =====================================================================================================================
if SHOT=='heart':
    K=100.0; O=load('v1.3/models/VH_M_Heart.glb'); O={n:weld(*q) for n,q in O.items()}; mv=O['mitral_valve'][0].mean(0); lv=O['heart_left_ventricle'][0]; ap=lv[np.argmax(np.linalg.norm(lv-mv,axis=1))]; ax=(ap-mv)/np.linalg.norm(ap-mv); C0=mv+(ap-mv)*.42
    # frame: w = from base to apex, u,v span the cut
    ref=O['heart_right_ventricle'][0].mean(0)-C0; ref-=ax*(ref@ax); u_=ref/np.linalg.norm(ref); v_=np.cross(ax,u_); toL=lambda X:np.stack([(X-C0)@u_,(X-C0)@v_,(X-C0)@ax],-1)*K
    W=mat('muscle',(.50,.045,.04),.35,.6,.45,1.6,bd=.2,col2=(.62,.16,.10),cs=.55); cutm=mat('cutm',(.44,.035,.035),.35,.6,.8,3.2,bd=.16,col2=(.56,.085,.07),cs=1.6); rvc=mat('rvc',(.48,.055,.05),.35,.6,.8,3.4,bd=.16); atm=mat('atr',(.56,.10,.09),.38,.5,.5,2.2,bd=.15); valv=mat('valve',(.90,.74,.62),.4,.4); gr=mat('great',(.70,.10,.09),.35,.5,.3,3); pv=mat('pulm',(.16,.22,.52),.35,.5,.3,3); cor=mat('cor',(.80,.03,.03),.25,.7); cov=mat('cov',(.10,.14,.42),.3,.6)
    ves=load('v1.4/models/3d-vh-m-blood-vasculature.glb',lambda n:bool(re.search('coronary|circumflex|interventricular|marginal_branch|cardiac|diagonal|ascending_aorta|aortic_arch|pulmonary_(trunk|artery|arter|vein)|vena_cava',n)))
    lo=[];hi=[]    # near part (base side, stays), apex part (slides away)
    def add(n,V,F,m,cm=None):
        if cm is None: z=toL(V)[:,2]; a=[f for f in F if min(z[i] for i in f)<0]; b=[f for f in F if min(z[i] for i in f)>=0]; 
        if cm is None:
            for G,S in((a,lo),(b,hi)):
                if G: S.append([mesh(n,toL(V),G,m),toL(V),0])
            return
        (wa,ca),(wb,cb)=split(V,F,C0,ax)
        for (X,G),(Y,H_),S,sg in((wa,ca,lo,1),(wb,cb,hi,-1)):
            if G: S.append([mesh(n,toL(X),G,m),toL(X),0])
            if H_: Y,H_=dens(Y,H_,.0035); e=toL(Y); S.append([mesh(n+'cap',e,H_,cm,True),e,1])
    add('lv',*O['heart_left_ventricle'],W,cutm); add('sep',*O['interventricular_septum'],W,cutm); add('rv',*O['heart_right_ventricle'],W,rvc)
    for n in('left_cardiac_atrium','right_cardiac_atrium'): add(n,*O[n],atm)
    for n in O:
        if 'valve' in n: add(n,*O[n],valv)
        if 'papillary' in n: add(n,*O[n],W,cutm)
    for n,(V,F) in ves.items(): add(n,V,F,cov if re.search('sinus|cardiac_vein|vein_of|middle_card|small_card|great_card',n) else (pv if re.search('pulmonary_(trunk|art)|cava',n) else (gr if re.search('aort|pulmonary_vein',n) else cor)))
    # radii of the main pumping chamber around the cut, measured from the model
    def polar(n,big):
        V,F=O[n]; pts=[]
        X=toL(V); 
        for f in F:
            q=X[list(f)]; z=q[:,2]
            for i in range(len(f)):
                a,b=q[i-1],q[i]
                if (a[2]<0)!=(b[2]<0): pts.append((a+(b-a)*(a[2]/(a[2]-b[2])))[:2])
        return A3(pts)
    Lp=polar('heart_left_ventricle',1); Sp=polar('interventricular_septum',1); r_=np.hypot(*(Lp-Lp.mean(0)).T); cav=Lp[r_<np.percentile(r_,40)]; cc=(cav.max(0)+cav.min(0))/2
    NB=72; ang=2*np.pi*np.arange(NB)/NB
    def prof(pts,fn):
        d=pts-cc; a=np.arctan2(d[:,1],d[:,0])%(2*np.pi); r=np.hypot(*d.T); R=np.full(NB,np.nan); b=(a/(2*np.pi)*NB).round().astype(int)%NB
        for i in range(NB):
            k=np.minimum(abs(b-i),NB-abs(b-i))<=1
            if k.any(): R[i]=fn(r[k])
        ok=~np.isnan(R); R=np.interp(np.arange(NB),np.concatenate([np.where(ok)[0]-NB,np.where(ok)[0],np.where(ok)[0]+NB]),np.tile(R[ok],3)); return R
    ri=prof(Lp,np.min); ro=np.maximum(prof(np.concatenate([Lp,Sp]),np.max),ri+.5)
    for _ in range(3): ri=(np.roll(ri,1)+2*ri+np.roll(ri,-1))/4; ro=(np.roll(ro,1)+2*ro+np.roll(ro,-1))/4
    print('cavity centre',cc.round(2),'inner',ri.mean().round(2),'outer',ro.mean().round(2),'wall cm',(ro-ri).mean().round(2))
    def field(X,a,b):      # inner wall radius x a, outer wall radius x b; everything else follows smoothly
        d=X[:,:2]-cc; r=np.hypot(d[:,0],d[:,1])+1e-6; th=(np.arctan2(d[:,1],d[:,0])%(2*np.pi))/(2*np.pi)*NB; i=np.floor(th).astype(int)%NB; f=th-np.floor(th); sh=np.interp(X[:,2],[-5,-3,0,4],[.0,.75,1,.55]); sz=np.interp(X[:,2],[-6,-2,0,4,6],[1.0,1.0,1,.62,.4]); R1=(ri[i]*(1-f)+ri[(i+1)%NB]*f)*sz; R2=(ro[i]*(1-f)+ro[(i+1)%NB]*f)*sz
        q=np.where(r<R1,r*a,np.where(r<R2,R1*a+(r-R1)/(R2-R1)*(R2*b-R1*a),r+R2*(b-1)*np.exp(-(r-R2)/2.0))); q=r+(q-r)*sh; Y=X.copy(); Y[:,:2]=cc+d*(q/r)[:,None]; return Y
    light((-9,-8,14),1500,5,(1,.95,.9)); light((10,-4,8),600,5,(.7,.82,1)); light((4,9,5),700,4,(.4,.6,1)); light((-10,2,2),350,5,(1,.75,.65)); BG.inputs['Color'].default_value=(.004,.010,.026,1)
    up=A3([0,0,1.0]); upL=A3([up@u_,up@v_,up@ax])
    def pose(t):
        p=float(wave(t*HR)); g=sm(t,EV['grow'],EV['grow']+1.4); w=sm(t,EV['weak'],T); c=sm(t,EV['cut'],EV['cut']+.75)
        con=(.17*(1-.72*w))*p; a=(1.15-.45*g+.62*w)*(1-con*1.35); b=(1+.055*g+.07*w)*(1-con*.42)
        for S,k in((lo,0),(hi,1)):
            for o,X,cap in S:
                Y=field(X,a,b); 
                if cap: Y[:,2]+=(-1 if not k else 1)*0+.05*np.sin(X[:,0]*3)*np.cos(X[:,1]*2.6)*.3
                if k: Y=Y+A3([0,0,1])*(c*9.0)+A3([-4.0,0,0])*c**2; o.hide_render=c>.985
                setv(o,Y)
        # camera swings from the outside of the heart to face the cut
        e=upL-A3([0,0,1])*upL[2]; e/=np.linalg.norm(e); s0=np.cross(e,(0,0,1)); q=sm(t,EV['cut']-.7,EV['cut']+1.0); az=math.radians(-62+16*t/2-10*q); v0=A3([0,0,1])*.62+e*.30-s0*math.sin(az)*.9; v0/=np.linalg.norm(v0); v1=A3([0,0,1])+e*(.22-.05*t/T)+s0*(.25-.07*t); v1/=np.linalg.norm(v1); v=v0*(1-q)+v1*q; v/=np.linalg.norm(v); tg=A3([1.4,0,-1.2])*(1-q)+A3([.9,0,-.1])*q; r=24.5*(1-q)+(18.0-1.5*sm(t,3,T))*q
        co.location=tg+v*r; f=-v; rr=np.cross(f,upL); rr/=np.linalg.norm(rr); uu=np.cross(rr,f); co.rotation_euler=Matrix(A3([rr,uu,-f]).T.tolist()).to_euler(); cam.lens=50
        i=int(np.argmin((ang-math.radians(200))%(2*np.pi))); rm=(ri[i]*a+ro[i]*b)/2; W_=lambda k,f:(cc[0]+math.cos(ang[k])*(ri[k]*a+(ro[k]*b-ri[k]*a)*f),cc[1]+math.sin(ang[k])*(ri[k]*a+(ro[k]*b-ri[k]*a)*f),0); k=40
        return dict(cav=(*cc,0),wall=W_(k,.5),wi=W_(k,0),wo=W_(k,1),wall2=W_(58,.5),rv=(4.4,0,0))
# =====================================================================================================================
if SHOT=='brain':
    import pickle; K=100.0; c0=A3([0,0,.83]); L=lambda X:(X-c0)*K; Yc=-.019; CF=HERE+'brain_cut.pkl'
    def cls(n):
        if 'posteroventral' in n: return 'gm'
        for k,c in(('ventricle',None),('aqueduct',None),('white_matter','wm'),('callos','wm'),('optic','wm'),('commissure','wm'),('radiation','wm'),('fornix','wm'),('peduncle','wm'),('putamen','put'),('pallidus','gp'),('caudate','put'),('accumb','put'),('thalam','tha'),('claustrum','put'),('pons','st'),('medulla','st'),('midbrain','st'),('cerebell','cb'),('vermis','cb')):
            if k in n: return c
        return 'gm'
    if not os.path.exists(CF):
        B=load('v2.0/models/3d-vh-m-allen-brain.glb'); G={}
        def put_(key,X,F): 
            if len(F): a=G.setdefault(key,[[],[],0]); a[0].append(L(X)); a[1]+=[tuple(i+a[2] for i in f) for f in F]; a[2]+=len(X)
        for n,(V,F) in B.items():
            c=cls(n)
            if c is None: continue
            if V[:,1].min()>=Yc: put_((c,'wall',0),V,F); continue
            if V[:,1].max()<=Yc: put_((c,'wall',1),V,F); continue
            V,F=weld(V,F); (wb,cb),(wf,cf)=split(V,F,A3([0,Yc,0]),A3([0,-1,0])); put_((c,'wall',0),*wb); put_((c,'cap',0),*cb); put_((c,'wall',1),*wf)
        G={k:(np.concatenate(a[0]),a[1]) for k,a in G.items()}; pickle.dump(G,open(CF,'wb'))
    G=pickle.load(open(CF,'rb'))
    srf=mat('surf',(.78,.42,.36),.35,.6,.25,1.8,bd=.15,col2=(.70,.33,.29),cs=.8); cbm=mat('cbm',(.66,.34,.28),.4,.5,.6,3,bd=.15); C=dict(gm=mat('gm',(.60,.33,.29),.4,.5,.25,5,bd=.05),wm=mat('wm',(.90,.76,.62),.4,.5,.3,4,bd=.05),put=mat('put',(.50,.22,.19),.4,.5,.35,6,bd=.05),gp=mat('gp',(.74,.46,.34),.4,.5,.35,6,bd=.05),tha=mat('th',(.62,.36,.32),.4,.5,.3,6,bd=.05),st=mat('st',(.82,.62,.50),.4,.5,.2,3),cb=cbm)
    FRONT=[]
    for (c,k,h),(V,F) in G.items(): o=mesh(f'{c}{k}{h}',V,F,C[c] if k=='cap' else (cbm if c=='cb' else srf),k!='cap'); (FRONT.append(o) if h else None)
    red=mat('artery',(.78,.02,.03),.25,.7,emit=.40,ec=(1,.04,.04)); dead=mat('dead',(.10,.02,.05),.4,.4); clot=mat('clot',(.05,.002,.008),.4,.5,.6,6,bd=.1); hem=mat('hem',(.36,.002,.006),.18,.9,.8,3,bd=.12,emit=.12,ec=(.9,.02,.02)); isc=mat('isch',(.20,.20,.26),.6,.2,.6,3,bd=.1,alpha=.0); rnd=random.Random(5); y0=-2.05
    def tube(pts,r0,r1,m,n=44): t_=Tube('v',n,m,10); c=spline(pts,n); t_.set(c,np.linspace(r0,r1,n)); return t_,c
    LS={}
    for sg in(-1,1):
        X_=lambda P:[(sg*abs(x) if x<=0 else -sg*abs(x),y,z) for x,y,z in P]
        tube(X_([(-.95,-2.7,-2.9),(-.9,-2.5,-2.0),(-.9,-2.3,-1.35)]),.21,.18,red); tube(X_([(-.9,-2.3,-1.35),(-1.5,-2.22,-1.05),(-2.4,-2.2,-1.02),(-3.1,-2.2,-1.2),(-3.8,-2.15,-1.15),(-4.35,-2.1,-.55),(-4.42,-2.08,.1),(-4.2,-2.06,.8),(-4.5,-2.04,1.5)]),.17,.09,red,80); tube(X_([(-.9,-2.3,-1.35),(-.55,-2.6,-1.55),(-.22,-3.0,-1.5)]),.12,.10,red,20)
        for i in range(6):     # deep perforating arteries climbing from the middle cerebral artery
            f=i/5; xe=-1.35-1.35*f; z1=(1.75,1.0,1.45,1.7,1.5,1.1)[i]; P_L=[(-1.25-1.0*f,-2.2,-1.03),(-1.30-1.02*f+rnd.uniform(-.06,.06),y0,-.55),(xe-.12*math.sin(i*2.1),y0+.02,.15),(xe+rnd.uniform(-.08,.08),y0+.03,.75),(xe+.22*rnd.uniform(-.6,1),y0+.05,z1)]; LS[sg,i]=tube(X_(P_L),.062,.024,red,60)
            c=LS[sg,i][1]; tube([c[38],c[38]+A3([rnd.choice((-1,1))*.16,0,.25]),c[38]+A3([rnd.choice((-1,1))*.26,.03,.6])],.028,.013,red,16)
    cC,cB=LS[-1,3][1],LS[1,4][1]; hc_,bc_=cC[22],cB[33]; clo=mesh('clot',A3(ball(14,10,.09)[0])*A3([1,1,1.8])+hc_,ball(14,10)[1],clot); dn=Tube('down',38,dead,10); dn.set(cC[22:],np.linspace(.052,.026,38)*1.12); V,F=ball(48,32,1); V=A3(V); nb=A3([noise.noise(Vector((v*1.6+3).tolist()))*.42+noise.noise(Vector((v*4).tolist()))*.14 for v in V]); bl=mesh('bleed',V,F,hem); isq=mesh('isch',V*A3([.52,.16,.85])*(1+nb[:,None]*.6)+cC[46]+A3([0,.10,.05]),F,isc)
    light((-12,-16,12),1700,6,(1,.95,.91),(0,-1.5,0)); light((12,-12,2),650,6,(.65,.80,1)); light((0,8,12),700,5,(.4,.6,1)); BG.inputs['Color'].default_value=(.004,.010,.026,1)
    def pose(t):
        u=t/T; k=sm(t,EV['clog'],EV['clog']+.3); clo.hide_render=k<.02; dn.o.hide_render=k<.5; P(isc)['Alpha'].default_value=.72*sm(t,EV['clog']+.1,EV['clog']+.8); b=sm(t,EV['burst'],EV['burst']+1.7)**.55; bl.hide_render=b<.01
        setv(bl,bc_+V*(1+nb[:,None])*A3([.72,.42,1.0])*max(b,.001)*(1+.035*wave(t*HR))); P(red)['Emission Strength'].default_value=.12+.26*float(wave(t*HR)); o_=sm(t,.30,1.25)
        for o in FRONT: o.location=(-13*o_**1.5,-7*o_,3*o_); o.rotation_euler=(0,0,-.5*o_); o.hide_render=o_>.985
        q=sm(t,.9,2.15); a0=(A3([-13+4*u,-25,4.5]),A3([0,-1.5,.9])); a1=(A3([-1.4+1.6*u,-14.6+1.6*u,.9]),A3([0,-1.9,.12])); aim(a0[0]+(a1[0]-a0[0])*q,a0[1]+(a1[1]-a0[1])*q,46); return dict(clog=hc_,burst=bc_,put=(-2.4,-1.95,1.1),mca=(-2.4,-2.3,-1.02),lobe=cC[46])
# =====================================================================================================================
if SHOT in('kidney','kidney2'):
    K=100.0; O=load('v1.3/models/VH_M_Kidney_L.glb'); O.update(load('v1.3/models/VH_M_Ureter_L.glb')); ves=load('v1.4/models/3d-vh-m-blood-vasculature.glb',lambda n:bool(re.search('renal_(vein_L|artery)|right_renal',n))); cap=O['kidney_capsule_L'][0]; c0=cap.mean(0); _,_,Vt=np.linalg.svd(cap-c0,full_matrices=False); e1=Vt[0]*np.sign(Vt[0][2]); hil=O['renal_pelvis_L'][0].mean(0)-c0; hil-=e1*(hil@e1); e2=-hil/np.linalg.norm(hil); e3=np.cross(e1,e2)      # long axis, toward the outer curve, thickness
    if e3[1]>0: e3=-e3; 
    L=lambda X:np.stack([(X-c0)@e2,-((X-c0)@e3),(X-c0)@e1],-1)*K; pc=c0+e3*.002
    capm=mat('capsule',(.50,.12,.07),.3,.6,.25,3,bd=.1); cx=mat('cortex',(.66,.24,.14),.4,.5,.7,5,bd=.1,col2=(.56,.15,.09),cs=3.5); colm=mat('column',(.70,.30,.19),.4,.5,.6,5,bd=.1); pyr=mat('pyramid',(.40,.035,.05),.35,.6,.6,5,bd=.1,stretch=(1,1,1),col2=(.58,.13,.12),cs=4); pap=mat('papilla',(.82,.42,.34),.35,.6); pel=mat('pelvis',(.90,.72,.42),.35,.5,.2,4); fatm=mat('sinus',(.92,.72,.34),.5,.4,.8,3,bd=.15); art=mat('ra',(.72,.03,.03),.3,.6); vn=mat('rv',(.14,.20,.52),.3,.6)
    def half(n,V,F,m,cm,off=0):
        (wa,ca),_=split(*weld(V,F),pc+e3*off,e3)
        if wa[1]: mesh(n,L(wa[0]),wa[1],m)
        if ca[1]: q=dens(*ca,.004); mesh(n+'c',L(q[0]),q[1],cm)
    for n,(V,F) in O.items():
        if 'capsule' in n: half(n,V,F,capm,capm) if False else None
        elif 'outer_cortex' in n: half(n,V,F,capm,cx)
        elif 'column' in n: half(n,V,F,colm,colm)
        elif 'pyramid' in n: d=-((V.mean(0)-pc)@e3); half(n,V+e3*(np.clip(d,0,.012)+.0008),F,pyr,pyr,.0008)
        elif 'papilla' in n: half(n,V,F,pap,pap)
        elif 'hilum' in n: pass
        elif 'calyx' in n or 'pelvis' in n or 'ureter' in n: q=weld(V,F); mesh(n,L(q[0]),q[1],pel)
    for n,(V,F) in ves.items():
        if V[:,0].mean()>.0: q=weld(V,F); mesh(n,L(q[0]),q[1],vn if 'vein' in n else art)
    pv=L(O['renal_pelvis_L'][0]).mean(0); ur=L(O['ureter_L'][0]); print('pelvis',pv.round(2),'ureter',ur.min(0).round(1),ur.max(0).round(1),'cap',L(cap).min(0).round(1),L(cap).max(0).round(1))
    zs=np.linspace(ur[:,2].max()-.2,ur[:,2].min()+.4,14); uc=A3([ur[np.abs(ur[:,2]-z)<.5].mean(0) for z in zs]); cal=[L(O[n][0]).mean(0) for n in O if 'papilla' in n]; RB=random.Random(3)
    if SHOT=='kidney2':
        wm=mat('water',(.20,.55,1),.12,.8,emit=.9); sm_=mat('salt',(1,1,1),.4,.4,emit=.9); NP=96; paths=[]
        for i in range(NP): p0=cal[i%len(cal)]; paths.append(spline([p0*1.25-pv*.25+A3([RB.uniform(-.2,.2),-.6,RB.uniform(-.2,.2)]),p0+A3([0,-.7,0]),(p0+pv)/2+A3([0,-.9,0]),pv+A3([RB.uniform(-.2,.2),-.75,0]),uc[1]+A3([RB.uniform(-.1,.1),-.5,0]),uc[4]+A3([0,-.45,0]),uc[8]+A3([0,-.45,0]),uc[12]+A3([0,-.45,0])],60))
        V,F=ball(10,7,.085); BW=Batch('w',V,F,NP,wm); c=.07; cV=[(a*c,b*c,d*c) for a in(-1,1) for b in(-1,1) for d in(-1,1)]; BS=Batch('s',cV,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],NP//2,sm_); ph=A3([RB.random() for _ in range(NP)])
    light((-8,-13,10),1400,5,(1,.95,.9)); light((9,-9,-3),500,5,(.7,.82,1)); light((2,8,9),500,4,(.4,.6,1)); BG.inputs['Color'].default_value=(.004,.012,.03,1)
    def pose(t):
        u=t/T
        if SHOT=='kidney': aim((-3.5+3.0*u,-26+7.5*sm(u),4.5-2*u),(-.8+.9*u,0,0),50)
        else:
            aim((2.5-4.0*u,-27+2.0*u,2.0),(-1.0,0,-1.1),46); f=(ph+t*.42)%1; g=sm(t,.1,1.0)
            X=A3([paths[i][int(f[i]*59)]+(paths[i][min(59,int(f[i]*59)+1)]-paths[i][int(f[i]*59)])*(f[i]*59%1) for i in range(NP)]); k=np.maximum(g*np.minimum(np.minimum(f/.08,(1-f)/.08),1),1e-4); BW.set(np.eye(3)[None]*k[:,None,None],X); BS.set(A3([E(i+t*2,i*2,t)*k[i] for i in range(0,NP,2)]),X[::2]+A3([.16,-.08,.10]))
        return dict(cortex=(2.6,-.3,2.6),pelvis=pv,pyr=L(O['renal_pyramid_L_e'][0]).mean(0),ureter=uc[6])
run(pose)
