# on-screen graphics for "30 Days Without Alcohol". python3 v_dry.py out.png t1 t2 ... | full out.png t | seg k n
from kitD import *
G2=(.20,.92,.50)
STG=[(S[3]-.04,'HOUR 1',0),(S[5]-.04,'DAY 1',1),(S[7]-.04,'DAYS 2-3',3),(S[11]-.04,'DAY 7',7),(S[13]-.04,'DAY 14',14),(S[15]-.04,'WEEKS 2-3',21),(S[18]-.04,'MONTH 1',27),(S[19]-.04,'DAY 30',30),(S[24]-.04,'DAY 31',31)]
HUDX=S[26]-.1
def hud_(c,ta):      # day card, top left, with thirty small cells
    if ta<STG[0][0]+1.35 or ta>HUDX: return
    k=mx(i for i,(a,_,_) in enumerate(STG) if ta>=a); a,s,d=STG[k]; p=STG[k-1][2] if k else 0; al=sm(ta,STG[0][0]+1.35,STG[0][0]+1.6)*(1-sm(ta,HUDX-.25,HUDX))*(1 if k==0 else sm(ta,a+1.30,a+1.55))
    if k and ta<a+1.30: al=1-sm(ta,a-.05,a+.10)
    if al<=0: return
    if ta<a+.10 and k: s,d=STG[k-1][1],p
    bad=s=='DAYS 2-3'; card(c,48,40,430,138,al,26); font(c,58); txt(c,s,263,106,58,RED if bad else YEL,al,'c',0,mw=390); g=lerp(p,d,sm(ta,a+1.3,a+1.9)) if k else d
    for j in range(30): x=78+j*12.6; rr(c,x,132,9.4,22,3); on_=j<g; c.set_source_rgba(*((RED if j in(1,2) else GRN) if on_ else (.32,.38,.48)),al*(1 if on_ else .55)); c.fill()
def header(c,ta):      # big stage name when a new day begins
    for a,s,_ in STG:
        q=ta-a
        if 0<=q<1.42: o=1-sm(q,1.18,1.42); col=RED if s=='DAYS 2-3' else WHT; z=132; font(c,z); L=tw(c,s); pop(c,s,86+L/2,190,z,col,a,ta,o,ol=24); c.set_source_rgba(*(RED if col==RED else YEL),o); c.rectangle(88,222,(L-8)*sm(q,.08,.42),13); c.fill()
def comment(c,x,y,ww,s,a,ta,al=1,ph='Add a comment...',spd=.085):      # comment box that types
    q=back((ta-a)/.22) if ta>a else 0
    if q<=0 or al<=0: return
    c.save(); c.translate(x,y); c.scale(q,q); rr(c,-ww/2,-88,ww,176,40); c.set_source_rgba(1,1,1,.97*al); c.fill(); c.new_path(); c.arc(-ww/2+100,0,54,0,7); c.set_source_rgba(*BLU,al); c.fill(); person(c,-ww/2+100,8,68,WHT,al,1); k=int(mx(0,(ta-a-.35)/spd)); u=s[:k]; txt(c,u or ph,-ww/2+182,32 if u else 16,92 if u else 46,(.05,.08,.14) if u else (.50,.54,.60),al,'l',0,'Black' if u else 'Bold')
    if u and (ta*2.4)%1<.55: font(c,92); c.rectangle(-ww/2+190+tw(c,u),-44,6,86); c.set_source_rgba(.05,.08,.14,al); c.fill()
    c.restore()
def grp(n,ids,t): P_=[at(n,f'p{i}',t) for i in ids]; return sum(p[0] for p in P_)/len(P_),min(p[1] for p in P_)
def down(c,x,y,p,ttl,big,col,ta,a,al,ww=640):      # bar that shrinks to p of its length
    o=sm(ta,a-.45,a-.2)*al
    if o<=0: return
    card(c,x,y,ww,250,o,34,al=.88); txt(c,ttl,x+ww/2,y+62,42,LAB,o,'c',0,'Bold',mw=ww-60); q=sm(ta,a,a+.6); L=ww-90; rr(c,x+45,y+92,L,42,21); c.set_source_rgba(1,1,1,.18*o); c.fill(); rr(c,x+45,y+92,mx(42,L*(1-p*q)),42,21); c.set_source_rgba(*lerp3(RED,col,q),o); c.fill(); pop(c,big,x+ww/2,y+216,76,col,a+.15,ta,o,ol=0,mw=ww-60)
