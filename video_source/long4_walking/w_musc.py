# inside a leg muscle: striped muscle fibres, and a small artery that opens and sends more blood into the capillaries. EV: open
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(12)
def stripes(name,c1,c2,scale,alpha=1):      # striated fibre: light and dark bands across, fine lines along
    m=mat(name,c1,.45,.35,.5,9,bd=.03,stretch=(.12,2.2,2.2),alpha=alpha); nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); w_=nt.nodes.new('ShaderNodeTexWave'); w_.bands_direction='X'; w_.inputs['Scale'].default_value=scale; w_.inputs['Distortion'].default_value=.6; w_.inputs['Detail'].default_value=1.0; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.30; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); mp=nt.nodes.new('ShaderNodeMapping'); mp.name='slide'; nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],w_.inputs['Vector']); nt.links.new(w_.outputs['Color'],r.inputs['Fac']); nt.links.new(r.outputs['Color'],P(m)['Base Color']); return m
FM=stripes('fibre',(.44,.055,.045),(.70,.16,.12),1.15); NUC=mat('nuc',(.30,.05,.16),.5,.3)
# fibres run left to right (x); polygonal packing, slightly wavy
FB=[]; R0=1.02
for j,(y,zs) in enumerate(((2.3,(-3.0,-.95,1.1,3.15)),(4.1,(-4.0,-2.0,.05,2.1,4.1)),(.75,(-2.75,2.85)),(5.9,(-3,-1,1,3)))):
    for i,z in enumerate(zs): o=Tube('fib',60,FM,26); FB.append((o,y,z,rnd.uniform(0,6.3),R0*rnd.uniform(.93,1.07)))
NB_=Batch('nuclei',*ball(12,8,1),46,NUC); nq=[(rnd.randrange(len(FB)),rnd.uniform(-9,9),rnd.uniform(2.6,5.2)) for _ in range(46)]
def fib(i,x,t): _,y,z,p,r=FB[i]; return np.stack([x,y+.16*np.sin(x*.35+p),z+.14*np.sin(x*.28+p*1.7)],-1)
# the small artery and its branches
wallm=mat('wall',(.80,.22,.20),.35,.6,.3,7,bd=.04,alpha=.34); ringm=mat('ring',(.62,.10,.10),.45,.4,.4,12,bd=.03); capm=mat('cap',(.92,.42,.38),.35,.5,alpha=.30)
A_=spline(A3([(-12,-.9,2.4),(-8,-.8,1.3),(-4,-.75,.55),(0,-.7,.15),(4,-.72,-.25),(8,-.8,-.95),(12,-.9,-2.0)]),150); sA=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(A_,axis=0),axis=1))]); AT=Tube('art',150,wallm,28)
nR=46; rv,rf=[],[]      # smooth muscle rings: spiral-wrapped spindle cells around the outside
for a in range(26):
    for b in range(8): th=2*math.pi*a/26; ph=2*math.pi*b/8; w_=.055*(1+.5*math.sin(th*.5)); rv.append(((1+w_*math.cos(ph))*math.cos(th),(1+w_*math.cos(ph))*math.sin(th),.085*math.sin(ph)))
for a in range(26):
    for b in range(8): rf.append((a*8+b,((a+1)%26)*8+b,((a+1)%26)*8+(b+1)%8,a*8+(b+1)%8))
RG=Batch('rings',rv,rf,nR,ringm)
CP=[]
for x0,sg,z1,z2,y1 in((-7.2,1,3.0,2.1,1.15),(-3.4,-1,-1.9,-1.95,1.2),(.4,1,2.05,2.1,1.2),(3.6,-1,-2.1,-1.95,1.2),(6.6,1,1.4,2.1,1.2)):
    k=int(np.argmin(np.abs(A_[:,0]-x0))); p=A_[k]; C=spline(A3([p,p+A3([.5,.1,sg*.75]),p+A3([1.5,.7,sg*1.35]),(x0+3.2,y1,z1),(x0+6.5,y1+.05,z2),(x0+11,y1+.1,z2+.1)]),110); o=Tube('cap',110,capm,14); CP.append((o,C,k,np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))])))
