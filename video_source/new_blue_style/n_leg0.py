d=np.load(WD_+'tex/'+EV['f']); V=d['V'].astype(float); F=d['F']; lo,hi=V.min(0),V.max(0); print(lo,hi)
V=(V-(lo+hi)/2)*10; m=skinmat('s',.5); o=mesh('sk',V,F.tolist(),m); keyl((0,0,0),2.2)
def pose(t): orb(EV['az'],4,EV['d'],EV['tg'],50)
run(pose)
