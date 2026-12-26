# brain cut front to back at the middle; its outer layer (the cortex) lights up and grows thicker (enlarged so it can be seen). cm. EV: open, lay, grow, fast, cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); import pickle,cv2
G=pickle.load(open(BPD+'brain_cut.pkl','rb')); PX=130; X0,Z0,WX,WZ=-7.6,-8.2,15.2,16.4; W_,H_=int(WX*PX),int(WZ*PX); TX=LNG+'tex/'; os.makedirs(TX,exist_ok=True); fc,fd=TX+'ctx_c.png',TX+'ctx_d.png'
if not (os.path.exists(fc) and os.path.exists(fd)):
    M={}
    for (c,k,h),(V,F) in G.items():
        if k!='cap': continue
        m=M.setdefault(c,np.zeros((H_,W_),np.uint8)); q=np.stack([(V[:,0]-X0)*PX,(Z0+WZ-V[:,2])*PX],1)
        for f in F: cv2.fillPoly(m,[np.round(q[list(f)]*16).astype(np.int32)],255,cv2.LINE_8,4)
    for c in M: M[c]=cv2.morphologyEx(M[c],cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    col=dict(gm=(.60,.34,.31),wm=(.93,.82,.70),put=(.55,.27,.24),gp=(.78,.54,.43),tha=(.64,.40,.36),st=(.84,.66,.55),cb=(.62,.34,.30)); im=np.zeros((H_,W_,3),np.float32); cov=np.zeros((H_,W_),np.float32)
    ns=cv2.resize(np.random.default_rng(1).random((H_//5,W_//5)).astype(np.float32),(W_,H_),interpolation=cv2.INTER_CUBIC); ns=cv2.GaussianBlur(ns,(0,0),4); ns=(ns-ns.mean())/ns.std()
    for c in('wm','st','cb','gp','tha','put','gm'):
        if c in M: a=cv2.GaussianBlur((M[c]>0).astype(np.float32),(0,0),1.6)[...,None]; im=im*(1-a)+np.float32(col[c])*a; cov=np.maximum(cov,a[...,0])
    im*=(1+.035*ns[...,None]); gm=(M['gm']>0).astype(np.uint8); n_,lb,st_,_=cv2.connectedComponentsWithStats(gm); big=np.isin(lb,[i for i in range(1,n_) if st_[i,4]>.35*st_[1:,4].max()]).astype(np.uint8); wm=(M['wm']>0).astype(np.uint8); d=cv2.distanceTransform(1-big,cv2.DIST_L2,5)/PX; d2=cv2.distanceTransform(big,cv2.DIST_L2,5)/PX
    ed=cv2.dilate(big,np.ones((3,3),np.uint8))-big; dd=np.zeros((H_,W_,3),np.float32); dd[...,0]=cv2.GaussianBlur(big.astype(np.float32),(0,0),1.4); dd[...,1]=np.clip(d/.60,0,1); dd[...,2]=cv2.GaussianBlur(wm.astype(np.float32),(0,0),1.4)
    p=os.getpid(); cv2.imwrite(fc+f'.{p}.png',(np.clip(im[...,::-1],0,1)*255).astype(np.uint8)); cv2.imwrite(fd+f'.{p}.png',(np.clip(dd[...,::-1],0,1)*65535).astype(np.uint16)); os.replace(fc+f'.{p}.png',fc); os.replace(fd+f'.{p}.png',fd); print('comps',n_-1,'kept',int(big.sum()/PX**2*10)/10,'cm2')
cut=mat('cut',(1,1,1),.36,.55,.10,5,bd=.03); nt=cut.node_tree; N_=nt.nodes; Lk=nt.links.new; tc=N_.new('ShaderNodeNewGeometry'); sp=N_.new('ShaderNodeSeparateXYZ'); cb_=N_.new('ShaderNodeCombineXYZ'); Lk(tc.outputs['Position'],sp.inputs[0])
def mth(op,a,b=None,c=None):
    n=N_.new('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: Lk(v,n.inputs[i])
    return n
Lk(mth('DIVIDE',mth('SUBTRACT',sp.outputs['X'],X0).outputs[0],WX).outputs[0],cb_.inputs['X']); Lk(mth('DIVIDE',mth('SUBTRACT',sp.outputs['Z'],Z0).outputs[0],WZ).outputs[0],cb_.inputs['Y'])
def im_(q,nc=False):
    t=N_.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(q); t.extension='EXTEND'; Lk(cb_.outputs[0],t.inputs[0])
    if nc: t.image.colorspace_settings.name='Non-Color'
    return t
tC,tD=im_(fc),im_(fd,True); sD=N_.new('ShaderNodeSeparateColor'); Lk(tD.outputs['Color'],sD.inputs[0]); TH=mth('MULTIPLY',1.,1.); TH.inputs[0].default_value=0.; TH.inputs[1].default_value=1.      # thickness that is added, in units of .60 cm
new=mth('MULTIPLY',mth('SUBTRACT',1.,N_.new('ShaderNodeMath').outputs[0]).outputs[0],1.); mr=N_.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; Lk(sD.outputs['Green'],mr.inputs['Value']); hi=mth('ADD',TH.outputs[0],.012); lo=mth('SUBTRACT',TH.outputs[0],.012); Lk(lo.outputs[0],mr.inputs['From Min']); Lk(hi.outputs[0],mr.inputs['From Max']); mr.inputs['To Min'].default_value=1; mr.inputs['To Max'].default_value=0; NEW=mth('MULTIPLY',mr.outputs['Result'],sD.outputs['Blue'])
NEW2=mth('MULTIPLY',NEW.outputs[0],mth('GREATER_THAN',TH.outputs[0],.002).outputs[0]); LAY=mth('MULTIPLY',sD.outputs['Red'],0.); GN=mth('MULTIPLY',NEW2.outputs[0],0.)
mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; Lk(tC.outputs['Color'],mx.inputs['A']); mx.inputs['B'].default_value=(1,.62,.16,1); Lk(mth('MULTIPLY',NEW2.outputs[0],.85).outputs[0],mx.inputs['Factor']); mx2=N_.new('ShaderNodeMix'); mx2.data_type='RGBA'; Lk(mx.outputs['Result'],mx2.inputs['A']); mx2.inputs['B'].default_value=(1,.36,.12,1); Lk(LAY.outputs[0],mx2.inputs['Factor']); Lk(mx2.outputs['Result'],P(cut)['Base Color'])
P(cut)['Emission Color'].default_value=(1,.50,.10,1); Lk(mth('ADD',mth('MULTIPLY',LAY.outputs[0],.75).outputs[0],GN.outputs[0]).outputs[0],P(cut)['Emission Strength'])
srf=mat('surf',(.80,.45,.40),.32,.65,.22,1.8,bd=.12,col2=(.72,.36,.32),cs=.8); cbm=mat('cbm',(.68,.37,.31),.4,.5,.6,3,bd=.15); FRONT=[]
for (c,k,h),(V,F) in G.items():
    o=mesh(f'{c}{k}{h}',V,F,cut if k=='cap' else (cbm if c=='cb' else srf),k!='cap'); (FRONT.append(o) if h else None)
studio((.040,.085,.150),(.004,.012,.030),.52,(1.0,1.1)); light((-12,-16,14),2100,6,(1,.95,.90),(0,-1.5,0)); light((13,-12,3),850,6,(.62,.80,1),(0,-1.5,0)); light((-4,9,12),1000,5,(.40,.64,1),(0,0,2)); GL_=light((0,-9,2),0,6,(1,.55,.15),(0,-1,0)); sc.cycles.max_bounces=3
def pose(t):
    o_=sm(t,EV['open'],EV['open']+1.05); w_=.10*math.sin(t*1.1)
    for o in FRONT: o.location=(-15*o_**1.4,-8*o_,3*o_); o.rotation_euler=(0,0,-.55*o_); o.hide_render=o_>.985
    ly=sm(t,EV['lay']-.1,EV['lay']+.35); g=sm(t,EV['grow']-.15,EV['grow']+1.3); fs=max(0,1-abs(t-EV['fast']-.25)/.55); TH.inputs[0].default_value=.46*g+.22*sm(t,EV['fast']-.1,EV['fast']+1.2); pl=.5+.5*math.sin(t*4.2); LAY.inputs[1].default_value=ly*(.55-.30*g)*(.75+.25*pl); GN.inputs[1].default_value=(.55+.30*pl+.9*fs)*g; GL_.data.energy=220*ly*(.7+.3*pl)+500*fs
    keys([(a,b_,c_,d,tuple(g_),h_) for a,b_,c_,d,g_,h_ in EV['cam']],t); return dict(top=(0,-1.9,6.7),left=(-6.2,-1.9,1.5),right=(6.2,-1.9,1.5),mid=(0,-1.9,0))
run(pose)
