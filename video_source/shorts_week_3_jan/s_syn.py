# brain cell surface with adenosine receptors (seven helices each). e5: adenosine docks and the "tired" signal runs. e5b: caffeine takes the seat, the signal stops
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); rnd=random.Random(21); B2=SHOT=='e5b'
glowm=lambda n,c,e,r=.25:mat(n,c,r,.6,emit=e); _s=open(HERE+'s_ves.py').read(); exec(_s[_s.index('def mol_caffeine'):_s.index('glowm=')])
def mol_adenosine():      # adenine (the same double ring as caffeine) with an amino group, joined to the sugar ribose
    at,_=mol_caffeine(); h=[a[1] for a in at]; f1=A3(h[6]); c=A3([f1[0]+.45,f1[1]+2.75]); rib=[(c[0]+1.22*math.cos(math.radians(a)),c[1]+1.22*math.sin(math.radians(a))) for a in(252,324,36,108,180)]
    A=[('C',h[0]),('N',h[1]),('C',h[2]),('N',h[3]),('C',h[4]),('C',h[5]),('N',h[6]),('C',h[7]),('N',h[8]),('N',tuple(A3(h[4])*1.95))]+[('C',rib[0]),('C',rib[1]),('C',rib[2]),('C',rib[3]),('O',rib[4]),('O',tuple(c+(A3(rib[1])-c)*2.0)),('O',tuple(c+(A3(rib[2])-c)*2.0)),('M',tuple(c+(A3(rib[3])-c)*2.05))]
    return A,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,6),(6,7),(7,8),(8,5),(4,9),(6,10),(10,11),(11,12),(12,13),(13,14),(14,10),(11,15),(12,16),(13,17)]
NA_,NC_=34,40; sA,sC=.138,.165; MA=dict(C=glowm('aC',(1,.10,.42),.85),N=glowm('aN',(.12,.30,1),.6),O=glowm('aO',(1,.22,.30),.5),M=glowm('aM',(1,.45,.70),.7)); MC=dict(C=glowm('cC',(.55,.95,.08),.70),N=glowm('cN',(.10,.35,1),.6),O=glowm('cO',(1,.18,.05),.5),M=glowm('cM',(.80,1,.45),.7))
def cen(p): 
    al=np.concatenate([v for v,_ in p.values()]); c=al.mean(0); return {k:(v-c,f) for k,(v,f) in p.items()}
AD=[Batch('a'+k,v,f,NA_,MA[k]) for k,(v,f) in cen(build(*mol_adenosine(),sA)).items()]; CA_=[Batch('c'+k,v,f,NC_,MC[k]) for k,(v,f) in cen(build(*mol_caffeine(),sC)).items()]
hd=mat('head',(.34,.52,.74),.32,.6,emit=.05,ec=(.3,.5,1)); tl=mat('tail',(.62,.70,.80),.5,.2)
SP=.50; X=np.arange(-7,7,SP); Y=np.arange(-1.25,9,SP); PTS=[(x+(.25 if j%2 else 0),y) for j,y in enumerate(Y) for x in X]; RC=[(-2.12,-.55),(0,-.75),(2.12,-.55),(-3.4,2.6),(1.1,3.0),(3.9,2.4),(-1.0,5.2)]
PTS=A3([p for p in PTS if all((p[0]-a)**2+(p[1]-b)**2>.93**2 for a,b in RC)]); N=len(PTS); HB=Batch('heads',*ball(12,8,.26),2*N,hd); ph=A3([rnd.uniform(0,6.3) for _ in range(2*N)]); FRT=[i for i in range(N) if PTS[i,1]<.6]; H=.92; tv=[];tf=[]
for sx in(-.10,.10):
    k=len(tv); tv+=[(sx+.045*math.cos(a)+(.6*sx if z else 0),.045*math.sin(a),z) for z in(0,-.84) for a in np.linspace(0,2*math.pi,7)[:-1]]; tf+=[(k+i,k+(i+1)%6,k+6+(i+1)%6,k+6+i) for i in range(6)]
