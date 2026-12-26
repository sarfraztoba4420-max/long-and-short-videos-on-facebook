Am,F_,C_,G_=ch(45,'m7'),ch(41,'M7'),ch(48,'M'),ch(43,'M'); Dm,Em=ch(38,'m7'),ch(40,'m'); st=w(6,'floods'); full=dict(kick=1,hat=1,clap=.8,bass=1,arp=1,pad=.8,kp=(0,2,4,6),br=.3); urg=dict(kick=1,hat=.9,bass=.9,arp=.7,pad=1.,kp=(0,4),br=.15)
bed(130,[(0,[Dm],dict(pad=1.2,arp=.3,kick=.7,kp=(0,))),(B['b2'],[Dm,Am],urg),(B['b5'],[Dm,Em],dict(pad=1.2,arp=.6,hat=.8,bass=.8)),(B['b6'],[Em],dict(pad=1.3,arp=.3)),(st-.08,[F_,C_,G_,Am],full),(B['b8'],[F_,G_],dict(pad=1.1,arp=.8,hat=.8,bass=.8)),(B['b9'],[Dm,Em],urg),(B['b10'],[Am,Em],dict(kick=1,bass=.8,arp=.4,pad=1.,kp=(0,4))),(w(9,'Call'),[Dm,Am],urg),(B['b12'],[F_,G_,C_,Am],full)],[0,1,2,1,3,1,2,1])
cuts(('b6','b7')); sfx(boom(),0,.7); sfx(riser(1.0,100,300),w(0,'2')-1.0,.6); sfx(boom(),w(0,'2'),.9)
t=.5
while t<st: sfx(tick(),t,.55 if t<B['b2'] else .40,(-.25,.25)[int(t*2)%2]); t+=.5      # the clock runs until blood is back
sfx(whoosh(.7),w(1,'pull')-.4,.8); sfx(bell(740),w(1,'pull'),.16); sfx(ting(1900),w(2,'leg'),.30); sfx(ting(2100),w(2,'wrist'),.22); sfx(scan(DU['b4']-.3),B['b4']+.1,.55); beats(lambda t:1.4*t,w(3,'heart')-.5,1.2,.5); sfx(bell(784),w(3,'brain'),.2)
sfx(ting(2600),w(4,'mesh'),.28); [sfx(ting(2000+240*i),w(4,'opens')+i*.10,.20,(-.4,.4)[i%2]) for i in range(6)]; sfx(squish(),w(4,'grabs')-.05,.9); sfx(clack(.8),w(4,'grabs'),.7); sfx(boom(),w(4,'grabs'),.55)
su=w(5,'Suction'); sfx(switch(),su-.02,.8); sfx(suction(max(.6,w(6,'Out')-su)),su+.02,.75); sfx(riser(1.4,90,420),w(6,'Out')-1.4,.7); sfx(slurp(),w(6,'Out')+.02,1.0); sfx(whoosh(.6),w(6,'Out')-.05,.9); sfx(pop(260,.16),w(6,'Out')+.30,.8)
sfx(boom(),st,.9); shimmer(77,(0,4,7,12,16),.06,.13,st); sfx(filt(nz(1.7),100,900)*np.sin(pi*np.linspace(0,1,int(1.7*SR)))**.7*.6,st-.05,.8); beats(lambda t:1.2*t,st,1.8,.55)
q=w(7,'24'); [sfx(tick(),q-.30+i*.07,.35+.03*i) for i in range(12)]; sfx(bell(880),q+.5,.2); sfx(pop(600),B['b8']+.35,.35); sfx(pop(800),B['b8']+.8,.35)
[sfx(tick(),B['b9']+.2+i*.24-.004*i*i,.7,(-.3,.3)[i%2]) for i in range(10)]; sfx(power(1.6,260,50),w(8,'costs')-.1,.5); sfx(boom(),w(8,'costs'),.7)
for i,k in enumerate(('Face','Arm','Speech')): sfx(clack(.9+.1*i),w(9,k)-.05,.7); sfx(bell(n2(69-2*i),1.),w(9,k)-.03,.16)
ca=w(9,'Call'); sfx(boom(),ca,.8); [sfx(beep(f,1,.10),ca+.30+i*.13,.55) for i,f in enumerate((852,697,697))]; [sfx(beep(480,6,.03,.012),ca+.85+k*.5,.30) for k in range(2)]
sfx(horn(.35)*.5,w(10,'drive')-.25,.30); sfx(boom(),w(10,'drive')-.25,.5); sfx(boom(),w(10,'wait')-.25,.5); sfx(switch(),w(10,'Save')+.08,.8); shimmer(74,(0,4,7,12),.05,.12,w(10,'Save')+.08)
yo,fo=w(11,'you',1),w(11,'Follow'); shimmer(72,(0,4,7,12,16,19),.07,.10,B['b12']+.25); sfx(pop(520),w(11,'save')-.1,.4); sfx(pop(640),yo-.22,.4); sfx(pop(420,.14),yo+.55,.5); fol(fo-.10,.45); sfx(riser(1.2,140,500),T-1.25,.3)
