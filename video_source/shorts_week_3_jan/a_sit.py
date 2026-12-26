Em,C_,G_,D_=ch(40,'m7'),ch(48,'M7'),ch(43,'M'),ch(50,'M'); Am,Bm=ch(45,'m7'),ch(47,'m'); off=w(4,'shuts')+.12; go=S[9]-.05; full=dict(kick=.9,hat=1,clap=.7,bass=1,arp=1,pad=.8,br=.25)
bed(104,[(0,[Em],dict(pad=1,arp=.5,hat=.5)),(B['t2'],[Em,C_],dict(pad=1,arp=.9,bass=.8,kick=.7,hat=.7)),(B['t4'],[G_,D_],full),(off,[Em],dict(pad=.9,arp=0,br=.05)),(B['t6'],[Am,Em],dict(pad=1.3,arp=.45,kick=.5,br=.1)),(B['t7'],[Am,Bm],dict(pad=1.3,arp=.5,kick=.8,bass=.7)),(go,[G_,D_,C_,G_],full)],[0,2,3,4,3,2,1,2])
cuts(); s=0
while s<1.75: sfx(tick()*rng.uniform(.5,1),s,.55,rng.uniform(-.3,.3)); s+=rng.uniform(.07,.17)      # typing
for i in range(8): sfx(bell(1400,.12),.05+i*.14,.05)
sfx(boom(),0,.35); sfx(scan(1.0),w(0,'inside')-.35,.9); sfx(boom(),w(0,'inside')+.1,.6); beats(lambda t:1.15*t,B['t2'],DU['t2'],.55); sfx(whoosh(.7,False),w(1,'down')-.3,.8); sfx(whoosh(.9),w(1,'up')-.35,.8)
for k in range(3):
    t=((k+1-.15+.05)*1.15); 
    if t<DU['t3']: sfx(thump(120,.6),B['t3']+t,.5); sfx(thump(95,.6),B['t3']+t+.5,.45)
sfx(pop(560),w(2,'one-way')-.1,.45); sfx(pop(480),B['t3b']+.05,.4); sfx(squish(),w(2,'pump')-.05,.8); a=B['t4']+E['t4']['step']-.12
for k in range(2): sfx(step(),a+k*1.02,.9,(-.3,.3)[k]); sfx(squish(),a+k*1.02+.06,.8); sfx(whoosh(.5),a+k*1.02+.05,.7); sfx(thump(110,.7),a+k*1.02+.55,.5)
sfx(clack(.6),w(3,'stop'),.8); sfx(thump(90,.8),w(3,'stop'),.6)
sfx(switch(),w(4,'shuts')+.10,1.1); sfx(power(1.0,300,34),w(4,'shuts')+.13,.75); sfx(filt(nz(3.4),60,240)*np.minimum(1,X(3.4))*np.minimum(1,(3.4-X(3.4))),B['t5b'],.30)
[sfx(pop(150+10*i,.18),w(5,'pools')+i*.21,.35,rng.uniform(-.4,.4)) for i in range(6)]; sfx(pop(420),w(5,'ankles')-.1,.45); sfx(boom(),w(6,'3'),.8); beats(lambda t:1.1*t,B['t6'],DU['t6'],.45); sfx(power(.8,260,90),w(6,'worse')-.05,.35)
d=3.0; p=X(d); sfx((filt(nz(d),80,500)*.6+.10*np.sin(2*pi*118*p)+.06*np.sin(2*pi*236*p))*np.sin(pi*p/d)**1.2,w(7,'long')-.4,.55); sfx(boom(),w(7,'4'),.7); sfx(riser(1.4,80,240),w(7,'clot')-1.4,.95); sfx(boom(),w(7,'clot'),1.0); sfx(thump(60),w(7,'clot'),.8)
for k in('swollen','painful'): sfx(beep(660,1,.10,.02),w(8,k)-.06,.45)
sfx(beep(880,3,.09,.05),w(8,'get')-.02,.45); sfx(boom(),w(8,'get'),.5)
for n in('t9','t10'):
    k=0
    while k*.49<DU[n]: sfx(step(),B[n]+k*.49,.50 if n=='t9' else .40,(-.25,.25)[k%2]); k+=1
    for _ in range(int(DU[n]*3)): sfx(chirp(),B[n]+rng.uniform(0,DU[n]-.1),rng.uniform(.03,.09),rng.uniform(-.8,.8))
sfx(bell(784),w(9,'5')-.05,.22); sfx(bell(988),w(9,'half')-.05,.22); sfx(power(.9,700,180),w(10,'cut'),.25); sfx(bell(1175),w(10,'58'),.26); sfx(boom(),w(10,'58'),.7); sfx(whoosh(.8),w(11,'stand')-.1,.9); sfx(pop(700),S[11]+.55,.4); sfx(pop(900),S[11]+.75,.4); sfx(riser(1.2),T-1.2,.40)
