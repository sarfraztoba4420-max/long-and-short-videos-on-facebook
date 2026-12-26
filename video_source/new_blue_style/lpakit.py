# Lp(a): a ball of fats (small heads on the outside), the apoB belt wrapped round it, and the apo(a) tail, a chain of loops (kringles) tied to the belt at one point
def fib(n): i=np.arange(n)+.5; z=1-2*i/n; a=np.pi*(1+5**.5)*i; r=np.sqrt(1-z*z); return np.stack([r*np.cos(a),r*np.sin(a),z],1)
def join(L):
    V=[];F=[];k=0
    for v,f in L: v=A3(v,float); V.append(v); F+=[tuple(int(i)+k for i in g) for g in f]; k+=len(v)
    return np.concatenate(V),F
def tubemesh(P_,r,q=8):
    P_=A3(P_,float); n=len(P_); T_=np.gradient(P_,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; u=np.cross(T_[0],[.3,.2,1.]); u/=np.linalg.norm(u); V=[]; r=np.broadcast_to(np.asarray(r,float),(n,))
    for i in range(n):
        u=u-T_[i]*(u@T_[i]); u/=np.linalg.norm(u); w_=np.cross(T_[i],u); V+=[P_[i]+r[i]*(math.cos(a)*u+math.sin(a)*w_) for a in np.linspace(0,2*np.pi,q+1)[:-1]]
    return A3(V),[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(n-1) for j in range(q)]+[tuple(range(q))[::-1],tuple(range((n-1)*q,n*q))]
def belt(n): a=np.linspace(-.35,2*np.pi*.93-.35,n); la=.34*np.sin(a*2+.6)+.10*np.sin(a*5); return np.stack([np.cos(a)*np.cos(la),np.sin(a)*np.cos(la),np.sin(la)],1)*1.05
TAILP=[(1.02,-.42,.10),(1.42,-.70,.42),(1.86,-.66,.02),(2.30,-.58,-.30),(2.74,-.50,.10),(3.16,-.40,.44),(3.62,-.32,.12)]
def kring(p,k,s=1.,q=8,m=18):      # one loop of the tail: a twisted ring with a bar across
    a=np.linspace(0,2*np.pi,m+1); c=np.stack([.17*np.cos(a),.05*np.sin(2*a),.20*np.sin(a)],1)*s; R=E(.5*math.sin(k*1.9),.9*math.sin(k*1.3),.5*math.cos(k*2.1)); L=[tubemesh(c@R.T+p,.058*s,q),tubemesh(A3([(-.15,0,.02),(0,.05,0),(.15,0,-.02)])*s@R.T+p,.045*s,q)]; return join(L)
def ldl(hi=True):      # -> heads+core, belt, tail as (V,F)
    n,q,(a,b)=(420,10,(12,8)) if hi else (110,6,(7,5)); S_=fib(n); r=1.9/n**.5; v,f=ball(a,b,r); v=A3(v); c=ball(40,26,.98) if hi else ball(16,10,.98); H_=join([c]+[(v+p*1.0,f) for p in S_]); Bt=belt(90 if hi else 34); k=np.arange(len(Bt)); B_=tubemesh(Bt,.095*(1+.28*np.sin(k*(1.3 if hi else 2.1))),q+2); C_=spline(TAILP,60 if hi else 24); nk=11 if hi else 8; j=np.linspace(4 if hi else 2,len(C_)-1,nk).astype(int); T_=join([tubemesh(C_,.045,q)]+[kring(C_[i],n_,1. if hi else 1.15,q,18 if hi else 10) for n_,i in enumerate(j)]); return H_,B_,T_
LMAT=dict(h=clay('lph',(1,.55,.03),.16,.9,emit=.10),b=clay('lpb','teal',.2,.8,emit=.05),t=clay('lpt','purple',.18,.85,emit=.14))
class Lpas:      # many of them; tail 0..1 per particle
    def __init__(s,n,hi=False): a,b,c=ldl(hi); s.n=n; s.h=Batch('lh',*a,n,LMAT['h']); s.b=Batch('lb',*b,n,LMAT['b']); s.t=Batch('lt',*c,n,LMAT['t'])
    def set(s,R,X,r,tail=1.): r=np.maximum(np.broadcast_to(np.asarray(r,float),(s.n,)),1e-5)[:,None,None]; tl=np.maximum(np.broadcast_to(np.asarray(tail,float),(s.n,)),1e-5)[:,None,None]; Y=np.where(r[:,0]>2e-5,X,away); s.h.set(R*r,Y); s.b.set(R*r,Y); s.t.set(R*r*tl,Y)
