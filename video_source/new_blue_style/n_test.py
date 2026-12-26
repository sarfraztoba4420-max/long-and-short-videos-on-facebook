keyl((0,0,0))
if SHOT=='tb1':
    B=Block(); vtube([(-3.6,-.16,-1.62),(-1.5,-.20,-1.50),(.4,-.17,-1.58),(2,-.2,-1.44),(3.6,-.16,-1.55)],.085,clay('va','red',.2,.8)); vtube([(-3.6,-.16,-1.86),(-1.5,-.20,-1.74),(.4,-.17,-1.83),(2,-.2,-1.70),(3.6,-.16,-1.80)],.095,clay('vb','blue',.2,.8)); th=thumb()
    def pose(t):
        d=sm(t,.2,1.0); dep=.62*d
        def f(V): r=np.hypot(V[:,0],(V[:,1]-.25)*.9); g=np.exp(-(r/.62)**2); V=V.copy(); V[:,2]-=dep*g*np.exp(V[:,2]/.9); return V
        B.warp(f); th.location=(-.12,.25,.62-dep+(1-d)*1.2); th.rotation_euler=(0,-.55,.9)
        orb(6,17,7.6,(0,.4,-.75),50)
if SHOT=='tb2':
    b=Button(); cf=Confetti()
    def pose(t): on=t>1; b.press(1 if on else 0,on); b.e.rotation_euler=(math.radians(-14),0,math.radians(-10)); cf.set(t-1,(0,-.6,.2)); orb(0,6,9,(0,0,0),50)
run(pose)
