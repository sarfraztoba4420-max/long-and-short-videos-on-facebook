# a wall of 30 day tiles (6 wide, 5 high) that light up. EV: on=[[time, [days], 'y|r|g|t']], cam=[[time, azimuth, distance, height, target, lens]], extra = a 31st tile that drops in at this time, dim0 = colour before
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read())
studio((.030,.095,.175),(.004,.014,.032),.52,(.95,1.05)); COL=dict(o=((.035,.070,.125),(.40,.52,.68),.0),y=((1,.50,.012),(.07,.045,.01),.22),r=((.80,.012,.012),(1,.92,.90),.42),g=((.015,.52,.17),(.93,1,.95),.24),t=((.06,.62,.78),(.92,1,1),.40),w=((.80,.86,.93),(.05,.10,.20),.25))
GX,GZ=1.28,1.18; TL_=[]; n=31 if 'extra' in EV else 30
def spot(i): return A3([((i-1)%6-2.5)*GX,0,(2-(i-1)//6)*GZ]) if i<=30 else A3([0,-.9,-3.55])
for i in range(1,n+1):
    m=mat('t%d'%i,COL['o'][0],.30,.6,emit=.001,ec=COL['y'][0]); mt=mat('n%d'%i,COL['o'][1],.4,.2,emit=.10); b=rtile(1.10,1.0,.22,.20,m); x=text(str(i),.62 if i<10 else .56,mt,(0,-.115,-.01),ext=.018); e=empty([b,x],spot(i)); TL_.append((e,m,mt,i))
light((-5,-9,8),900,4,(1,.95,.88)); light((7,-7,2),380,5,(.62,.80,1)); light((0,6,7),700,5,(.40,.65,1)); light((0,-8,-5),160,6,(.55,.75,1)); sc.cycles.max_bounces=3
ON={}
for a,ds,c in EV.get('on',[]):
    for k,d in enumerate(ds): ON.setdefault(d,[]).append((a+k*EV.get('step',.045),c))
for k in ON: ON[k].sort()
def pose(t):
    r={}
    for e,m,mt,i in TL_:
        c0=EV.get('dim0','o'); st=[(-9,c0)]+ON.get(i,[]); k=max(j for j,(a,_) in enumerate(st) if a<=t); a,c=st[k]; p=st[max(0,k-1)][1]; q=min(1,max(0,(t-a)/.42)); f=q*q*(3-2*q); C,Q=COL[c],COL[p]; mid=1 if f>.5 else 0; pul=(1+.45*math.sin((t-a)*6.5)) if c=='r' and t>a else 1.
        base(m,mixc(Q[0],C[0],mid)); base(mt,mixc(Q[1],C[1],mid)); emi(m,C[0],max(.001,(C[2]*(1+1.6*max(0,1-abs(t-a-.30)/.30))*pul) if mid else Q[2])); emi(mt,mixc(Q[1],C[1],mid),.10+.12*mid)
        s=spot(i); e.location=(s[0],s[1]-.55*math.sin(math.pi*q)-.05*math.sin(t*1.3+i),s[2]+.03*math.sin(t*1.1+i*.7)); e.rotation_euler=(-2*math.pi*f,0,.05*math.sin(t*.9+i*.5)); z=1.+.16*math.sin(math.pi*q)+(.05*max(0,math.sin((t-a)*6.5)) if c=='r' else 0)
        if i==31: x=t-EV['extra']; z*=back(x/.45); e.location.z+=0; [setattr(o,'hide_render',x<=0) for o in e.children]
        e.scale=(max(z,.001),)*3; r[f'd{i}']=tuple(e.location)
    keys([(a,b,c_,d,tuple(g),h) for a,b,c_,d,g,h in EV['cam']],t); return r
run(pose)