TB=Batch('tails',tv,tf,2*len(FRT),tl); zm=lambda x,y,t:.10*np.sin(x*.6+t*1.2)+.08*np.sin(y*.8-t*1.0)
RM=[]; RO=[]; GP=[]
HX=[(-.60,-.18,9,2),(-.52,.42,-7,-9),(.02,.10,20,4),(.05,.70,-6,8),(.60,.40,8,-8),(.62,-.22,-9,4),(.02,-.60,6,-12)]      # seven helices, helix 3 leaning through the middle as in the real receptor
def blob(c,r,m,k): V,F=ball(28,18,1); V=A3(V); n=A3([noise.noise(Vector((p*1.7+k).tolist())) for p in V])[:,None]; return mesh('b',V*A3(r)*(1+.24*n)+A3(c),F,m)
for i,(x,y) in enumerate(RC):
    m=mat(f'rec{i}',(.20,.42,.62),.30,.7,emit=.08,ec=(.35,.20,1)); g=mat(f'gp{i}',(.62,.40,.16),.34,.6,.3,5,bd=.05,emit=.05,ec=(1,.55,.1)); RM.append((m,g)); o=[]; ends=[]
    for j,(hx,hy,tx,ty) in enumerate(HX):
        z=np.linspace(-1.35,1.40,72); a=z*9.2+j; cx=hx+np.tan(math.radians(ty))*z*.55; cy=hy+np.tan(math.radians(tx))*z*.55; C=np.stack([cx+.135*np.cos(a),cy+.135*np.sin(a),z],-1); t_=Tube('hx',72,m,8); t_.set(C,.082); o.append(t_.o); core=Tube('co',10,m,8); core.set(np.stack([cx[::8],cy[::8],z[::8]],-1)[:9].repeat(2,0)[:10]+np.linspace(0,.001,10)[:,None],.10); o.append(core.o); ends.append((C[0],C[-1]))
    for j in range(6): p,q=(ends[j][1],ends[j+1][1]) if j%2==0 else (ends[j][0],ends[j+1][0]); s=1 if j%2==0 else -1; t_=Tube('lp',16,m,8); mid=(p+q)/2*A3([1.25,1.25,1])+A3([0,0,s*.42]); t_.set(spline([p,mid,q],16),.062); o.append(t_.o)
    o2=[blob((.10,0,-2.05),(.62,.50,.48),g,i+1),blob((-.62,.10,-2.30),(.46,.44,.44),g,i+9),blob((-.20,.25,-2.72),(.34,.34,.34),g,i+17)]; e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); e.location=(x,y,0); e.rotation_euler=(0,0,.35*i)
    for q in o+o2: q.parent=e
    RO.append(e)
NS=48; sig=mat('sig',(.55,.30,1),.3,.5,emit=2.4,ec=(.45,.18,1)); SB=Batch('sig',*ball(8,6,.10),NS,sig)
KEY=light((-6,-9,9),900,4,(.95,.96,1),(0,0,.5)); L2=light((6,-7,-4),330,4,(.55,.45,1),(0,1,-1)); L3=light((3,9,7),1000,5,(.45,.60,1),(0,0,.5)); BG.inputs['Color'].default_value=(.006,.008,.034,1); cam.dof.use_dof=True; cam.dof.aperture_fstop=1.2
for i in range(9):      # inner skeleton of the cell, far below
    t_=Tube('mt',12,mat('mtm',(.16,.18,.42),.5,.2),8); a=A3([rnd.uniform(-5,5),rnd.uniform(2,6),rnd.uniform(-6.5,-4.6)]); d=A3([rnd.uniform(-1,1),rnd.uniform(-.2,.2),rnd.uniform(-.4,.4)]); t_.set([a+d*s*6 for s in np.linspace(-1,1,12)],.10)
