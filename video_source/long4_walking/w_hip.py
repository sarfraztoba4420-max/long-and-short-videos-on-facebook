# two glass brains side by side (real shapes, BodyParts3D), the hippocampus glows inside each. EV: shrink (left one gets smaller), grow (right one gets bigger), amt = how much the change is enlarged so it can be seen
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/base.py').read()); from bpgeo import part as _p1; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp3d'); import want as WT
N2='/tmp/claude-0/s/403302907423/scratchpad/bp3d/npz2/'
def prt(i):
    if os.path.exists(N2+i+'.npz'): d=np.load(N2+i+'.npz'); return d['V'].astype(float)*100,d['F']
    return _p1(i)
def join(ids):
    VV=[];FF=[];k=0
    for i in ids: v,f=prt(i); VV.append(v); FF.append(np.asarray(f)+k); k+=len(v)
    return np.concatenate(VV),np.concatenate(FF)
C0=A3([0,-9.4,156.5]); rot=lambda V:np.stack([(V-C0)[:,1],-(V-C0)[:,0],(V-C0)[:,2]],-1)      # turned so the side of the head faces the camera, nose to the left
brm=mat('brain',(.86,.60,.62),.30,.6,.25,22,bd=.03,alpha=EV.get('ba',.17)); hL=mat('hl',(1,.62,.10),.3,.5,emit=1.1,ec=(1,.50,.05)); hR=mat('hr',(1,.62,.10),.3,.5,emit=1.1,ec=(1,.50,.05))
V,F=join([i for i in WT.brain if i not in('FMA72713','FMA72714')]); B1=mesh('brain',rot(V),F,brm); H_=[prt(i) for i in('FMA72713','FMA72714')]
S_=EV.get('gap',9.0); GR=[]
for s in(-1,1):
    e=bpy.data.objects.new('g',None); sc.collection.objects.link(e); e.location=(s*S_,0,0); b=B1 if s<0 else bpy.data.objects.new('b2',B1.data); 
    if s>0: sc.collection.objects.link(b)
    b.parent=e; hs=[]
    for v,f in H_: q=rot(v); c=q.mean(0); o=mesh('h',q-c,f,hL if s<0 else hR); o.location=tuple(c); o.parent=e; hs.append((o,c))
    GR.append((e,b,hs))
pl=mat('plane',(.1,.7,1),.5,0,emit=.6,ec=(.08,.62,1),alpha=.05); PL=mesh('pl',[(-9,0,-8),(9,0,-8),(9,0,8),(-9,0,8)],[(0,1,2,3)],pl,False); PL2=bpy.data.objects.new('pl2',PL.data); sc.collection.objects.link(PL2)
gl=mat('grid',(.05,.35,.8),.4,0,emit=.55,ec=(.06,.42,1)); 
for k in range(-14,15): t_=Tube('g',2,gl,6); t_.set([(k*3,13,-22),(k*3,13,22)],.018); t_=Tube('g',2,gl,6); t_.set([(-44,13,k*3),(44,13,k*3)],.018)
light((-14,-22,18),5200,7,(1,.95,.9)); light((18,-18,4),2600,8,(.6,.8,1)); light((0,14,14),4200,8,(.35,.62,1)); BG.inputs['Color'].default_value=(.003,.012,.030,1); sc.cycles.transparent_max_bounces=16
SH,GW,AM=EV.get('shrink',99),EV.get('grow',99),EV.get('amt',.16)
def pose(t):
    u=t/T; a=sm(t,SH-.1,SH+1.1); g=sm(t,GW-.1,GW+1.1); pu=.5+.5*math.sin(t*4.2)
    for i,(e,b,hs) in enumerate(GR):
        e.rotation_euler=(0,0,math.radians((-1 if i else 1)*8+16*(u-.5)))
        k=1-AM*a if i==0 else 1+AM*g
        for o,c in hs: o.scale=(k,k,k)
    P(hL)['Base Color'].default_value=(1-.12*a,.62-.40*a,.10+.05*a,1); P(hL)['Emission Color'].default_value=(1,.50-.40*a,.05,1); P(hL)['Emission Strength'].default_value=1.0+.25*pu-.55*a
    P(hR)['Base Color'].default_value=(1-.80*g,.62+.30*g,.10+.22*g,1); P(hR)['Emission Color'].default_value=(1-.85*g,.50+.45*g,.05+.25*g,1); P(hR)['Emission Strength'].default_value=1.0+.25*pu+.5*g
    q=(t*.42)%1; z=0; y=-7+14*q; PL.location=(-S_+(-9+18*q)*0,y,0); PL2.location=(S_,y,0)
    aim((1.2*math.sin(t*.5),-41+4*sm(u),3.2-1.4*u),(0,0,-.6),50); return dict(hl=tuple(A3(GR[0][2][1][1])+A3([-S_,0,0])),hr=tuple(A3(GR[1][2][1][1])+A3([S_,0,0])),topl=(-S_,0,8.2),topr=(S_,0,8.2))
run(pose)
