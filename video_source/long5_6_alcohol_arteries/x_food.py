# wine = two glasses of wine, then two more for every night of two weeks | burger = twelve cheeseburgers land in a pile. EV: two, many (times) | first, last
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/lng/pre.py').read()); nz=nzv
class Grp:
    def __init__(g,obs): g.obs=obs
_q=open('/tmp/claude-0/s/403302907423/scratchpad/bp/props.py').read(); exec(_q[_q.index('def burger():'):_q.index('def can():')]); MD=EV['mode']; NM=28 if MD=='wine' else 12
def coll(obs,n):
    c=bpy.data.collections.new(n)
    for o in obs: sc.collection.objects.unlink(o); c.objects.link(o)
    return c
def inst(c): e=bpy.data.objects.new('i',None); e.instance_type='COLLECTION'; e.instance_collection=c; sc.collection.objects.link(e); return e
if MD=='wine':
    glm=mat('glass',(.80,.90,1),.03,1,alpha=.12,spec=.8); wine=mat('wine',(.22,.004,.022),.08,1,emit=.05,ec=(.8,.01,.06)); W_=coll([lathe([(0,1.12),(.30,1.20),(.60,1.52),(.70,1.95),(0,1.96)],wine,56,cap=False),lathe([(0,0),(.58,0),(.60,.03),(.10,.09),(.055,.2),(.05,.95),(.12,1.05),(.36,1.18),(.66,1.52),(.76,1.98),(.70,2.45),(.60,2.75),(.575,2.75),(.675,2.45),(.735,1.98),(.64,1.53)],glm,56,cap=False)],'w')
    wood=mat('wood',(.20,.075,.03),.30,.5,.12,3,bd=.03,col2=(.11,.04,.016),cs=1.2,stretch=(.35,4,1)); mesh('tab',[(-60,-20,0),(60,-20,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],wood,False); mesh('wl',[(-80,40,-1),(80,40,-1),(80,40,50),(-80,40,50)],[(0,1,2,3)],mat('wall',(.035,.018,.030),.9,0),False); BG.inputs['Color'].default_value=(.020,.012,.022,1); light((-7,-8,9),1500,3.5,(1,.86,.70),(0,3,1)); light((8,2,6),900,3,(1,.45,.30),(0,3,1)); light((-7,14,8),1100,4,(.45,.60,1),(0,4,1)); light((0,-9,3),200,3,(1,.8,.7),(0,0,1.5))
    for k in range(30): c=[(1,.55,.18),(1,.72,.36),(1,.30,.20)][k%3]; v,f=ball(10,7,rnd.uniform(.25,.5)); q=mesh('bk',v,f,mat('b%d'%k,c,.5,0,emit=rnd.uniform(5,11),ec=c)); q.location=(rnd.uniform(-22,22),38,rnd.uniform(3,17))
    IT=[]; [IT.append((inst(W_),(sg*.95+(2.5*(k%7-3) if k else 0)*1.,(0 if k==0 else (3.4 if k<7 else 6.8))+0,k)) ) for k in range(14) for sg in(-1,1)]
    SP=[]; 
    for k in range(14): c,rw=(k%5,k//5) if k else (2,0); order=[(2,0),(1,0),(3,0),(0,0),(4,0),(2,1),(1,1),(3,1),(0,1),(4,1),(2,2),(1,2),(3,2),(0,2)]; c,rw=order[k]; SP.append(((c-2)*4.1,rw*3.9))
    cam.dof.use_dof=True; cam.dof.aperture_fstop=1.2
    def pose(t):
        m=EV['many']; n=0
        for i,(e,_) in enumerate(IT):
            k=i//2; sg=-1 if i%2==0 else 1; a=EV['two']-.18+.16*(i%2) if k==0 else m+.045*k; q=back((t-a)/.36); z=max(0,1-(t-a)/.22) if t>a else 1; e.location=(SP[k][0]+sg*.95,SP[k][1]+(.12*sg),2.2*z*z*(k==0)); e.scale=(max(.001,q),)*3; n+=q>0
        g=sm(t,m-.1,m+1.0); u=t/T; keys([(0,-16,9.6,3.3,(0,0,1.45),50),(m-.1,-9,8.4,3.0,(0,0,1.45),50),(m+1.1,8,17.5,8.2,(0,2.6,1.0),50),(T,11,16.8,7.9,(0,2.6,1.0),50)],t); cam.dof.focus_distance=float(np.linalg.norm(A3(co.location)-A3([0,.0,1.5]))); return dict(w0=(0,0,3.0))
else:
    B_=coll([o for o in burger().obs],'b'); wood=mat('wood',(.34,.16,.065),.36,.45,.12,3,bd=.03,col2=(.22,.10,.04),cs=1.2,stretch=(.35,4,1)); mesh('tab',[(-60,-20,0),(60,-20,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],wood,False); mesh('wl',[(-80,16,-1),(80,16,-1),(80,16,50),(-80,16,50)],[(0,1,2,3)],mat('wall',(.42,.10,.03),.9,0),False); BG.inputs['Color'].default_value=(.10,.05,.035,1); light((-7,-9,10),1700,4,(1,.94,.84),(0,0,2)); light((9,-4,6),700,4,(1,.72,.48),(0,0,2)); light((0,8,11),1500,5,(1,.80,.60),(0,0,2))
    IT=[inst(B_) for _ in range(12)]; SP=[((c-(n-1)/2)*2.75,0,r*2.02) for r,n in enumerate((5,4,3)) for c in range(n)]
    def pose(t):
        a0,a1=EV['first'],EV['last']; r={}
        for i,(e,(x,y,z)) in enumerate(zip(IT,SP)):
            a=a0+(a1-a0)*i/11; d=t-a; h=max(0,7.5*(1-d/.26)) if d<.26 else 0; sq=math.exp(-max(0,d-.26)*11)*math.cos(max(0,d-.26)*26)*(d>.26)*.16; e.hide_render=d<0; e.location=(x,y+.10*((i*7)%3-1),z+h*(d<.26)*(1-(d/.26))**.0); e.scale=(1.0+sq*.5,1.0+sq*.5,1.0-sq); e.rotation_euler=(0,0,(i*1.3)%1-.5+.5*max(0,1-d/.26)*(d>0)); r[f'b{i}']=(x,y,z+2)
        u=t/T; keys([(0,-15,14.6,3.8,(-1.9,0,2.0),50),(a1,-2,15.2,4.2,(-2.4,0,2.5),50),(T,6,13.6,4.0,(-2.1,0,2.5),50)],t); return r
run(pose)
