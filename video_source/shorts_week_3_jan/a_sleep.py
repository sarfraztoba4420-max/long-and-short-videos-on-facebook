Fm,Db,Ab,Eb=ch(41,'m7'),ch(49,'M7'),ch(44,'M7'),ch(51,'M'); Cm,Bb=ch(48,'m7'),ch(46,'m'); cut=w(2,'cut')-.05; day=dict(kick=.8,hat=.8,clap=.6,bass=.9,arp=.9,pad=1,br=.2)
bed(88,[(0,[Fm],dict(pad=1.1,arp=.6,br=.1)),(B['s2'],[Db,Ab],dict(pad=1.3,arp=.8,br=.05)),(cut,[Fm,Db],dict(pad=1,arp=.5,kick=.9,bass=1)),(B['s3'],[Fm,Db,Ab,Eb],day),(B['s5'],[Bb,Fm],dict(pad=1.1,arp=.7,bass=.7,hat=.7)),(B['s6'],[Cm,Fm],dict(pad=1.3,arp=.25,kick=.5,br=.08)),(S[7],[Bb,Cm],dict(pad=1.3,arp=.4,kick=.7,bass=.6)),(B['s7'],[Fm,Db],dict(pad=1,arp=.6,kick=.8,bass=.8)),(B['s8'],[Ab,Eb],dict(pad=1.2,arp=1,hat=.6,bass=.6))],[0,2,4,3,2,3,1,2],.075)
cuts(('s2',)); sfx(beep(1046),.02,.42); sfx(beep(1046),.62,.36); sfx(boom(),0,.35); s1=lambda t:1.35*t; beats(lambda t:1.35*t,B['s1']+0,DU['s1'],.0); ts=E['s1']['watch']-.3
for c,q in((.24,1),(.56,.62)):
    for k in range(6):
        t=(k+c)/1.35
        if ts<t<DU['s1']: sfx(thump(44 if c<.4 else 52),t,.9*q)
r2=cum(lambda t:.92-.08*float(sm(t,.3,3))+.75*float(sm(t,E['s2']['cut']-.15,E['s2']['cut']+.25)),DU['s2']); beats(r2,B['s2'],DU['s2'],.62); sfx(beep(1046),cut+.02,.55); sfx(boom(),cut,.8)
for i in range(16): sfx(bell(1760*2**(rng.integers(-5,3)/12),.6),B['s2']+.4+i*.24,.028,rng.uniform(-.7,.7))
r3=cum(lambda t:1.27+.16*float(sm(t,.4,3.4)),DU['s3']); beats(r3,B['s3'],DU['s3'],.55); tt=np.arange(0,DU['s3'],1/240); ph=np.array([r3(t) for t in tt])
for i in np.where(np.diff(np.floor(ph-.22))>0)[0]: sfx(np.sin(2*pi*880*X(.07))*np.sin(pi*X(.07)/.07),B['s3']+tt[i],.16)
sfx(boom(),w(3,'5'),.7); sfx(bell(698),w(3,'5'),.18); beats(lambda t:1.3*t,B['s4'],DU['s4'],.55); sfx(riser(.9,90,240),w(4,'6')-.9,.8); sfx(boom(),w(4,'6'),.8)
for i in range(12): sfx(bell(1500*2**(rng.integers(0,7)/12),.4),B['s5']+.2+i*.28,.035,rng.uniform(-.6,.6))
sfx(pop(560),w(5,'respond')-.1,.4); sfx(clack(.5),w(5,'worse'),1.0); sfx(thump(70,.8),w(5,'worse'),.8); sfx(clack(.55),w(5,'worse')+.32,.7); [sfx(pop(260+14*i),w(5,'*sugar')+i*.17,.26,rng.uniform(-.5,.5)) for i in range(9)]
d=DU['s6']; q=X(d); sfx(filt(nz(d),45,320)*(.75+.25*np.sin(2*pi*.4*q))*np.minimum(1,np.minimum(q*3,(d-q)*3)),B['s6'],.55); K1,K2=E['s6']['four'],E['s6']['limit']
for t in(2.05,K1+.35,K2+.42): sfx(carpass(),B['s6']+t-.75,.9 if t<2.5 else .45,-.55)
for t in(K1,K2): sfx(rumble(.45),B['s6']+t-.42,.30,-.3); sfx(horn(.6),B['s6']+t+.05,.15,-.5); sfx(boom(),B['s6']+t,.38)
sfx(riser(1.2,70,200),w(6,'4',1)-1.2,.38); sfx(riser(1.6,60,170),B['s6']+K2-1.6,.40); n0=w(8,'night',1)-.15
for i in range(6): sfx(tick(),n0+.4*i+.02,1.1); sfx(bell(523*2**(-i/12),.7),n0+.4*i+.02,.13)
r7=cum(lambda t:1.15+.25*float(sm(t,E['s7']['night'],E['s7']['hbp'])),DU['s7']); beats(r7,B['s7'],DU['s7'],.5); sfx(bell(659),w(8,'bad'),.16); sfx(boom(),w(8,'high'),.85); sfx(boom(),w(8,'*heart'),.95)
for i in range(7): sfx(bell(523*2**([0,2,4,5,7,9,12][i]/12),.6),np.interp(i,[0,6],[B['s8']+.25,w(9,'hours')-.02]),.13)
sfx(bell(1047),w(9,'*7'),.24); sfx(pop(620),S[10]+.10,.55); sfx(pop(820),S[10]+.30,.4); sfx(riser(1.3),T-1.3,.40)
