# the whole beating heart (real anatomy). a2 a10 a13 (stent) | e1 e11 e12 (pacemaker)
for q_ in('base','dev'): exec(open(f'/tmp/claude-0/s/403302907423/scratchpad/wk3/{q_}.py').read())
sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/wk2'); import heart2 as H, heapq
S=SHOT; BG.inputs['Color'].default_value=(.006,.022,.046,1); obs,root,M=H.load(False); studio()
vent=[o for n,o in obs.items() if 'ventricle' in n]; atr=[o for n,o in obs.items() if 'atrium' in n]
ctr=lambda n:np.mean([v.co[:] for v in obs[n].data.vertices],0); base=(ctr('mitral_valve')+ctr('aortic_valve')+ctr('pulmonary_valve')+ctr('tricuspid_valve'))/4
lv=A3([v.co[:] for v in obs['left_ventricle'].data.vertices]); apex=lv[np.argmax(np.linalg.norm(lv-ctr('mitral_valve'),axis=1))]; ax=apex-base; AL=np.linalg.norm(ax); ax=ax/AL; rest={}
def wts(X): q=(X-base)@ax; W=np.clip(q/(.55*AL),0,1); W=W*W*(3-2*W); return W[:,None],(X-base)-q[:,None]*ax,q[:,None]*ax
for n_,o in obs.items():
    if o in atr: continue
    P_=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3).astype(float); W,rd,lo=wts(P_)
    if W.max()>0: rest[o]=(P_,W,rd,lo)
def squeeze(s):
    for o,(P_,W,rad_,lon) in rest.items(): setv(o,P_-W*(1.35*s*rad_+.7*s*lon))
def fol(X,s): X=np.atleast_2d(A3(X,float)); W,rd,lo=wts(X); return X-W*(1.35*s*rd+.7*s*lo)      # points that ride on the moving wall
def bumpt(t,tb,wd=.085): return max([math.exp(-((t-x)/wd)**2) for x in tb]+[0])
KEY=light((-6,-9,7),900,4,(1,.95,.9)); FIL=light((7,-7,-2),380,5,(.7,.82,1)); RIM=light((3,8,5),1400,3,(.4,.6,1)); RL=light((-6,6,-1),500,3,(.4,.6,1)); mus,cor=P(M['muscle']),P(M['cor'])
for m in(M['muscle'],M['cor'],M['atr']): m.cycles.emission_sampling='NONE'; P(m)['Emission Color'].default_value=(1,.05,.02,1)
cor['Emission Color'].default_value=(1,.16,.03,1); lerp=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); away=A3([0,0,900.])
def cline(name,n=80,rad=.17):      # middle line of an artery, found by walking along its surface
    V=A3([v.co[:] for v in obs[name].data.vertices],float); D=np.linalg.norm(V[:,None]-V[None],axis=2); nb=[np.where((D[i]<rad)&(D[i]>0))[0] for i in range(len(V))]
    def walk(s):
        d=np.full(len(V),1e9); d[s]=0; q=[(0,s)]
        while q:
            c,i=heapq.heappop(q)
            if c>d[i]: continue
            for j in nb[i]:
                e=c+D[i,j]
                if e<d[j]-1e-9: d[j]=e; heapq.heappush(q,(e,j))
        return d
    d=walk(int(np.argmax(V[:,2]))); d[d>1e8]=-1; s=int(np.argmax(d)); d=walk(s); ok=d<1e8; L=d[ok].max(); bins=np.linspace(0,L,n+1); C=[]; R=[]
    for i in range(n):
        k=ok&(d>=bins[i]-L/n*.6)&(d<=bins[i+1]+L/n*.6)
        if k.sum()>3: c=V[k].mean(0); C.append(c); R.append(np.median(np.linalg.norm(V[k]-c,axis=1)))
    C,R=A3(C),A3(R)
    if C[0,2]<C[-1,2]: C,R=C[::-1],R[::-1]      # start at the top
    for _ in range(2): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
    return C,R
CL={}; nm=dict(lad='left_anterior_descending_artery',dia='diagonal_branch_of_left_anterior_descending_artery',rca='right_coronary_artery',mar='right_marginal_artery',lcx='left_marginal_branch',pda='left_posterior_descending_branch_of_circumflex_branch_of_left_coronary_artery')
for k in(('lad',) if S=='a2' else ('lad','dia','rca','mar') if S=='a10' else ()): CL[k]=cline(nm[k]); print(k,'radius',CL[k][1].mean().round(3),CL[k][0][0].round(2),CL[k][0][-1].round(2))
def seg(k,u,ln,n=24):      # a piece of an artery around position u, with length ln
    C,R=CL[k]; l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); x=np.linspace(u*l[-1]-ln/2,u*l[-1]+ln/2,n); return np.stack([np.interp(x,l,C[:,j]) for j in range(3)],1),float(np.interp(u*l[-1],l,R))