BPM=lambda a,b,r0,r1,t:0
def overlay(c,n,t,d,ta):
    end=1-sm(t,d-.14,d); x_=1470
    # ================= hook
    if n=='dk1':
        pop(c,'YOUR LAST DRINK',430,300,96,WHT,-1,ta,1-sm(ta,w(0,'30')-.28,w(0,'30')-.12),ol=22,mw=700,beat=w(0,'last')); pop(c,'NO ALCOHOL',430,270,92,WHT,w(0,'30')-.12,ta,end,ol=22,mw=700); pop(c,'30 DAYS',430,430,170,YEL,w(0,'30')-.08,ta,end,ol=28,mw=720)
    if n=='dk2': pop(c,'YOUR BODY',430,330,104,WHT,B[n]+.05,ta,end,ol=22,mw=640); pop(c,'CHANGES',430,460,140,TEAL,w(0,'change')-.10,ta,end,ol=26,mw=660)
    if n=='or1':
        L=[('liver','LIVER',ORG),('heart','HEART',RED),('sleep','SLEEP',BLU),('brain','BRAIN',PNK)]; e=[w(1,k)-.06 for k,_,_ in L]+[w(1,'Even')-.06]
        for k,(kw,s,col) in enumerate(L):
            if e[k]<ta<e[k+1]+.02: o=1-sm(ta,e[k+1]-.10,e[k+1]); pop(c,'YOUR',400,430,88,WHT,e[k],ta,o,ol=20); pop(c,s,400,580,168,col,e[k]+.03,ta,o,ol=26,mw=640)
        for k,(kw,s,col) in enumerate(L): q=back((ta-e[k]-.15)/.2) if ta>e[k]+.15 else 0; q>0 and (disc(c,1560,250+k*150,52*q,(.03,.06,.12),.92*end,col,6),(heart if k==1 else (lambda c,x,y,s,**z:moon(c,x+4,y,s*.42,BLU,end)) if k==2 else (lambda c,x,y,s,**z:txt(c,'LB'[k==3],x,y+20,58,col,end)))(c,1560,250+k*150,56*q) if k in(1,2) else txt(c,s[0],1560,272+k*150,62*q,col,end),txt(c,s,1636,268+k*150,52,WHT,end*min(1,q),'l',14))
        a=e[4]; pop(c,'EVEN CANCER',400,470,104,WHT,a,ta,end,ol=22,mw=680); pop(c,'SIGNALS',400,600,140,YEL,a+.12,ta,end,ol=26,mw=680)
    if n=='cd1':
        a=[w(2,'tonight')-.08,w(2,'biggest')-.08,w(2,'2')-.08,w(2,'part')-.25,w(2,'dangerous')-.08,w(2,"let's")-.06]
        o=1-sm(ta,a[1]-.15,a[1]); pop(c,'STARTS',300,470,88,WHT,B[n]+.35,ta,o,ol=20); pop(c,'TONIGHT',300,590,118,YEL,a[0],ta,o,ol=24,mw=520)
        o=1-sm(ta,a[3]-.15,a[3]); pop(c,'BIGGEST',310,430,104,WHT,a[1],ta,o,ol=24,mw=540); pop(c,'CHANGE',310,540,104,WHT,a[1]+.08,ta,o,ol=24,mw=540); pop(c,'2 WEEKS',310,680,130,YEL,a[2],ta,o,ol=28,mw=560)
        o=1-sm(ta,a[5]-.15,a[5]); pop(c,'THIS PART',290,500,88,WHT,a[3],ta,o,ol=20); pop(c,'CAN BE',290,600,88,WHT,a[4]-.35,ta,o,ol=20); pop(c,'DANGEROUS',275,720,96,RED,a[4],ta,o,ol=24,mw=480)
        pop(c,"LET'S",300,500,96,WHT,a[5],ta,end,ol=20); pop(c,'COUNT',300,630,140,G2,w(2,'count')-.06,ta,end,ol=26,mw=540)
    # ================= hour 1
    if n=='lv1': lab(c,n,'liver',-560,-40,'YOUR LIVER',w(3,'liver')-.05,E_(n)+.2,ta,ORG,sz=56)
    if n=='br1':
        a=w(3,'roughly')-.10; pop(c,'ABOUT',1530,330,72,WHT,a,ta,end,ol=18); pop(c,'1 DRINK',1530,460,130,YEL,w(3,'one')-.06,ta,end,ol=26,mw=620); pop(c,'AN HOUR',1530,580,110,WHT,w(3,'hour')-.08,ta,end,ol=24,mw=620); src(c,'Varies from person to person',.85*sm(ta,a+.5,a+.8)*end); pop(c,"IT'S SLOW",350,430,96,WHT,w(3,'slow')-.06,ta,end,ol=22,mw=560)
    if n=='cf1':
        a=w(3,"won't")-.05; x,y=at(n,'mug',t); q=back((ta-a)/.2) if ta>a else 0; o=1-sm(ta,w(3,'Only')-.12,w(3,'Only')+.05); pop(c,'COFFEE',400,400,120,WHT,w(3,'coffee')-.08,ta,o,ol=24); pop(c,"WON'T HELP",400,520,104,RED,a,ta,o,ol=22,mw=640)
        if q>0 and o>0: c.save(); c.translate(x,y+10); c.scale(q,q); cross(c,0,0,330,RED,.92*o); c.restore()
        a=w(3,'Only')-.05; pop(c,'ONLY TIME',400,430,124,YEL,a,ta,end,ol=26,mw=660); pop(c,'DOES',400,560,124,YEL,w(3,'does',0)-.06,ta,end,ol=26)
    if n=='ce1':
        o=1-sm(ta,w(4,'turns')-.15,w(4,'turns')+.02); pop(c,'AT FIRST',1500,260,84,WHT,B[n]+.05,ta,o,ol=22); pop(c,'IT GETS WORSE',1420,380,112,RED,w(4,'worse')-.08,ta,o,ol=26,mw=860)
        lab(c,n,'eth',-420,-230,'ALCOHOL',w(4,'turns')-.02,w(4,'toxic')-.02,ta,BLU,sz=54); lab(c,n,'ace',430,-250,'ACETALDEHYDE',w(4,'called')+.12,E_(n),ta,RED,sz=58); chip(c,1500,870,'TOXIC',dt(ta,w(4,'toxic')-.05,.22),RED,sz=64,al=end)
    if n=='ce2':
        r_=w(4,'races')-.10; o=1-sm(ta,r_-.15,r_); lab(c,n,'nuc',420,-280,'CELL DAMAGE',w(4,'damage')-.05,r_-.05,ta,RED,sz=62); pop(c,'YOUR LIVER',W2,250,90,WHT,r_,ta,end,ol=24); pop(c,'RACES TO BREAK IT DOWN',W2,370,104,G2,r_+.25,ta,end,ol=26,mw=1500); lab(c,n,'act',-420,-120,'BROKEN DOWN',r_+1.5,E_(n)-.1,ta,G2,sz=50)
    # ================= day 1
    if n=='th1': pop(c,'WAKING UP',1500,430,84,WHT,B[n]+1.0,ta,end,ol=20); pop(c,'THIRSTY',1500,570,140,TEAL,w(5,'thirsty')-.08,ta,end,ol=26,mw=680)
    if n=='kd1':
        a=w(5,'hormone')-.10; b=w(5,'save')-.10; s_=w(5,'So')-.05; o=1-sm(ta,s_-.12,s_+.05); lab(c,n,'kidL',480,-90,'KIDNEYS',w(5,'kidneys')-.05,E_(n)-.1,ta,ORG,sz=58)
        k=sm(ta,a,a+.22)*o
        if k>0: card(c,80,330,620,250,k,34,al=.90); txt(c,'HORMONE SAYS',390,400,46,LAB,k,'c',0,'Bold'); pop(c,'SAVE WATER',390,500,88,TEAL,a+.10,ta,k,ol=0,mw=560); z=b+.10; q=back((ta-z)/.2) if ta>z else 0; q>0 and (c.save(),c.translate(390,455),c.scale(q,q),cross(c,0,0,250,RED,.92*k),c.restore(),pop(c,'BLOCKED BY ALCOHOL',390,650,54,RED,z+.05,ta,k,ol=18,mw=640))
        pop(c,'WATER',320,390,116,WHT,s_+.02,ta,end,ol=24); pop(c,'LET GO',320,520,124,BLU,w(5,'let')-.06,ta,end,ol=26,mw=560); up3(c,320,590,270,ta,s_,BLU,sm(ta,s_,s_+.2)*end,3,86,90,1.2)
    if n in('nt1','nt2'):
        a0=B['nt1']; br=w(6,'finally')-.35; ph=lambda x:1.62*(x-a0) if x<br else 1.62*(br-a0)+1.02*(x-br); k=sm(ta,w(6,'heart')-.1,w(6,'heart')+.15)*(1-sm(ta,E_('nt2')-.14,E_('nt2'))); sl=ta>br; col=G2 if sl else RED; X,Y,A,Hh=1230,120,620,300; card(c,X,Y,A,Hh,k,34,al=.88); txt(c,'HEART RATE',X+44,Y+66,42,LAB,k,'l',0,'Bold'); txt(c,'SLOWER' if sl else 'FASTER',X+A-44,Y+66,46,col,k*(1 if sl else sm(ta,w(6,'faster')-.1,w(6,'faster')+.1)),'r',0); c.save(); rr(c,X+10,Y+80,A-20,Hh-90,20); c.clip(); ecg(c,X+30,X+A-40,Y+232,104,ph,ta,2.4,col,k); c.restore()
    if n=='nt1': pop(c,'NO REST',330,470,120,WHT,w(6,"wasn't")-.06,ta,1-sm(ta,w(6,'drinking')-.15,w(6,'drinking')),ol=24,mw=560); chip(c,330,470,'DRINKING BEFORE BED',dt(ta,w(6,'drinking')-.05,.22),ORG,sz=44,al=1); pop(c,'FASTER',330,620,130,RED,w(6,'faster')-.06,ta,end,ol=26,mw=560); pop(c,'FOR HOURS',330,740,100,WHT,w(6,'hours')-.06,ta,end,ol=22,mw=560)
    if n=='nt2': pop(c,'TONIGHT',330,510,96,WHT,B[n]+.03,ta,end,ol=22); pop(c,'A BREAK',330,640,140,G2,w(6,'break')-.10,ta,end,ol=26,mw=580)
    # ================= days 2 and 3
    if n=='cd2': pop(c,'WATCH',290,520,120,WHT,w(7,'part')-.10,ta,end,ol=24,mw=500); pop(c,'THIS PART',290,640,96,RED,w(7,'part'),ta,end,ol=22,mw=500); pop(c,'!',290,620,260,RED,w(7,'2')-.05,ta,(1-sm(ta,w(7,'part')-.2,w(7,'part')-.1)),ol=30)
    if n=='pd1':
        b,g,tk,aw,st=w(8,'brake')-.06,w(8,'gas')-.06,w(8,'Take')-.05,w(8,'away')-.06,w(8,'gas',1)-.06; lab(c,n,'brake',-560,-260,'ALCOHOL = BRAKE',b,w(8,'So')+.1,ta,BLU,sz=60); lab(c,n,'gas',470,-320,'BRAIN PUSHES THE GAS',w(8,'push')-.05,tk-.1,ta,ORG,sz=54)
        o=1-sm(ta,st-.25,st-.08); pop(c,'BRAKE',1500,330,120,BLU,tk,ta,o,ol=24); pop(c,'GONE',1500,460,140,WHT,aw,ta,o,ol=26); pop(c,'THE GAS IS',1500,330,96,WHT,st-.05,ta,end,ol=22,mw=640); z=1+.05*math.sin(ta*16); c.save(); c.translate(1500,480); c.scale(z,z); pop(c,'STILL ON',0,0,150,RED,w(8,'still')-.05,ta,end,ol=28,mw=660); c.restore()
    if n=='hd1':
        L=[('SHAKY HANDS','shaky'),('SWEATING','sweating'),('BAD SLEEP','bad')]
        for k,(s,kw) in enumerate(L): a=w(9,kw)-.06; pop(c,s,1500,330+k*130,92,(YEL if ta<(w(9,L[k+1][1]) if k<2 else 1e9) else WHT),a,ta,end,ol=22,mw=640)
    if n=='sz1':
        pop(c,'HEAVY DAILY DRINKERS',335,400,60,WHT,w(9,'heavy')-.08,ta,end,ol=20,mw=590); pop(c,'SEIZURES',335,530,120,YEL,w(9,'seizures')-.06,ta,end,ol=26,mw=590); pop(c,'IT CAN KILL',335,650,96,RED,w(9,'kill')-.30,ta,end,ol=24,mw=590)
    if n=='ph1':
        a=w(10,"don't")-.06; pop(c,"DON'T STOP",W2,170,96,WHT,a,ta,end,ol=24); pop(c,'ALONE',W2,300,140,RED,w(10,'alone')-.06,ta,end,ol=28); zcross(c,1290,860,'DOCTOR FIRST',w(10,'doctor')-.08,ta,True,72,WHT) if end>.5 else 0
    if n=='ph2':
        a=w(10,'Or')+.05; k=sm(ta,a,a+.22)*end; nu=w(10,'number')-.25; card(c,1110,150,750,520,k,40,al=.93); txt(c,'SAMHSA NATIONAL HELPLINE (US)',1485,226,36,LAB,k,'c',0,'Bold',mw=680); pop(c,'1-800-662-4357',1485,350,96,YEL,nu,ta,k,ol=0,mw=690)
        for j,(s,kw,jj) in enumerate((('FREE','free',0),('PRIVATE','private',0),('24/7','day',0))): q=back((ta-w(10,kw)+.06)/.2) if ta>w(10,kw)-.06 else 0; x=1235+j*250; q>0 and (disc(c,x,480,46*q,GRN,k),tick(c,x,480,50*q,(.02,.10,.05),k,.24),txt(c,s,x,590,42,WHT,k*min(1,q),'c',0))
        txt(c,'Outside the US? Call your doctor or local health line.',1485,640,27,LAB,k*.95,'c',0,'Bold',mw=700)
    # ================= day 7
    if n=='rm1':
        a=w(11,'sleep')-.06; k=sm(ta,a,a+.25)*end; X,Y,A,Hh=1120,90,740,330; card(c,X,Y,A,Hh,k,34,al=.90); cut=w(11,'cut')-.1; q=sm(ta,cut,cut+.6); txt(c,'ONE NIGHT OF SLEEP',X+44,Y+66,40,LAB,k,'l',0,'Bold'); x0,x1=X+44,X+A-44; y=Y+110; rr(c,x0,y,x1-x0,96,18); c.set_source_rgba(.13,.22,.42,k); c.fill()
        for j,(u,v) in enumerate(((.20,.05),(.41,.09),(.63,.13),(.86,.20))): ww=(x1-x0)*v*(1-(.75 if j<2 else .35)*q); xc=x0+(x1-x0)*(u-.02); rr(c,xc-ww/2,y,ww,96,8); c.set_source_rgba(*PNK,k); c.fill()
        c.rectangle(x0,y+124,34,34); c.set_source_rgba(*PNK,k); c.fill(); txt(c,'REM (DREAM SLEEP)',x0+52,y+153,38,WHT,k,'l',0,'Bold'); pop(c,'2 DRINKS',400,470,120,YEL,w(11,'two')-.06,ta,end,ol=24,mw=640); pop(c,'CUT REM SLEEP',400,590,88,PNK,cut,ta,end,ol=22,mw=680)
    if n=='pp1':
        a=w(12,'7')-.10; pop(c,'REM CAN COME BACK',W2,170,96,G2,w(12,'come')-.10,ta,1-sm(ta,w(12,'In')-.05,w(12,'In')+.15),ol=24); pop(c,'7 IN 10',W2,210,170,YEL,a,ta,end,ol=30); pop(c,'SAID THEY SLEPT BETTER',W2,320,80,WHT,w(12,'slept')-.10,ta,end,ol=22); src(c,'Survey of people who took a month off, self-reported. University of Sussex, 2018',.85*sm(ta,w(12,'In'),w(12,'In')+.3)*end)
    # ================= day 14
    if n=='wn1': pop(c,'2 GLASSES',430,480,112,WHT,w(13,'two')-.06,ta,end,ol=24,mw=680); pop(c,'A NIGHT',430,600,112,WHT,w(13,'night')-.30,ta,end,ol=24,mw=680)
    if n=='bg1': a=w(13,'skipped')-.10; pop(c,'SKIPPED',400,340,84,WHT,a,ta,end,ol=20); count(c,400,480,150,0,3500,a+.1,w(13,'3,500')+.45,ta,end,YEL,step=50,mw=620); pop(c,'CALORIES',400,580,90,WHT,w(13,'calories')-.06,ta,end,ol=20); pop(c,'= 12',400,740,130,G2,w(13,'12')-.08,ta,end,ol=26); pop(c,'CHEESEBURGERS',400,830,70,G2,w(13,'cheeseburgers')-.06,ta,end,ol=20,mw=640)
    if n=='cd3':
        h=w(14,'halfway')-.08; f=w(14,'follow')-.10; k=sm(ta,h-.45,h-.2)*end; card(c,1130,(300 if ta<f-.1 else lerp(300,230,sm(ta,f-.1,f+.15))),760,(440 if ta<f-.1 else lerp(440,640,sm(ta,f-.1,f+.15))),k,40,al=.90)
        o=1-sm(ta,f-.25,f-.08); pop(c,'ALMOST',1510,430,100,WHT,h-.3,ta,o,ol=22); pop(c,'HALFWAY',1510,570,140,G2,h,ta,o,ol=26,mw=680); pop(c,'COUNTING DAYS TOO?',1510,700,64,WHT,w(14,'counting')-.1,ta,o,ol=18,mw=680)
        subscribe(c,1510,330,f,ta,end,.92); al_=w(14,"you're",2)-.10
        for j,(s,col) in enumerate((('DAY 3',BLU),('DAY 9',ORG),('YOU',YEL),('DAY 22',PNK),('DAY 30',G2))): a=al_+.10*j if j!=2 else al_-.25; q=back((ta-a)/.22) if ta>a else 0; x=1210+j*150; q>0 and (person(c,x,570+(-14 if j==2 else 0)+8*math.sin(ta*4+j),(170 if j==2 else 140)*q,col,end),txt(c,s,x,700,34,WHT,end*min(1,q),'c',12))
        pop(c,"YOU'RE NOT ALONE",1510,820,78,WHT,w(14,'alone')-.30,ta,end,ol=22,mw=720)
    # ================= the liver
    if n=='lw1': pop(c,'THE BIG ONE',430,560,110,YEL,w(15,'big')-.06,ta,end,ol=24,mw=680); lab(c,n,'right',160,-250,'YOUR LIVER',w(15,'liver')-.08,E_(n)+.1,ta,ORG,sz=54)
    if n=='fc1': pop(c,'HEAVY DRINKING',W2,190,96,WHT,w(15,'Drink')-.06,ta,end,ol=26); pop(c,'FAT BUILDS UP',W2,320,130,YEL,w(15,'fat')-.10,ta,end,ol=30)
    if n=='lw2': pop(c,'PALE',360,480,140,WHT,w(15,'pale')-.08,ta,end,ol=26); pop(c,'SWOLLEN',360,630,120,ORG,w(15,'swells')-.10,ta,end,ol=26,mw=600)
    if n=='fc2': pop(c,'THE COMEBACK',W2+80,230,124,G2,w(16,'comeback')-.10,ta,1-sm(ta,w(16,'When')-.1,w(16,'When')+.08),ol=30); pop(c,'HEAVY DRINKERS STOPPED',W2+80,190,84,WHT,w(16,'heavy')-.10,ta,end,ol=26,mw=1060); pop(c,'FAT CLEARS OUT',W2+80,320,124,G2,w(16,'clear')-.10,ta,end,ol=30)
    if n=='lw3': a=w(16,'2')-.08; pop(c,'JUST',360,400,84,WHT,w(16,'just')-.06,ta,end,ol=20); pop(c,'2 TO 3',360,550,160,YEL,a,ta,end,ol=28); pop(c,'WEEKS',360,690,130,YEL,w(16,'weeks')-.06,ta,end,ol=26); src(c,'Heavy drinkers whose liver was not scarred yet. Thomes et al., 2021 (review)',.85*sm(t,.2,.5)*end)
    if n=='sc1':
        f,sc_,e_=w(17,'Fat')-.06,w(17,'scars')-.30,w(17,'earlier')-.10; o=1-sm(ta,e_-.18,e_-.02)
        for a,y,s1,ok in((f,296,'FAT CAN LEAVE',True),(sc_,446,"SCARS USUALLY DON'T",False)):
            if ta>a and o>0: k=sm(ta,a,a+.15)*o; rr(c,430,y-94,1060,130,40); c.set_source_rgba(.02,.04,.09,.82*k); c.fill(); q=back((ta-a)/.2); disc(c,520,y-28,46*q,GRN if ok else RED,o); (tick if ok else cross)(c,520,y-28,52*q,(.02,.10,.05) if ok else WHT,o); pop(c,s1,1010,y,80,WHT if ok else YEL,a+.03,ta,o,ol=0,mw=840)
        k=sm(ta,e_,e_+.15)*end
        if k>0: rr(c,330,196,1260,250,46); c.set_source_rgba(.02,.04,.09,.84*k); c.fill(); pop(c,'THE EARLIER THE BREAK',W2,296,88,WHT,e_,ta,end,ol=0,mw=1160); pop(c,'THE MORE IT HEALS',W2,406,96,G2,w(17,'more')-.08,ta,end,ol=0,mw=1160)
    # ================= the brain
    if n=='cx1':
        r_,ou,th_,fa,f1=w(18,'rebuilding')-.08,w(18,'outer')-.05,w(18,'thicker')-.08,w(18,'fastest')-.06,w(18,'first')-.06; o=1-sm(ta,ou-.2,ou-.05); pop(c,'YOUR BRAIN IS',440,450,88,WHT,B[n]+.25,ta,o,ol=22,mw=660); pop(c,'REBUILDING',440,580,120,PNK,r_,ta,o,ol=26,mw=700); chip(c,440,740,'RECOVERING FROM ADDICTION',dt(ta,w(18,'recovering')-.05,.22),ORG,sz=40,al=o) if 0 else 0
        x1=1500; lab(c,n,'top',520,60,'OUTER LAYER',ou,th_+.6,ta,YEL,sz=58); o=1-sm(ta,fa-.2,fa-.05); pop(c,'GROWS',x1,470,96,WHT,w(18,'grew')-.06,ta,o,ol=22); pop(c,'THICKER',x1,610,140,YEL,th_,ta,o,ol=26,mw=640); pop(c,'FASTEST IN THE',x1,470,78,WHT,fa,ta,end,ol=20,mw=660); pop(c,'1ST MONTH',x1,610,136,G2,f1,ta,end,ol=26,mw=660); src(c,'In people recovering from alcohol addiction. Change drawn larger than real. Study in Alcohol, 2024',.88*sm(ta,ou,ou+.3)*end)
    # ================= day 30
    if n=='pp2':
        x,y=grp(n,range(0,94,9),t); x2,y2=grp(n,range(94,141,6),t); a,b=w(19,'94')-.06,w(19,'47')-.06; pop(c,'94 STOPPED',mx(420,x),y-60,104,G2,a,ta,end,ol=26); x2=min(1560,x2); pop(c,'47 KEPT',x2,y2-150,88,RED,b,ta,end,ol=24); pop(c,'DRINKING',x2,y2-62,88,RED,b+.12,ta,end,ol=24); src(c,'Mehta et al., BMJ Open, 2018. Moderate to heavy drinkers, one month.',.85*end)
    if n=='ar1':
        down(c,110,250,.12,'BLOOD PRESSURE','LOWER',G2,ta,w(20,'lower')-.05,end); down(c,110,540,.26,'INSULIN RESISTANCE','ABOUT A QUARTER LOWER',G2,ta,w(20,'dropped')-.05,end); chip(c,430,880,'EARLY STEP TOWARD TYPE 2 DIABETES',dt(ta,w(20,'early')-.05,.22),ORG,sz=36,al=end); src(c,'Mehta et al., BMJ Open, 2018. Average of 94 people. Bars not to scale.',.85*end)
    if n=='tu1':
        k_=w(21,'group')-.35; o=1-sm(ta,k_-.15,k_)
        for j,(s,v,kw,col) in enumerate((('GROWTH SIGNAL 1','−42%','42',PNK),('GROWTH SIGNAL 2','−74%','74',G2))):
            x,y=at(n,f't{j}',t); x=(mx(262,x-470),min(1650,x+470))[j]; pop(c,s,x,360,46,LAB,w(21,'growth')-.08+.2*j,ta,o,ol=16,wt='Bold'); a=w(21,kw)-.08; pop(c,v,x,500,142,col,a,ta,o,ol=30); ta>a and arrow(c,x,640,90,130*sm(ta,a,a+.3),col,o)
        pop(c,'KEPT DRINKING?',W2,150,96,WHT,k_,ta,end,ol=24); pop(c,'NO REAL CHANGE',W2,290,130,RED,w(21,'nothing')-.10,ta,end,ol=28); src(c,'Mehta et al., BMJ Open, 2018. Signals: VEGF and EGF.',.85*end)
    if n=='pp3':
        a,b,m_=w(22,'perfect')-.10,w(22,'picked')-.10,w(22,'one')-.08; pop(c,'NOT A PERFECT STUDY',W2+80,190,88,WHT,a,ta,1-sm(ta,b-.15,b),ol=24,mw=1080); pop(c,'PEOPLE PICKED THEIR GROUP',W2+80,190,84,YEL,b,ta,1-sm(ta,m_-.25,m_-.05),ol=24,mw=1080); pop(c,'ONLY',W2,170,96,WHT,m_-.15,ta,end,ol=24); pop(c,'1 MONTH',W2,310,150,G2,m_,ta,end,ol=30)
    if n=='cs1':
        a=w(23,'7')-.06; f=w(23,'Fewer')-.08; o=1-sm(ta,f-.22,f-.05); pop(c,'WHY IT MATTERS',430,470,92,WHT,B[n]+.15,ta,1-sm(ta,w(23,'raises')-.1,w(23,'raises')+.05),ol=22,mw=700); pop(c,'ALCOHOL RAISES',430,440,84,WHT,w(23,'raises')-.05,ta,1-sm(ta,a-.2,a-.05),ol=22,mw=700); pop(c,'THE RISK OF',430,540,84,WHT,w(23,'risk')-.05,ta,1-sm(ta,a-.2,a-.05),ol=22,mw=700)
        if ta>a-.05 and o>0:
            k=sm(ta,a-.05,a+.15)*o; card(c,90,210,700,700,k,38,al=.90); pop(c,'7 TYPES OF CANCER',440,300,68,YEL,a,ta,k,ol=0,mw=620)
            for j,s in enumerate(('MOUTH','THROAT','VOICE BOX','FOOD PIPE','LIVER','COLON AND RECTUM','BREAST (IN WOMEN)')): q=back((ta-a-.08-.20*j)/.2) if ta>a+.08+.20*j else 0; y=380+j*76; q>0 and (disc(c,160,y-14,17*q,RED,k,None,3),txt(c,s,205,y+4,50,WHT,k*min(1,q),'l',0))
        if ta>f:
            k=sm(ta,f,f+.2)*end; card(c,90,250,740,420,k,38,al=.90); txt(c,'AMERICANS WHO KNOW THIS',460,322,42,LAB,k,'c',0,'Bold',mw=660)
            for j in range(10): q=back((ta-f-.05*j)/.2) if ta>f+.05*j else 0; q>0 and person(c,145+j*70,430,130*q,YEL,k,1 if j<4 else .5 if j==4 else 0)
            pop(c,'FEWER THAN HALF',460,600,82,YEL,w(23,'half')-.20,ta,k,ol=0,mw=660); pop(c,'NOW YOU DO',460,800,116,G2,w(23,'Now')-.05,ta,end,ol=26,mw=740)
        src(c,'U.S. Surgeon General advisory, 2025',.85*sm(ta,a,a+.3)*end)
    # ================= day 31
    if n=='cd4':
        s_=w(24,'In')-.05; m6=w(24,'6')-.06; b4,b3=w(24,'4')-.45,w(24,'3',0 if 1 else 0)-.45; k=sm(ta,m6,m6+.2)*end; pop(c,'WHAT HAPPENS',430,520,84,WHT,w(24,'happens')-.06,ta,1-sm(ta,s_-.1,s_+.1),ol=22,mw=700); pop(c,'NOW?',430,660,140,YEL,w(24,'day')-.05,ta,1-sm(ta,s_-.1,s_+.1),ol=26)
        if k>0:
            card(c,70,230,820,680,k,40,al=.92); pop(c,'6 MONTHS LATER',480,320,76,YEL,m6,ta,k,ol=0,mw=700); pop(c,'STILL DRINKING LESS',480,400,56,WHT,w(24,'still')-.06,ta,k,ol=0,mw=700)
            for r_,(a,nn,s,y,col) in enumerate(((b4,4,'BEFORE',520,ORG),(b3,3,'AFTER',720,G2))):
                o=sm(ta,a,a+.2)*k; txt(c,s+':  ABOUT '+str(nn)+' DAYS A WEEK',130,y,44,LAB,o,'l',0,'Bold',mw=700)
                for j in range(7): q=back((ta-a-.06*j)/.2) if ta>a+.06*j else 0; q>0 and (disc(c,175+j*102,y+74,42*q,col if j<nn else (.12,.17,.26),k),txt(c,'MTWTFSS'[j],175+j*102,y+92,44*q,(.05,.05,.08) if j<nn else LAB,k*(1 if j<nn else .6),'c',0))
        src(c,'Self-reported survey, University of Sussex, 2018',.85*k)
    if n=='rs1': pop(c,'NOT FOREVER',420,430,96,WHT,w(25,'forever')-.10,ta,end,ol=22,mw=660); pop(c,'JUST A RESET',420,560,104,G2,w(25,'just')-.05,ta,end,ol=24,mw=660)
    if n=='wh1':
        z=w(26,'zero')-.05; pop(c,'WHAT DAY',330,400,104,WHT,w(26,'what')-.08,ta,end,ol=24,mw=580); pop(c,'ARE YOU ON?',330,520,88,YEL,w(26,'you')-.05,ta,end,ol=22,mw=580); pop(c,'DAY 0',1610,400,130,G2,z,ta,end,ol=26,mw=520); pop(c,'COUNTS',1610,520,104,G2,w(26,'counts')-.05,ta,end,ol=24,mw=520)
    if n in('wh1','ch1'): comment(c,W2,830,820,'Day 0',w(26,'Put')-.05,ta,1-sm(ta,S[27]-.12,S[27]+.05))
    if n=='ch1':
        f=w(27,'follow')-.10; ch=w(27,'cheer')-.10; subscribe(c,W2,150,f,ta,end,1.05); pop(c,"ON DAY 30, WE'LL CHEER FOR YOU",W2,880,84,YEL,ch-.55,ta,end,ol=26,mw=1500)
    if n=='nx1':
        pop(c,'NEXT',300,130,92,YEL,S[27]+(w(27,'Next')-S[27])-.08,ta,ol=22); pop(c,'INSIDE YOUR ARTERIES',W2,130,92,WHT,w(27,'arteries')-.35,ta,ol=24,mw=1000); a=w(27,'exact')-.10; yr=int(20+40*sm(t,.5,d-1.4)); k=sm(ta,a,a+.2); 
        pop(c,'AT YOUR EXACT AGE',W2,850,100,YEL,a,ta,ol=26); o=sm(t,.4,.7); card(c,1560,60,300,250,o,36,al=.9); txt(c,'AGE',1710,122,44,LAB,o,'c',0,'Bold'); txt(c,str(yr),1710,262,150,WHT,o,'c',0)
    header(c,ta); hud_(c,ta)
