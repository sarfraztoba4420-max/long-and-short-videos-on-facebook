# inside the artery wall, very close: cholesterol particles (LDL) slip between the lining cells and collect in a soft fatty pocket. EV: fill0,fill1,k0,k1 how full the pocket is, slip = time the hero particles go through, cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); studio((.20,.030,.030),(.040,.004,.006),.50,(1.1,.8))
SX,SY,NX,NY=19.,9.,190,64; xs=np.linspace(-SX/2,SX/2,NX+1); ys=np.linspace(0,SY,NY+1); X,Y=np.meshgrid(xs,ys)
bump=np.exp(-(X/4.6)**2)*np.exp(-(np.maximum(0,Y)/5.2)**2)
# lining: flat, tile-like cells with a raised nucleus, drawn as a height field from jittered cell centres
CC=[(i*1.75+.87*(j%2)+rnd.uniform(-.18,.18),j*1.02+rnd.uniform(-.12,.12)) for i in range(-6,7) for j in range(-1,10)]; C_=A3([[c[0],c[1]] for c in CC]); d2=((X[...,None]-C_[:,0])/1.55)**2+((Y[...,None]-C_[:,1])/.98)**2; o_=np.sort(d2,axis=2); edge=np.sqrt(o_[...,1])-np.sqrt(o_[...,0]); near=np.sqrt(o_[...,0]); H0=.10*np.clip(edge/.16,0,1)**.5+.16*np.exp(-(near/.20)**2)-.06
lin=mat('lin',(.80,.24,.20),.26,.7,.25,10,bd=.02,col2=(.90,.40,.33),cs=2.2); TOPS=mesh('top',[(0,0,0)]*((NX+1)*(NY+1)),[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX)],lin); nuc=mat('nuc',(.36,.07,.20),.35,.5); NU=Batch('nuc',*ball(14,10,1),len(CC),nuc)
nt=lin.node_tree; at_=nt.nodes.new('ShaderNodeAttribute'); at_.attribute_name='e'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(P(lin)['Base Color'].links[0].from_socket,mx.inputs['A']); mx.inputs['B'].default_value=(.42,.05,.05,1); nt.links.new(at_.outputs['Fac'],mx.inputs['Factor']); nt.links.new(mx.outputs['Result'],P(lin)['Base Color']); a_=TOPS.data.attributes.new('e','FLOAT','POINT'); a_.data.foreach_set('value',np.clip(1-edge/.10,0,1).ravel().astype(np.float32))
# cut face of the wall below the lining: intima, then the elastic sheet, then muscle
def strip(n,m,ny=10): return mesh(n,[(0,0,0)]*((NX+1)*ny),[(j*(NX+1)+i,(j+1)*(NX+1)+i,(j+1)*(NX+1)+i+1,j*(NX+1)+i+1) for j in range(ny-1) for i in range(NX)],m)
intm=mat('int',(.90,.52,.42),.42,.4,.5,7,bd=.04,col2=(.96,.66,.54),cs=2.4,stretch=(1,1,3)); musm=mat('mus',(.52,.07,.07),.45,.35,.8,4,bd=.06,col2=(.70,.16,.13),cs=3.2,stretch=(.5,1,4)); elm=mat('ela',(.99,.90,.55),.3,.5,emit=.12,ec=(1,.85,.4)); FI=strip('int',intm); FM=strip('mus',musm); EL=Tube('el',NX+1,elm,8)
colm=mat('col',(.98,.86,.78),.5,.2); CO=[]
for k in range(34): q=Tube('co',40,colm,5); x0=rnd.uniform(-8.5,8.5); ph=rnd.uniform(0,6.3); CO.append((q,x0,rnd.uniform(1.6,3.6),rnd.uniform(.12,.9),ph,rnd.uniform(.016,.034)))
# fatty pocket: soft lipid droplets, foam cells (white cells stuffed with fat)
ND=210; fat=mat('fat',(1,.73,.17),.20,.8,.2,8,bd=.01,emit=.12,ec=(1,.66,.08)); DR=Batch('fat',*ball(16,11,1),ND,fat); dx=np.clip(rg.normal(0,1.75,ND),-4.2,4.2); df=rg.uniform(.08,.95,ND); dr=rg.uniform(.10,.30,ND); od=np.argsort(np.argsort(np.abs(dx)/4.2*.6+rg.random(ND)*.4))/ND; dy=rg.uniform(-.22,.10,ND)
NFm=9; fo=mat('foam',(1,.86,.62),.35,.6,alpha=.42); fn_=mat('fn',(.40,.14,.36),.35,.5); FO=Batch('foam',*ball(24,16,1),NFm,fo); FN=Batch('fn',*ball(14,10,1),NFm,fn_); fx=np.linspace(-3.1,3.1,NFm)+rg.uniform(-.2,.2,NFm); ff=rg.uniform(.35,.75,NFm)
# LDL: a yellow ball with a thin protein ribbon; red cells and LDL in the stream above
NL=70; lm=mat('ldl',(1,.62,.05),.22,.9,.5,22,bd=.01,emit=.34,ec=(1,.55,.03)); LD=Batch('ldl',*ball(20,14,.17),NL,lm); rb_=mat('rib',(.30,.62,1),.3,.6,emit=.35,ec=(.2,.5,1)); a=np.linspace(0,2*np.pi,60); path=np.stack([.18*np.cos(a)*np.cos(.6*np.sin(2*a)),.18*np.sin(a)*np.cos(.6*np.sin(2*a)),.18*np.sin(.6*np.sin(2*a))],1); tv,tf=[],[]
for i in range(60):
    d=path[(i+1)%60]-path[i-1]; d/=np.linalg.norm(d); u=path[i]/np.linalg.norm(path[i]); v=np.cross(d,u)
    for j in range(5): b=2*np.pi*j/5; tv.append(tuple(path[i]+.021*(math.cos(b)*u+math.sin(b)*v)))