SEAT=A3([.10,-.05,1.22]); a0=A3([[rnd.uniform(-3.3,3.3),rnd.uniform(-1.6,3.2),rnd.uniform(2.9,8.6)] for _ in range(NA_)]); ar=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NA_)]); aq=A3([rnd.random() for _ in range(NA_)]); c0=A3([[rnd.uniform(-3.2,3.2),rnd.uniform(-1.6,3.0),rnd.uniform(2.6,8.2)] for _ in range(NC_)]); cr=A3([[rnd.uniform(0,6.3) for _ in range(3)] for _ in range(NC_)]); cq=A3([rnd.random() for _ in range(NC_)])
ORD=[1,0,2,3,4,5,6]
DK=[1.35,2.15,2.75,2.4,3.1,3.3,3.5]; ST=[EV.get('steal',.6)-.10+.42*i for i in range(7)] if B2 else None
def bump(t,a): return max(0,min(1,(t-a)/.45))
seatrot=E(math.radians(78),0,.3)
def pose(t):
    u=t/T; z_=zm(PTS[:,0],PTS[:,1],t); up=np.stack([PTS[:,0],PTS[:,1],z_+H],-1); L=np.concatenate([up,up-A3([0,0,2*H])]); L[:,:2]+=.04*np.stack([np.sin(ph+t*2),np.cos(ph*1.3+t*1.7)],-1); HB.set(np.repeat(np.eye(3)[None],2*N,0),L); TB.set(np.concatenate([np.repeat(np.eye(3)[None],len(FRT),0),np.repeat(np.diag([1.,1.,-1.])[None],len(FRT),0)]),np.concatenate([L[FRT],L[[N+i for i in FRT]]]))
    RA=[E(*(ar[i]+t*A3([.7,.5,.6]))) for i in range(NA_)]; XA=[a0[i]+.35*A3([math.sin(t*1.1+ar[i,0]),math.cos(t*.9+ar[i,1]),math.sin(t*1.3+ar[i,2])]) for i in range(NA_)]; KA=np.ones(NA_); act=[0]*7; seats=[]
    for k,r in enumerate(ORD):
        x,y=RC[r]; s=E(0,0,.35*r)@SEAT+A3([x,y,float(zm(x,y,t))]); seats.append(s); RO[r].location=(x,y,float(zm(x,y,t)))
        if not B2:
            f=sm(t,DK[k]-.75,DK[k]); st_=A3([x*.7+(-1)**k*.8,y-.5,6.4]); XA[k]=st_*(1-f)+s*f+A3([.25*math.sin(t*3+k),0,0])*(1-f); RA[k]=E(*(A3([math.radians(78),0,.3])*f+(ar[k]+t*A3([1.1,.8,.9]))*(1-f))); act[r]=sm(t,DK[k]-.08,DK[k]+.25)
        else:
            g=sm(t,ST[k]+.02,ST[k]+.75); out=s+A3([(-1)**(k+1)*1.55,-.35,2.2+.5*k%1])*g+A3([0,0,.6])*math.sin(math.pi*g); XA[k]=out+.18*A3([math.sin(t*2+k),0,math.cos(t*1.7+k)])*g; RA[k]=E(*(A3([math.radians(78),0,.3])+A3([2.4,1.7,1.3])*g*(1+t*.35))); act[r]=1-sm(t,ST[k]-.05,ST[k]+.25)
    if not B2: KA[7:]=np.where(aq[7:]<.16+.95*sm(t,.1,3.6),1,1e-4)
    RCf=[E(*(cr[i]+t*A3([.8,.6,.7]))) for i in range(NC_)]; XC=[c0[i]+.35*A3([math.sin(t*1.2+cr[i,0]),math.cos(t*1.0+cr[i,1]),math.sin(t*1.4+cr[i,2])]) for i in range(NC_)]; KC=np.where(cq<.42,1.,1e-4) if B2 else np.full(NC_,1e-4)
    if B2:
        for k,r in enumerate(ORD): x,y=RC[r]; s=seats[k]; f=sm(t,ST[k]-.62,ST[k]+.06); a=A3([x*.6+(-1)**k*2.2,y-1.6,5.6]); XC[k]=a*(1-f)+s*f+A3([0,-.5,0])*math.sin(math.pi*f); RCf[k]=E(*(A3([math.radians(78),0,.3])*f+(cr[k]+t*A3([1.6,1.1,1.2]))*(1-f))); KC[k]=1
        XC=[p if i<7 else p+A3([0,0,5.0])*(1-sm(t,-.2,.9)) for i,p in enumerate(XC)]
    for b in AD: b.set(A3([R*k for R,k in zip(RA,KA)]),A3(XA))
    for b in CA_: b.set(A3([R*k for R,k in zip(RCf,KC)]),A3(XC))
    for r,(m,g) in enumerate(RM): q=act[r]; pul=.75+.25*math.sin(t*8+r); P(m)['Emission Strength'].default_value=.06+.60*q*pul; P(g)['Emission Strength'].default_value=.05+.75*q*pul; P(g)['Emission Color'].default_value=(.6,.3,1,1); P(m)['Base Color'].default_value=(.20+.10*q,.42-.20*q,.62+.2*q,1)
    SL=[];SK=[]
    for j in range(NS): r=j%7; f=(t*.85+j*.137)%1; SL.append(A3([RC[r][0]+.5*math.sin(j*2.1),RC[r][1]-.25+.3*math.cos(j*1.7),-2.6-3.4*f])); SK.append(act[r]*math.sin(math.pi*f)+1e-4)
    SB.set(np.eye(3)[None]*A3(SK)[:,None,None],A3(SL))
    if not B2: d=sm(t,EV['tired']-.5,EV['tired']+.2); KEY.data.energy=900-470*d; L3.data.energy=1000-350*d; L2.data.energy=330+420*d; a=math.radians(-20+30*u); r=17.6-3.2*sm(u); aim((r*math.sin(a),-r*math.cos(a),4.0-.8*u),(0,.2,1.35-.45*u))
    else: d=1-sm(t,.4,1.7); KEY.data.energy=900-470*d+150*(1-d); L3.data.energy=1000-350*d; L2.data.energy=330+420*d; q=sm(t,.0,.75)*(1-sm(t,1.4,3.2)); a=math.radians(12-30*u); r=15.2-3.4*q; aim((r*math.sin(a),-r*math.cos(a),3.2+.8*u),(0,.0,1.0+.45*q))
    return dict(seat=seats[0],seatL=seats[1],seatR=seats[2],sig=(0,-1,-3.6),top=(0,0,5.2),out=A3(XA[0]))
run(pose)