PUNCH=[(w(0,'30'),.06,.8,.5,.45),(w(1,'liver'),.05,.4,.5,.5),(w(1,'heart'),.05,.4,.5,.5),(w(1,'brain'),.05,.4,.5,.5),(w(2,'dangerous'),.06,.7,.55,.45),(w(3,"won't"),.07,.6,.55,.55),(w(4,'damage'),.08,1.0,.5,.5),(w(5,'let'),.06,.8,.5,.5),(w(6,'faster'),.06,.9,.5,.5),(w(8,'brake'),.06,.8,.5,.5),(w(8,'still'),.07,1.0,.5,.45),(w(9,'seizures'),.07,.9,.55,.45),(w(11,'REM'),.05,1.1,.6,.5),(w(12,'7'),.05,.9,.5,.25),(w(15,'fat'),.06,.9,.5,.5),(w(16,'clear'),.06,.8,.5,.5),(w(17,'scars'),.08,1.0,.45,.5),(w(18,'thicker'),.05,1.2,.5,.5),(w(20,'dropped'),.05,.9,.6,.5),(w(21,'74'),.05,.8,.5,.45),(w(23,'Now'),.05,.6,.5,.5)]
FLASH=[(w(0,'down')+.02,.25,(255,235,200),.18),(S[3]-.04,.30,(255,255,255),.22),(S[5]-.04,.30,(255,255,255),.22),(S[7]-.04,.35,(255,90,80),.30),(S[11]-.04,.30,(255,255,255),.22),(S[13]-.04,.30,(255,255,255),.22),(S[19]-.04,.35,(255,255,255),.26),(w(9,'seizures')-.02,.30,(255,255,255),.34),(w(25,'hit')+.12,.40,(150,255,190),.32),(w(26,'zero')+.02,.35,(150,255,190),.22)]
import kitD; kitD.PUNCH=PUNCH
if __name__=='__main__': main(overlay,PUNCH,FLASH)
