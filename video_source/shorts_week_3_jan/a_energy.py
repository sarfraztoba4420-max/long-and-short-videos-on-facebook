Am,F_,C_,G_=ch(45,'m7'),ch(41,'M7'),ch(48,'M'),ch(43,'M'); Dm,Em=ch(50,'m7'),ch(40,'m'); st=w(5,'steals'); full=dict(kick=1,hat=1,clap=.8,bass=1,arp=1,pad=.8,kp=(0,2,4,6),br=.3)
bed(124,[(0,[Am],dict(pad=.9,arp=.5)),(B['e2'],[Am,F_,C_,G_],full),(B['e4'],[Dm,F_],dict(pad=1.1,arp=.6,hat=.6)),(B['e5'],[Dm,Am],dict(pad=1.3,arp=.30,br=.1)),(st,[Am,F_,C_,G_],full),(B['e7'],[Em,Am],dict(kick=.8,bass=.8,arp=.6,pad=1,kp=(0,4))),(w(7,'6'),[Am,F_],full),(B['e9'],[Dm,Am],dict(pad=1.2,arp=.7,hat=.7)),(B['e10'],[Am,F_,C_,G_],full)],[0,2,3,2,4,3,2,1])
cuts(); sfx(crackopen(),.38,1.0); sfx(fizz(3.0),.7,.5); sfx(boom(),0,.35); te=E['e2']['n']
for i in range(13): sfx(clack(.85+.04*i),B['e2']+.05+(te-.05)*i/12+.27,.75,rng.uniform(-.4,.4))
sfx(bell(880),w(1,'13'),.20); sfx(fizz(2.6,40),B['e3'],.35)
for i in range(5): sfx(pop(500+90*i),w(2,'caffeine')+i*.22,.28,(-.3,.3)[i%2])
sfx(riser(1.0,160,520),w(3,'brain')-1.0,.6); sfx(bell(659),w(3,'brain'),.22)
for i,t in enumerate(np.linspace(w(4,'builds')-.1,w(4,'tired')+.1,9)): sfx(bell(440*2**(-i/12),.8),t,.10,(-.3,.3)[i%2])      # each adenosine that docks sounds lower and sleepier
sfx(clack(1.6),st,.8); sfx(np.sin(2*pi*(300*X(.3)+1600*X(.3)**2))*np.exp(-9*X(.3)),st,.35); sfx(power(.7,520,60),w(5,'seat')+.22,.42); sfx(boom(),w(5,'seat')+.22,.45)
sfx(boom(),S[6],.55); sfx(riser(1.3),w(6,'blood')-1.3,.6); beats(lambda t:1.15*t,B['e6'],DU['e6'],.45); beats(cum(lambda t:1.2,DU['e7']),B['e7'],DU['e7'],.62); sfx(riser(1.2,90,260),w(7,'6')-1.2,.9); sfx(boom(),w(7,'6'),.95); sfx(bell(784),w(7,'6'),.18)
sfx(riser(1.2,220,660),w(8,'Nearly'),.4); sfx(bell(988),w(8,'in.')+.05,.2)
for i in range(6): t=np.interp(i,[0,5],[w(9,'and')+.05,w(9,'9.')]); sfx(tick(),t,.6); sfx(bell(660*2**(-i*2/12),.7),t,.06)
sfx(riser(1.35,120,520),w(10,'300')-1.35,.45); sfx(beep(880,2,.09,.05),w(10,'300'),.35); sfx(boom(),w(10,'300'),.7); sfx(pop(700),S[11]+.1,.4); sfx(pop(900),S[11]+.32,.4); sfx(riser(1.5),T-1.5,.45)