tf=[(i*5+j,i*5+(j+1)%5,((i+1)%60)*5+(j+1)%5,((i+1)%60)*5+j) for i in range(60) for j in range(5)]; RB=Batch('rib',tv,tf,NL,rb_); NR=46; RC=Batch('rbc',*disc(30,14,.95),NR,rbc); rx,ry,rz=rg.random(NR),rg.uniform(.2,6.5,NR),rg.uniform(1.7,4.6,NR); re_=rg.uniform(0,6.28,(NR,3)); lx,ly,lz=rg.random(NL),rg.uniform(-.1,4.6,NL),rg.uniform(.42,3.0,NL); lp=rg.uniform(0,6.28,(NL,3)); HERO=np.arange(NL)<EV.get('heroes',11)
gx=[]      # gaps between two neighbouring lining cells along the front edge
row=edge[1]; 
for i in range(2,NX-2):
    if row[i]<row[i-1] and row[i]<=row[i+1] and row[i]<.12: gx.append(xs[i])
gx=[g for g in gx if abs(g)<4.4]; hg=A3([gx[i%len(gx)] for i in range(NL)]); hs=A3([(i*.37)%1 for i in range(NL)])
light((-5,-9,9),950,3.2,(1,.93,.86),(0,1,0)); light((8,-7,4),420,4,(1,.72,.62),(0,1,0)); light((3,9,8),900,4,(.60,.70,1),(0,3,1)); light((0,-9,-2),260,4,(1,.86,.70),(0,0,-1)); sc.cycles.max_bounces=3; cam.dof.use_dof=True; cam.dof.aperture_fstop=.55
def pose(t):
    g=EV.get('fill0',.3)+(EV.get('fill1',.9)-EV.get('fill0',.3))*sm(t,EV.get('k0',0),EV.get('k1',T)); pu=.03*wave(t*1.2); up=1.05*g; dn=.55*g; Z=H0+bump*up+pu; setv(TOPS,np.stack([X,Y,Z],-1).reshape(-1,3)); zt=Z[0]; b0=bump[0]; zb=-1.15-b0*dn+pu; q=np.linspace(0,1,10)[:,None]
    setv(FI,np.stack([np.repeat(xs[None],10,0),-.05*np.sin(np.pi*q)*np.ones(NX+1),zt*(1-q)+zb*q],-1).reshape(-1,3)); setv(FM,np.stack([np.repeat(xs[None],10,0),-.08*np.sin(np.pi*q)*np.ones(NX+1),zb*(1-q)+(-4.6)*q],-1).reshape(-1,3)); EL.set(np.stack([xs,np.full(NX+1,-.06),zb+.05*np.sin(xs*5)],1),.060)
    NU.set(np.repeat(np.diag([.30,.20,.085])[None],len(CC),0),np.stack([C_[:,0],C_[:,1],np.interp(C_[:,0],xs,bump[0])*np.exp(-(np.maximum(0,C_[:,1])/5.2)**2)*up+.13+pu],1))
    top=lambda x:np.interp(x,xs,Z[0]-H0[0]); bot=lambda x:np.interp(x,xs,zb)
    for o,x0,ln,f,ph,r_ in CO: x=np.linspace(x0-ln/2,x0+ln/2,40); z0,z1=bot(x),top(x); o.set(np.stack([x,np.full(40,-.055),z0+(z1-z0)*(f+.05*np.sin(x*2.2+ph))],1),r_)
    s=dr*np.clip((g*1.12-od)/.14,0,1)*(1+.04*np.sin(t*3+od*20)); z=bot(dx)+.22+(top(dx)-bot(dx)-.44)*df; DR.set(np.eye(3)[None]*np.maximum(1e-4,s)[:,None,None],np.stack([dx,dy,z],1)); kf=np.clip((g-.25-np.arange(NFm)%3*.12)/.2,0,1); z=bot(fx)+.35+(top(fx)-bot(fx)-.7)*ff; Xf=np.stack([fx,np.full(NFm,-.10),z+.03*np.sin(t*2+fx)],1); FO.set(np.eye(3)[None]*np.maximum(1e-4,.42*kf)[:,None,None]*np.array([1.15,.7,.9])[None,:,None],Xf); FN.set(np.eye(3)[None]*np.maximum(1e-4,.13*kf)[:,None,None],Xf+A3([.12,-.24,.08]))
    x=(rx+t*.16)%1*26-13; RC.set(A3([E(e[0]+t*.8,e[1]+t*.5,e[2]) for e in re_]),np.stack([x,ry,rz+np.interp(x,xs,bump[0])*up*.5],1))
    x=(lx+t*.13)%1*22-11; P1=np.stack([x,ly,lz+np.interp(x,xs,bump[0])*up*np.exp(-(np.maximum(0,ly)/5.2)**2)+.06*np.sin(t*3+lx*30)],1); sz=np.ones(NL)
    sl=EV.get('slip',0)+hs*EV.get('spread',2.2); k=np.clip((t-sl)/.95,-1.2,1.6); ent=np.interp(k,[-1.2,0,.55,1.6],[1.35,.36,-.12,-.62]); xg=hg-np.interp(k,[-1.2,0,.4,1.6],[2.2,.0,.0,-.25]); h=HERO[:,None]; P2=np.stack([xg,np.full(NL,-.07),top(xg)+ent+.05*np.sin(t*4+hs*9)*(k<0)],1); P1=np.where(h,P2,P1); s2=np.where(HERO,1.0*np.clip((k+1.2)/.2,0,1)*(1-np.clip((k-1.3)/.3,0,1)),1.); sq=np.where(HERO,np.exp(-((k-.25)/.18)**2),0); R=A3([E(q_[0]+t*.9,q_[1]+t*.7,q_[2]) for q_ in lp])*np.maximum(1e-4,s2)[:,None,None]; R=R*np.stack([1-.35*sq,np.ones(NL),1+.35*sq],1)[:,:,None]; LD.set(R,P1); RB.set(R,P1)
    w=EV.get('hot'); emi(fat,None,.12+(.45*sm(t,w-.1,w+.3)*(.8+.2*math.sin(t*5)) if w is not None else 0))
    keys([(a,b_,c_,d,tuple(g_),h_) for a,b_,c_,d,g_,h_ in EV['cam']],t); cam.dof.focus_distance=float(np.linalg.norm(A3(co.location)-A3([0,0,.0]))); vis=np.where(HERO&(k>-.8)&(k<.3),0,99); j=int(np.argmin(vis+np.abs(P1[:,0]))); return dict(pocket=(0,-.1,float((top(0)+bot(0))/2)),lin=(2.6,.2,float(top(2.6))+.1),mus=(-3.5,-.1,-2.2),ldl=tuple(P1[j]))
run(pose)
