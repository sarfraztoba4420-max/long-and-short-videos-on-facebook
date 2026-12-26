# d10 = stairs that used to be easy: an older woman climbs, slows down and stops with a hand on her chest
s_=open('/tmp/claude-0/s/403302907423/scratchpad/walk/w_stairs.py').read(); import re
b_=open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()+"\nEV=dict(EV,dir=1,tired=.30,az=58,daz=-26,r=3.75,tz=.92,dz=.26)\n"
s_,n_=re.subn(r"exec\(open\('[^']*wk2/base\.py'\)\.read\(\)\)","exec(b_)",s_); assert n_==1,n_
def rp(a,b):
    global s_; assert s_.count(a)==1,(s_.count(a),a); s_=s_.replace(a,b)
rp("p=CAST['girl']()","p=CAST['oldw']()"); rp("TS=.56 if DN>0 else .50","TS=.80 if DN>0 else .50")
# time bends: normal pace, then slower, then she stands still on two steps
rp("def pose_(t):\n    G={}; X=(1,0,0); c=t/TS;","_q=np.arange(0,8,1/96); _w=np.interp(_q,[0,EV['br']-.5,EV['ch']-.25,EV['ch']+.35],[1,1,.62,0]); _c=np.concatenate([[0],np.cumsum((_w[1:]+_w[:-1])/2)])/96; _k=(math.floor(_c[-1]/TS)+.10)*TS/_c[-1]; twarp=lambda t:float(np.interp(t,_q,_c))*_k\ndef pose_(t0):\n    G={}; X=(1,0,0); t=twarp(t0); hs=sm(t0,EV['ch']-.35,EV['ch']+.30); c=t/TS;")
rp("lean=11 if DN>0 else 3;","lean=(11+9*sm(t0,EV['br']-.3,EV['br']+.4)+3*hs) if DN>0 else 3; puff=(.6+.9*hs)*math.sin(t0*2*math.pi*.62);")
rp("@axr(X,lean*(.7+.10*i))","@axr(X,lean*(.7+.10*i)+puff*(.3+.25*i))"); rp("G['neck01']=axr(X,lean*.5+4); G['head']=axr(X,6 if DN>0 else 14)@axr((0,0,1),2*math.sin(t))","dz_=sm(t0,EV['diz']-.3,EV['diz']+.2)*(1-.5*sm(t0,EV['age']-.3,EV['age']+.3)); G['neck01']=axr(X,lean*.5+4+3*dz_); G['head']=axr((0,1,0),7*dz_*math.sin(t0*2.3))@axr(X,6+15*dz_-puff)@axr((0,0,1),2*math.sin(t0)+18*sm(t0,EV['age']-.35,EV['age']+.25))")
rp("hand(G,sd,d,A3([-sg,.05,0])); fingers(G,sd,[30,34,38,42])","""hand(G,sd,d,A3([-sg,.05,0])); fingers(G,sd,[30,34,38,42])
        if hs>0:
            G2=dict(G); R_,P2=B.skel(G2); st_=P2['spine01']+R_['spine01']@A3([-.02,-.165,-.045]) if sd=='R' else P2['upperarm01.L']+A3([.13,-.10,-.50])
            if sd=='R': B.ik(G2,'upperarm01.R','lowerarm01.R','wrist.R',st_+A3([-.055,-.012,-.035]),(-.8,.15,-.75)); hand(G2,'R',(.90,-.10,.38),(-.05,1,-.05)); fingers(G2,'R',[16,18,20,24])
            else: B.ik(G2,'upperarm01.L','lowerarm01.L','wrist.L',st_,(.6,.8,-.2)); hand(G2,'L',(-.02,-.35,-.94),(-.95,.1,0)); fingers(G2,'L',[22,26,30,34])
            for b_ in [k_ for k_ in G2 if k_.endswith('.'+sd) and any(z_ in k_ for z_ in('arm','wrist','finger'))]:
                qa,qb=Matrix(A3(G.get(b_,G2[b_])).tolist()).to_quaternion(),Matrix(G2[b_].tolist()).to_quaternion(); G[b_]=A3(qa.slerp(qb,hs).to_matrix())""")
rp("def pose(t):\n    G=pose_(t);","def pose(t):\n    t0=t; G=pose_(t);"); rp("EXP+'mouth-open':.05}); c=t/TS;","EXP+'mouth-open':.05+.16*sm(t0,EV['br']-.2,EV['br']+.3)+.05*math.sin(t0*3.9),EXP+'eyebrows-left-inner-up':.7*sm(t0,EV['ch']-.4,EV['ch']+.1),EXP+'eyebrows-right-inner-up':.7*sm(t0,EV['ch']-.4,EV['ch']+.1),EXP+'mouth-depression':.35*sm(t0,EV['ch']-.4,EV['ch']+.1)}); t=twarp(t0); c=t/TS;")
rp("u=t/T\n","u=t0/T\n"); rp("r=EV.get('r',3.4)-.35*u;","k3=sm(t0,EV['ch']-.8,EV['ch']+.6); r=EV.get('r',3.4)-.35*u-1.30*k3;"); rp("tg=b+A3([0,-.25,EV.get('tz',.86)]);","tg=b+A3([0,-.25-.05*k3,EV.get('tz',.86)+.27*k3]);")
rp("return dict(head=b+A3([0,-.35,1.7]))","R_,P9=B.skel(G); return dict(head=tuple(A3(P9['head'])+A3([0,-.05,.12])),chest=tuple(A3(P9['spine01'])+A3([0,-.17,0])))")
exec(compile(s_,'stairs','exec'))
