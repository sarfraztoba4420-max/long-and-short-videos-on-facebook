# elastic sheets in the artery wall: springy and golden, then they fray, and stiff collagen takes over. EV: fray, stiff (times), cam
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); studio((.115,.030,.040),(.022,.004,.008),.50,(1.1,.8)); FY,SF=EV.get('fray',99),EV.get('stiff',99)
elm=mat('ela',(1,.74,.22),.26,.8,.15,14,bd=.02,emit=.24,ec=(1,.62,.10)); com=mat('col',(.80,.80,.84),.55,.25,.6,12,bd=.03,col2=(.93,.90,.86),cs=5,stretch=(.2,1,1)); smc=mat('smc',(.60,.10,.12),.42,.4,.5,8,bd=.03,col2=(.74,.20,.18),cs=3); nu=mat('nu',(.30,.06,.20),.4,.5)
NLA,ROW=6,3; XL=10.5; n=210; x=np.linspace(-XL,XL,n); zz=lambda i:(i-(NLA-1)/2)*1.30; TB=[]
for i in range(NLA):
    for j in range(ROW): ph=rnd.uniform(0,6.3); nb=rnd.randint(3,5); br=sorted(rnd.uniform(-8.5,8.5) for _ in range(nb)); TB.append((Tube('el',n,elm,10),i,j,ph,br,[rnd.random() for _ in br],[rnd.choice([-1,1]) for _ in br]))
XR=[]
for k in range(46): i=rnd.randint(0,NLA-2); XR.append((Tube('xr',14,elm,6),i,rnd.uniform(-8,8),rnd.uniform(-1,1),rnd.uniform(-.2,1.6),rnd.random()))
NM_=50; mx_=A3([rnd.uniform(-9.5,9.5) for _ in range(NM_)]); mi_=A3([rnd.randint(0,NLA-2) for _ in range(NM_)]); my_=A3([rnd.uniform(.1,2.6) for _ in range(NM_)]); mc=Batch('smc',*ball(26,14,1),NM_,smc); mn=Batch('smn',*ball(14,10,1),NM_,nu)
NCo=52; CO=[(Tube('co',60,com,9),rnd.uniform(-4.1,4.1),rnd.uniform(-1.0,1.3),rnd.uniform(0,6.3),rnd.uniform(.075,.17),k/NCo) for k in range(NCo)]
light((-6,-9,8),1050,3.5,(1,.93,.84)); light((8,-7,-3),380,4,(1,.70,.62)); light((3,8,7),900,4,(.55,.66,1)); light((0,-9,0),130,3,(1,.88,.76)); sc.cycles.max_bounces=3; cam.dof.use_dof=True; cam.dof.aperture_fstop=.9
def pose(t):
    f=sm(t,FY-.05,FY+1.3); c=sm(t,SF-.1,SF+1.5); sp=(1-.80*c)*(1-.35*f); u=(t*72/60)%1; b=(sm(u,0,.30)*(1-sm(u,.34,.98)))*sp; st=1+.055*b; am=(.34*(1-.62*b)*(1-.55*c)+.03); sq=1-.05*b
    for o,i,j,ph,br,rk,sg in TB:
        z=zz(i)*sq+am*np.sin(x*1.55+ph)+.05*np.sin(x*4.1+ph*2); y=j*1.15+.10*np.cos(x*1.3+ph); r=np.full(n,.125*(1-.30*f))
        for b0,q,s in zip(br,rk,sg): k=float(np.clip((f*1.35-q*.35),0,1)); w=.10+1.05*k; d=np.abs(x-b0); r*=1-k*np.exp(-(d/w)**4)*.9999; z=z+s*k*.42*np.exp(-((d-w)/.42)**2)*np.sign(x-b0); y=y-k*.35*np.exp(-((d-w)/.5)**2)
        o.set(np.stack([x*st,y,z],1),np.maximum(r,1e-4))
    for o,i,x0,dx,y0,q in XR: k=1-np.clip(f*1.6-q*.5,0,1); s=np.linspace(0,1,14); o.set(np.stack([(x0+dx*s)*st,np.full(14,y0)+.15*np.sin(np.pi*s),(zz(i)+1.30*s)*sq+am*np.sin((x0+dx*s)*1.55)*(1-s)],1),np.maximum(1e-4,.045*k*np.ones(14)))
    X=np.stack([mx_*st,my_,(mi_-(NLA-1)/2+.5)*1.30*sq+.06*np.sin(mx_*2+t)],1); mc.set(np.repeat(np.diag([.95,.26,.24*(1-.25*c)])[None],NM_,0),X); mn.set(np.repeat(np.diag([.24,.10,.10])[None],NM_,0),X+A3([0,-.20,.05]))
    for o,z0,y0,ph,r0,q in CO: k=float(np.clip(c*1.4-q*.4,0,1)); xx=np.linspace(-XL,XL,60); o.set(np.stack([xx*(1+.01*b),y0+.06*np.sin(xx*.9+ph),z0+.10*np.sin(xx*.55+ph)*(1+.4*(1-k))],1),np.maximum(1e-4,r0*k*np.ones(60))); o.o.hide_render=k<.01
    emi(elm,None,.24+.25*b-.16*f); base(elm,mixc((1,.74,.22),(.70,.46,.20),f)); keys([(a,b_,c_,d,tuple(g_),h) for a,b_,c_,d,g_,h in EV['cam']],t); cam.dof.focus_distance=float(np.linalg.norm(A3(co.location)-A3([0,.1,0]))); return dict(el=(1.6,-.2,zz(3)),br=(TB[0][4][1],-.2,zz(0)),col=(-2.5,-1.0,.6))
run(pose)
