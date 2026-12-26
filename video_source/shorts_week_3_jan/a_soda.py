D_,Bm,G_,A_=ch(50,'M7'),ch(47,'m7'),ch(43,'M7'),ch(45,'M'); Em,Fm=ch(40,'m7'),ch(42,'m'); full=dict(kick=.9,hat=1,clap=.7,bass=1,arp=1.1,pad=.7,bp=(0,3,5,6),br=.25)
bed(112,[(0,[Bm],dict(pad=.9,arp=.7,hat=.6)),(B['d2'],[D_,Bm,G_,A_],full),(B['d4'],[G_,A_],dict(pad=1.1,arp=1,hat=.7,bass=.5)),(B['d6'],[D_,G_],full),(B['d7'],[Bm,Em],dict(pad=1.1,arp=.6,bass=.8,kick=.6)),(B['d8'],[Em,Fm],dict(pad=1.4,arp=.35,kick=.7,br=.12)),(w(8,'But'),[Bm,Fm],dict(kick=.9,bass=1,arp=.7,pad=1.1,clap=.6)),(B['d10'],[D_,Bm],full)],[0,3,2,4,3,1,2,3])
cuts(); sfx(crackopen(),.28,1.0); sfx(fizz(2.2),.6,.5); sfx(boom(),0,.35); te=E['d2']['ten']+1.15
for i in range(10): sfx(clack(.85+.05*i),B['d2']+.05+(te-.05)*i/9+.27,.75,rng.uniform(-.4,.4))
sfx(beep(740,2,.09,.05),w(1,'more')-.08,.35); sfx(boom(),w(1,'more')-.05,.6)
g=X(.16); gulp=np.sin(2*pi*(170*g+900*g*g))*np.sin(pi*g/.16)**.7
for i in range(3): sfx(gulp,B['d3']+.15+i*.42,.55)
for k in('stomach','small'): sfx(pop(520),w(2,k)-.1,.45); [sfx(pop(rng.uniform(260,620)),w(2,k)+.15+j*.13,.16,rng.uniform(-.5,.5)) for j in range(5)]
for i,(k,f) in enumerate((('Glucose',988),('fructose',1319))): sfx(bell(f),w(3,k)-.05,.20,(-.3,.3)[i])
for i in range(14): sfx(bell(1200*2**(rng.integers(0,8)/12),.5),B['d4']+.2+i*.24,.035,rng.uniform(-.6,.6))
beats(lambda t:1.15*t,B['d5'],DU['d5'],.45); sfx(riser(w(4,'peaks')-S[4],110,440),S[4],.7); sfx(bell(1175),w(4,'peaks'),.24); sfx(tick(),w(4,'30'),1)
sfx(pop(600),w(5,'pancreas')-.1,.45); sfx(whoosh(.5),w(5,'insulin')-.2,.7)
sfx(switch(),w(5,'key'),.9); sfx(bell(1568,.6),w(5,'key')+.05,.16); sfx(switch(),w(5,'lets')+.05,.8); [sfx(pop(420+70*i),w(5,'sugar')+i*.10,.30,(-.3,.3)[i%2]) for i in range(6)]
sfx(whoosh(1.1),w(6,'different')-.2,.8,.3); sfx(boom(),w(6,'liver'),.75); beats(lambda t:1.0*t,B['d8'],DU['d8'],.35)
for i in range(7): sfx(tick(),np.interp(i,[0,6],[w(7,'every')-.1,w(7,'more')]),1.0); 
for i in range(9): sfx(pop(150+18*i,.16),w(7,'fat')-.45+i*.09,.45,rng.uniform(-.5,.5))
for j in range(7): sfx(bell(1900+90*j,.3),B['d9']+E['d9']['day']+.07*j*3,.10,(-.4,.4)[j%2]); sfx(clack(1.3),B['d9']+E['d9']['day']+.07*j*3,.40,(-.4,.4)[j%2])
sfx(riser(1.0,90,280),w(8,'26%')-1.0,.9); sfx(boom(),w(8,'26%'),1.0); sfx(power(1.0,440,110),w(9,'falls')-.1,.30); sfx(pop(700),w(9,'And')+.12,.4); sfx(pop(900),w(9,'And')+.34,.4); sfx(riser(1.3),T-1.3,.45)
