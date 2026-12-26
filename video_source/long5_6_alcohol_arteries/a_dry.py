MG,FG=.80,.60
bed(104,[(0,[Am,F_],hush),(w(0,'30')-.1,[Am,F_,C_,G_],drive),(S[1]-.05,[Am,F_,C_,G_],full),(S[2]-.05,[Am,F_],soft),(w(2,'dangerous')-.1,[Dm,Am],night),(S[3]-.05,[Am,F_,C_,G_],full),(S[4]-.05,[Dm,Am],drive),(w(4,'races')-.1,[F_,G_],drive),(S[5]-.05,[Am,F_,C_,G_],full),(S[6]-.05,[Dm,Am],night),(w(6,'finally')-.3,[F_,CM],dict(soft,br=.2)),(S[7]-.05,[Dm],hush),(S[8]-.05,[Dm,Am],drive),(S[9]-.05,[Dm,Em],slow),(S[10]-.05,[F_,CM],night),(S[11]-.05,[CM,Am,F_,G_],dict(soft,kick=.45,kp=(0,4))),(S[12]-.05,[C_,G_,Am,F_],full),(S[13]-.05,[Am,F_,C_,G_],full),(S[14]-.05,[F_,G_,C_,Am],up),(S[15]-.05,[Dm,Am],slow),(S[16]-.05,[F_,G_,C_,Am],up),(S[17]-.05,[Dm,F_],soft),(S[18]-.05,[CM,Am,F_,G_],dict(soft,kick=.5,kp=(0,4),bass=.5)),(S[19]-.05,[C_,G_,Am,F_],full),(S[20]-.05,[Am,F_,C_,G_],drive),(S[21]-.05,[Am,F_,C_,G_],drive),(S[22]-.05,[Am,F_],soft),(S[23]-.05,[Dm,Am],slow),(w(23,'Now')-.1,[F_,G_],full),(S[24]-.05,[Am,F_,C_,G_],full),(S[25]-.05,[F_,G_],up),(S[26]-.05,[C_,G_,Am,F_],up)],(0,2,1,3,4,3,1,2))
swipes(skip={'dk2','fc1','fc2','lw2','lw3','ch1'},quiet={'nt1','nt2','sc1','ph1','ph2','sz1','rm1'})
# ---- hook: the glass lands, amber turns clear
sfx(filt(nz(.10),300,2400)*np.exp(-42*X(.10))*1.5,w(0,'down')-.02,1.0); sfx(ting(1900),w(0,'down'),.55); sfx(boom(),w(0,'down'),.45); sfx(riser(1.0,140,520),w(0,'30')-1.0,.35); sfx(boom(),w(0,'30')-.03,.65); page(w(0,'30')); sfx(scan(1.1),w(0,'change')-.25,.65); shimmer(72,(0,4,7,12,16),.07,.12,w(0,'change'))
[P(w(1,k),480+90*i,.5,(-.3,.3)[i%2]) for i,k in enumerate(('liver','heart','sleep','brain'))]; sfx(scan(1.2),B['or1']+.1,.45); sfx(boom(),w(1,'Even')-.03,.45); sfx(bell(659),w(1,'cancer'),.14)
ticks(B['cd1']+.35,B['cd1']+2.3,14,.30); P(w(2,'tonight'),620); [P(w(2,'2')+.02*0+.055*i,440+26*i,.22,(-.4,.4)[i%2]) for i in range(14)]; sfx(boom(),w(2,'dangerous')-.05,.75); sfx(power(1.0,260,90),w(2,'dangerous')-.1,.45); page(w(2,'count')-.05)
def day(l,bad=False): sfx(boom(),S[l]-.05,.55); page(S[l]-.02); sfx(bell(988 if not bad else 392,1.2),S[l]+.10,.14)
for l,b_ in((3,0),(5,0),(7,1),(11,0),(13,0),(15,0),(18,0),(19,0),(24,0)): day(l,b_)
# ---- hour 1
sfx(scan(1.0),B['lv1']+.4,.4); ticks(B['br1']+.1,B['br1']+3.0,12,.40); [sfx(drip(760+60*i),B['br1']+.5+.8*i,.45,(-.3,.3)[i%2]) for i in range(3)]; sfx(pour(.8),B['cf1']-.1,.35); no(w(3,"won't")-.02); ticks(w(3,'Only'),B['cf1']+DU['cf1']-.05,14,.42); sfx(bell(784),w(3,'does'),.12)
[sfx(drip(1100+140*i),w(4,'turns')+.16*i,.34,(-.4,.4)[i%2]) for i in range(5)]; sfx(power(1.0,300,120),w(4,'called')+.05,.40); sfx(boom(),w(4,'toxic')-.04,.6); [sfx(zap(.22),w(4,'damage')-.05+.23*i,.40,(-.4,.4)[i%2]) for i in range(3)]; ticks(w(4,'races')-.05,w(4,'races')+1.6,16,.30); [sfx(pop(620+70*i),w(4,'races')+1.4+.14*i,.30,(-.3,.3)[i%2]) for i in range(6)]
# ---- day 1
[sfx(glug(),B['th1']+.35+.42*i,.55) for i in range(4)]; [sfx(drip(700+80*i),B['kd1']+.4+.55*i,.35,(-.3,.3)[i%2]) for i in range(5)]; no(w(5,'save')+.55); sfx(pour(1.6),w(5,'So')-.05,.55)
hb('nt1',1.62,.62); hb('nt2',1.02,.45); sfx(filt(nz(3.0),150,700)*np.sin(pi*X(3.0)/3.0)*.35,B['nt1']+.2,.35); sfx(power(1.2,420,200),w(6,'finally')-.1,.28); ding(w(6,'break')-.04,.11)
# ---- days 2 and 3
sfx(riser(1.4,120,420),w(7,'2')-1.3 if w(7,'2')-1.3>S[7] else S[7],.38); [sfx(beep(660,2),w(7,'part')-.05+.34*i,.22) for i in range(2)]
sfx(clack(.45),w(8,'brake')-.04,.85); sfx(filt(nz(.5),700,4200)*np.exp(-6*X(.5))*.5,w(8,'brake')-.02,.55); sfx(rumble(2.0)*.6,w(8,'push')-.1,.32); sfx(clack(.7),w(8,'away')-.03,.7); sfx(whoosh(.5),w(8,'away')-.15,.6); sfx(rumble(DU['pd1']+B['pd1']-w(8,'still')+.4),w(8,'still')-.4,.45); sfx(riser(1.6,120,560),w(8,'still')-.6,.50)
[P(w(9,k),500+70*i,.45) for i,k in enumerate(('shaky','sweating','bad'))]; [sfx(zap(rng.uniform(.18,.42)),B['sz1']+t,.52,rng.uniform(-.6,.6)) for t in np.sort(rng.uniform(.1,DU['sz1']-.4,15))]; sfx(boom(),w(9,'seizures')-.05,.9); sfx(boom(),w(9,'kill')-.05,.8); [sfx(beep(660,2),w(9,'kill')-.05+.36*i,.24) for i in range(3)]
sfx(clack(.45),w(10,"don't")-.03,.7); sfx(bell(784),w(10,'doctor')-.04,.15); [P(w(10,k),620+90*i,.42) for i,k in enumerate(('free','private','day'))]; [sfx(beep(f,1,.07,.02),B['ph2']+.55+.10*i,.12) for i,f in enumerate((941,852,770,697,770,852,941,697))]
# ---- week 1
sfx(scan(1.4),B['rm1']+.2,.35); sfx(power(1.0,460,170),w(11,'cut')-.1,.38); [P(w(11,'two')+.12*i,560+60*i,.40) for i in range(2)]; sfx(riser(1.0,200,620),w(12,'come')-.9,.32); ding(w(12,'come')-.03,.12); [P(w(12,'7')+.10*i,470+42*i,.36,(-.4,.4)[i%2]) for i in range(7)]; sfx(bell(988),w(12,'7')+.75,.16)
# ---- week 2
sfx(pour(.9),B['wn1']+.25,.45); [sfx(ting(2100+200*i),w(13,'two')+.10*i,.30) for i in range(2)]; ticks(w(13,'skipped')-.05,w(13,'3,500')+.45,18,.34); sfx(bell(880),w(13,'3,500')+.45,.20); [sfx(squish(),w(13,'12')-.10+.085*i,.42,(-.5,.5)[i%2]) for i in range(12)]; ding(w(13,'cheeseburgers'),.12)
sfx(bell(1047,1.6),w(14,'halfway')-.04,.20); fol(w(14,'follow')-.10,.45); [P(w(14,"you're",2)-.05+.10*i,480+60*i,.36,(-.4,.4)[i%2]) for i in range(5)]; crowd(w(14,'alone')-.2,1.6,.35)
# ---- the liver
sfx(boom(),w(15,'big')-.05,.6); [sfx(squish(),w(15,'fat')-.1+.16*i,.46,(-.4,.4)[i%2]) for i in range(9)]; sfx(power(1.2,300,150),w(15,'swells')-.1,.35); sfx(riser(1.3,160,640),w(16,'comeback')-1.2,.45); sfx(boom(),w(16,'comeback')-.03,.65); [sfx(pop(560+45*i),w(16,'clear')-.1+.12*i,.32,(-.4,.4)[i%2]) for i in range(10)]; ding(w(16,'2')-.04,.17)
P(w(17,'Fat'),620); ding(w(17,'Fat'),.10); no(w(17,'scars')-.05); sfx(filt(nz(1.2),180,900)*np.sin(pi*X(1.2)/1.2)*.35,w(17,'scars'),.4); shimmer(69,(0,4,7,12),.09,.13,w(17,'more')-.05)
# ---- the brain
sfx(scan(1.5),B['cx1']+.2,.45); sfx(riser(1.6,150,480),w(18,'thicker')-1.4,.38); shimmer(72,(0,4,7,11,16),.10,.13,w(18,'thicker')-.05); sfx(bell(988),w(18,'first')-.04,.18)
# ---- day 30
ticks(w(19,'94')-.2,w(19,'94')+.8,16,.34); sfx(bell(880),w(19,'94')+.8,.16); P(w(19,'47'),380,.5); sfx(power(1.1,480,190),w(20,'lower')-.1,.38); sfx(bell(988),w(20,'lower'),.16); sfx(power(1.1,460,170),w(20,'dropped')-.1,.38); sfx(bell(1175),w(20,'dropped')+.1,.16)
sfx(power(.9,430,200),w(21,'42')-.1,.40); sfx(bell(880),w(21,'42'),.17); sfx(power(1.1,430,140),w(21,'74')-.1,.44); sfx(bell(1047),w(21,'74'),.18); sfx(boom(),w(21,'nothing')-.05,.55); no(w(21,'nothing')-.03); P(w(22,'perfect'),420); sfx(boom(),w(22,'one')-.05,.5); ding(w(22,'one'),.13)
sfx(power(1.0,280,110),w(23,'raises')-.1,.40); [sfx(thump(48,1),w(23,'7')+.06+.20*i,.62) or P(w(23,'7')+.08+.20*i,380+34*i,.36,(-.3,.3)[i%2]) for i in range(7)]; sfx(bell(523),w(23,'half')-.05,.15); ding(w(23,'Now')-.04,.18)
# ---- day 31
sfx(riser(1.0,140,460),w(24,'day')-1.0,.30); P(w(24,'6'),560); [P(w(24,'4')-.42+.06*i,420+30*i,.30,(-.3,.3)[i%2]) for i in range(4)]; [P(w(24,'3')-.40+.06*i,560+40*i,.34,(-.3,.3)[i%2]) for i in range(3)]; ding(w(24,'3'),.12)
sfx(clack(.4),w(25,'hit')+.10,1.0); sfx(boom(),w(25,'hit')+.12,.7); sfx(scan(1.2),w(25,'hit')+.15,.45); sfx(boom(),w(26,'zero')-.03,.6); ding(w(26,'counts')-.04,.15); sfx(pop(520,.12),w(26,'Put')-.05,.45); [sfx(clack(1.7),w(26,'Put')+.30+.085*i,.32) for i in range(5)]
sfx(pop(900),S[27]-.06,.4); crowd(w(27,'cheer')-.35,3.0,.62); fol(w(27,'follow')-.10,.45); sfx(scan(1.0),B['nx1']-.1,.4); sfx(riser(1.5,140,520),w(27,'exact')-1.4,.42); sfx(boom(),w(27,'exact')-.04,.65); hb('nx1',1.3,.35)