NR=210; BR=Batch('cells',*disc(22,9,.30),NR,rbc); q0=A3([rnd.random() for _ in range(NR)]); qr=A3([rnd.random()**.5 for _ in range(NR)]); qa=A3([rnd.uniform(0,6.3) for _ in range(NR)]); qk=A3([rnd.random() for _ in range(NR)]); qx=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NR)])
NCAP=34; CB=[Batch('cc',*disc(18,8,.26),NCAP,rbc) for _ in CP]
light((-6,-9,7),1000,4,(1,.95,.9)); light((8,-7,-3),380,5,(1,.75,.65)); light((2,-3,9),420,5,(.55,.72,1)); BG.inputs['Color'].default_value=(.030,.005,.008,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.6
if 'sugar' in EV:      # glucose: rides with the blood, leaves the capillaries and goes into the fibres
    gold=mat('glu',(1,.70,.12),.28,.7,emit=.75,ec=(1,.55,.05)); gv_=[];gf_=[]; ta=np.linspace(0,2*math.pi,7)[:-1]
    for x_,y_,z_,r_ in [(.17*math.cos(a),.17*math.sin(a),.02*(-1)**i,.080) for i,a in enumerate(ta)]+[(.30*math.cos(a),.30*math.sin(a),.03*(-1)**i,.058) for i,a in enumerate(ta[1:])]: v_,f_=ball(8,6,r_); k_=len(gv_); gv_+=[(a+x_,b+y_,c+z_) for a,b,c in v_]; gf_+=[tuple(q+k_ for q in g) for g in f_]
    NGL=170; GLU=Batch('glu',gv_,gf_,NGL,gold); gj=A3([[rnd.random() for _ in range(6)] for _ in range(NGL)]); NEAR=[[(2.3,1.1),(2.3,3.15),(.75,2.85)],[(2.3,-.95),(2.3,-3.0),(.75,-2.75)],[(2.3,1.1),(2.3,3.15),(.75,2.85)],[(2.3,-.95),(2.3,-3.0),(.75,-2.75)],[(2.3,1.1),(2.3,3.15),(.75,2.85)]]
def frame(C):
    d=np.gradient(C,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; u=np.cross(d,(0,0,1.)); u/=np.linalg.norm(u,axis=1)[:,None]; return d,u,np.cross(d,u)
AD,AU,AV=frame(A_); O_=EV['open']; op=lambda t:sm(t,O_-.15,O_+.9)
def flow(t,a,b):      # distance travelled when the speed rises from a to b as the artery opens
    n=max(1,int(t*48)); return sum((a+(b-a)*op(i/48))*(.65+.7*float(wave(i/48*1.5))) for i in range(n))/48
def pose(t):
    u=t/T; k=op(t); w_=float(wave(t*1.5)); con=.5+.5*math.sin(t*6.4); x=np.linspace(-13,13,60); FM.node_tree.nodes['slide'].inputs['Scale'].default_value=(1+.06*con,1,1)
    for i,(o,y,z,p,r) in enumerate(FB): C=fib(i,x,t); C[:,1]+=.10*k; o.set(C,r*(1+.05*con*np.exp(-(x/9)**2)))
    NB_.set(np.tile(np.diag([.30,.13,.09]),(46,1,1)),A3([fib(i,A3([xx]),t)[0]+FB[i][4]*1.0*A3([0,math.cos(a),math.sin(a)]) for i,xx,a in nq]))
    r=.50*(1+.62*k)*(1+.05*w_); taper=np.interp(A_[:,0],[-12,12],[1.08,.92]); AT.set(A_,r*taper)
    j=np.linspace(3,146,nR).astype(int); M=np.stack([AU[j],AV[j],AD[j]],-1)*(r*taper[j]*1.03)[:,None,None]; M[:,:,2]*=1.0/ (r*taper[j]*1.03)[:,None]*.95; RG.set(M,A_[j])
    D=flow(t,2.2,7.5); s=(q0*sA[-1]+D*(1.2-.4*qr))%sA[-1]; idx=np.clip((s/sA[-1]*149).astype(int),0,149); vis=np.clip((.42+.58*k-qk)/.08,0,1); rr=qr*np.maximum(.02,r*taper[idx]-.30); L=np.stack([np.interp(s,sA,A_[:,c]) for c in range(3)],-1)+AU[idx]*(rr*np.cos(qa))[:,None]+AV[idx]*(rr*np.sin(qa))[:,None]; BR.set(A3([E(qx[i,0]+D*.5,qx[i,1]+t*.8,qx[i,2])*max(1e-4,vis[i])*.92 for i in range(NR)]),L)
    for n,((o,C,k0,S_),b) in enumerate(zip(CP,CB)):
        rc=np.concatenate([np.linspace(.32,.20,30),np.full(80,.20)])*(1+.45*k); o.set(C,rc); dd=flow(t,1.0,4.6); s=(np.arange(NCAP)/NCAP*S_[-1]+dd+n*.37)%S_[-1]; vis=((np.arange(NCAP)*7)%NCAP)/NCAP<(.30+.70*k); d,_,_=frame(C); L=np.stack([np.interp(s,S_,C[:,c]) for c in range(3)],-1); ii=np.clip((s/S_[-1]*109).astype(int),0,109); RR=[]
        for m in range(NCAP): z=Vector(d[ii[m]].tolist()).to_track_quat('X','Z').to_matrix(); RR.append(np.array(z)@E(0,.5+.3*math.sin(m),0)*(.78*vis[m]+1e-4))
        b.set(A3(RR),L)
    if 'sugar' in EV:
        G=[];K_=[]; ga=sm(t,EV['sugar']-.3,EV['sugar']+.8)
        for m in range(NGL):
            n=m%5; o,C,k0,S_=CP[n]; f=(t*(.30+.10*gj[m,0])+gj[m,1])%1; s1=(.34+.56*gj[m,2])*S_[-1]; th_=6.283*gj[m,3]; q_=min(1,f/.55); s_=s1*q_; c_=A3([np.interp(s_,S_,C[:,a]) for a in range(3)])+.10*A3([0,math.cos(th_),math.sin(th_)]); kk=.92
            if f>.55: e_=(f-.55)/.45; yz=NEAR[n][int(gj[m,4]*3)%3]; tg=A3([c_[0]+.8+.9*gj[m,5],yz[0],yz[1]]); d_=tg-c_; c_=c_+d_*sm(e_)*.80+A3([0,-.25*math.sin(math.pi*e_),0]); kk=.92*(1-sm(e_,.72,1.))+.40*math.sin(math.pi*min(1,e_*1.3))*(e_<.77)
            G.append(c_); K_.append(max(1e-4,kk*(1 if gj[m,0]<ga else 0)))
        GLU.set(A3([E(gj[m,1]*6+t*.9,gj[m,2]*6+t*.7,gj[m,3]*6)*K_[m] for m in range(NGL)]),A3(G)); k=k+.0
    P(FM)['Emission Color'].default_value=(1,.15,.05,1); P(FM)['Emission Strength'].default_value=.05*k*(1+con)*(1 if 'sugar' not in EV else 1+1.4*sm(t,EV['sugar'],EV['sugar']+1.5))
    e=sm(u); aim((-3.6+5.4*u,-15.5+4.4*e,1.6-1.2*u),(-1.4+2.4*u,.2,.25-.15*u),50); i=62; return dict(art=tuple(A_[i]+A3([0,-r,0])),fib=(1.5,1.2,2.6),cap=tuple(CP[1][1][60]),c30=tuple(CP[1][1][30]),c36=tuple(CP[1][1][36]),c42=tuple(CP[1][1][42]),c48=tuple(CP[1][1][48]),c54=tuple(CP[1][1][54]),fib2=(3,.0,-3.1))
if __name__=='__main__': run(pose)