def lump(name,k,u,ln,m,fat=1.42):      # fatty build-up that bulges around the artery
    C,r=seg(k,u,ln); t_=Tube(name,24,m,20); s=np.linspace(-1,1,24); rr=r*(1+(fat-1)*np.clip(1-s**4,0,1)*(1+.16*np.sin(s*9+u*20))); return t_,C,rr
if S=='a2': PL=mat('pl',(.95,.70,.20),.5,.3,.5,16,bd=.02,emit=.6,ec=(1,.45,.05)); LU=lump('lump','lad',.30,.62,PL,1.45); GL=light((0,0,0),1,.35,(1,.25,.08)); RG=[Tube('rg',65,mat(f'rg{i}',(1,.25,.12),.4,0,emit=3.4,ec=(1,.14,.05)),7) for i in range(2)]
if S=='a10':
    SPOT=[('rca',.22,.50),('dia',.45,.42),('rca',.62,.55),('lad',.66,.48),('mar',.45,.46)]; PM=[mat(f'pl{i}',(.95,.70,.20),.5,.3,.5,16,bd=.02,emit=.01,ec=(1,.45,.05)) for i in range(5)]; LU=[lump('lp',a,b,c,PM[i],1.40) for i,(a,b,c) in enumerate(SPOT)]
    SC,sr=seg('lad',.30,.70,30); SW=WL('stent',12,30,nit,5); SG=P(nit); SG['Emission Color'].default_value=(.25,1,.55,1); GL=light((0,0,0),1,.35,(.35,1,.6)); RG=[Tube('rg',65,mat(f'rg{i}',(.25,1,.55),.4,0,emit=2.6,ec=(.15,1,.45)),7) for i in range(1)]
if S=='e11': CP=Caps()
def out(c): v=(c-base)-((c-base)@ax)*ax; return v/np.linalg.norm(v)
def ringc(tb,c,r,w):      # ring that always faces the camera
    v=A3(co.location)-c; v/=np.linalg.norm(v); R=frm(v,(0,0,1)); a=np.linspace(0,2*np.pi,65); tb.set(np.stack([r*np.cos(a),r*np.sin(a),0*a],1)@R.T+c+v*.35,w)
BE={'e1':[.26,1.02,EV.get('back',4.3)+.02,EV.get('back',4.3)+.72],'e11':[.30+.78*i for i in range(6)],'e12':[.32+.80*i for i in range(7)]}.get(S,[.28+.80*i for i in range(9)])
def pose(t):
    u=t/T; LB={}; amp=.058; s=amp*bumpt(t,BE); a=.05*bumpt(t,[x-.16 for x in BE],.06); squeeze(s); an,d,z=26-44*u,19.5-1.8*u,.2+1.2*u; tg=A3([0,0,.1])
    if S=='a2': C=fol(LU[1],s); LU[0].set(C,LU[2]); c=C[12]; o_=out(c); GL.location=[float(x) for x in c+o_*1.1]; GL.rotation_euler=(-Vector(o_)).to_track_quat('-Z','Y').to_euler(); pu=.5+.5*math.sin(t*9); GL.data.energy=26+22*pu; P(PL)['Emission Strength'].default_value=.6+.9*pu; k=sm(t,.25,EV['open']+1.0); an,d,z=44-26*sm(u),8.4+9.8*k,1.4*(1-k)+.5; tg=A3(lerp(c,(-.1,0,.35),k)); LB.update(spot=c)
    if S=='a10':
        o1,o2,o3=EV['miss'],EV['one'],EV['cure']; k1=sm(t,o1,o2+.05)*(1-sm(t,o3-.55,o3+.15)); an=34-30*sm(u)+6*k1; d=17.8-7.6*k1-.6*u; C=fol(SC,s); c=C[15]; tg=A3(lerp((-.1,0,.15),c,k1)); z=.6+.9*k1
        g=sm(t,o1-.2,o1+.4); q=np.linspace(0,1,30); T_=np.gradient(C,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; U_=np.cross(T_,(0,.2,1)); U_/=np.linalg.norm(U_,axis=1)[:,None]; V_=np.cross(T_,U_); aa=A3([[2*np.pi*i/6+sg*2*np.pi*.80*q for i in range(6)] for sg in(1,-1)]).reshape(12,30); X=C[None]+sr*1.16*(np.cos(aa)[...,None]*U_[None]+np.sin(aa)[...,None]*V_[None]); SW.set(X-c,.0115); SW.o.location=[float(x) for x in c]; f=sm(t,o2-.1,o2+.2)*(1-.6*sm(t,o3,o3+.5)); SG['Emission Strength'].default_value=.05+.75*f
        o_=out(c); GL.location=[float(x) for x in c+o_*1.0]; GL.rotation_euler=(-Vector(o_)).to_track_quat('-Z','Y').to_euler(); GL.data.energy=30*f; LB.update(stent=c)
        for i,(tb,C_,rr) in enumerate(LU): on=sm(t,o3-.42+i*.19,o3-.12+i*.19); X=fol(C_,s); tb.set(X,rr*(.80+.20*on)); P(PM[i])['Emission Strength'].default_value=.02+on*(1.1+.8*math.sin(t*8+i)); LB[f's{i}']=X[12]
    if S=='a13': an,d,z=-16+40*sm(u),18.8-3.4*sm(u),.2+.8*u; KEY.data.color=(1,.90,.80); RIM.data.color=(1,.62,.30); RIM.data.energy=1700; cor['Emission Strength'].default_value=.12+.55*bumpt(t,[x+.10 for x in BE],.16)
    if S=='e1':
        st,bk=EV['stop'],EV['back']; c=sm(t,st-.05,st+.55)*(1-sm(t,bk-.05,bk+.10)); r_=sm(t,bk-.05,bk+.08); KEY.data.color=lerp((1,.92,.86),(.40,.56,1),c); KEY.data.energy=900*(1-c)+300*c+700*math.exp(-((t-bk-.05)/.16)**2); FIL.data.energy=380*(1-c)+90*c; RIM.data.energy=1400*(1-c)+620*c; RIM.data.color=lerp((.4,.6,1),(1,.35,.20),r_); an=-22+34*sm(u)+3*math.sin(t*.9); d=18.4-6.6*sm(t,.2,bk)+1.6*r_; z=1.0-1.3*u; tg=A3([-.05,0,.05+.15*math.sin(t*.8)]); s2=.012*c*math.sin(t*2.1); squeeze(s-.010*c+.35*s2); cor['Emission Strength'].default_value=.10*(1-c)+.5*r_*bumpt(t,BE,.14)
        if t>bk: q=t-bk; tg=tg+A3([.10*math.exp(-q*7)*math.sin(q*60),0,.08*math.exp(-q*7)*math.sin(q*47)])
    if S=='e11': k=sm(t,.0,.75); an,d,z=-10+16*sm(u),17.4-1.6*u,.4; ca=math.radians(an); f_=A3([math.sin(ca),-math.cos(ca),0]); rt=A3([math.cos(ca),math.sin(ca),0]); c=f_*4.6+rt*(.15)+A3([0,0,-1.9-1.6*(1-k)]); axs=rt*math.cos(.42)+A3([0,0,1])*math.sin(.42); axs=axs@axr_z(.5*math.sin(t*1.5)).T if False else axs; CP.set(frm(axs,(0,0,1)),c+axs*.72,1.43,hk=1.,spin=.4+t*1.2); tg=A3([0,0,-.15]); LB.update(cap=c)
    if S=='e12': an,d,z=22-34*sm(u),18.6-2.2*u,.5; KEY.data.color=(1,.93,.85); RIM.data.color=(1,.70,.35); LB.update(rv=fol((.62,-1.75,-2.1),s)[0]); cor['Emission Strength'].default_value=.10+.4*bumpt(t,BE,.14)
    for o in atr: b=Vector((0,.4,1.2)); o.matrix_basis=Matrix.Translation(b)@Matrix.Diagonal((1-a,)*3+(1,))@Matrix.Translation(-b)
    r=math.radians(an); aim((d*math.sin(r)+tg[0],-d*math.cos(r)+tg[1],z+tg[2]),tg)
    if S=='a2':
        for i,g in enumerate(RG): f=(t/1.0-i*.5)%1; ringc(g,c,.25+.85*f,.022*(1-f)+1e-4)
    if S=='a10': f=(t-EV['one'])/.7; ringc(RG[0],c,.30+.75*min(1,max(0,f)),.022*(1-min(1,f))+1e-4) if 0<f<1 else RG[0].set(np.linspace(away,away+1,65),1e-4)
    LB.update(mid=(0,0,0),apex=fol(apex,s)[0]); return LB
run(pose)
