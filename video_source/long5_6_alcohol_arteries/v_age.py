# on-screen graphics for "Your Arteries at 20, 30, 40, 50 and 60". python3 v_age.py out.png t1 t2 ... | full out.png t | seg k n
from kitD import *
G2=(.20,.92,.50); FW=os.environ.get('FOLLOWWORD','SUBSCRIBE')
DEC=[(S[3]-.04,20,194),(S[6]-.04,30,187),(S[9]-.04,40,180),(S[14]-.04,50,173),(S[18]-.04,60,166)]
MV=[(S[5]-.04,'CHECK YOUR CHOLESTEROL','cholesterol'),(S[8]-.04,'KNOW YOUR 30-YEAR RISK','risk'),(S[12]-.04,'ASK ABOUT A CALCIUM SCAN','calcium'),(S[16]-.04,'CHECK THE BIG FIVE','five'),(S[21]-.04,'CONTROL BLOOD PRESSURE','number')]
HUDX=S[22]-.1
def hud_(c,ta):      # decade card, top left: age, top heart speed, five dots
    if ta<DEC[0][0]+1.35 or ta>HUDX: return
    k=mx(i for i,(a,_,_) in enumerate(DEC) if ta>=a); a,ag,bp=DEC[k]; al=sm(ta,a+1.30,a+1.55)*(1-sm(ta,HUDX-.25,HUDX))
    if k and ta<a+.10: al=1-sm(ta,a-.05,a+.10); ag,bp=DEC[k-1][1:]; k-=1
    if al<=0: return
    card(c,48,40,470,150,al,26); txt(c,'AGE',86,84,30,LAB,al,'l',0,'Bold'); txt(c,str(ag),86,162,84,YEL,al,'l',0); c.rectangle(222,64,3,102); c.set_source_rgba(1,1,1,.22*al); c.fill(); txt(c,'TOP HEART SPEED',246,86,24,LAB,al,'l',0,'Bold'); v=bp if k==0 else int(round(lerp(DEC[k-1][2],bp,sm(ta,a+1.4,a+2.0)))) if ta>=a else bp; txt(c,str(v),246,160,68,WHT,al,'l',0); font(c,68); txt(c,'bpm',258+tw(c,str(v)),160,32,LAB,al,'l',0,'Bold'); heart(c,467,142,30*(1+.18*mx(0,math.sin(ta*bp/60*2*pi*.5))**4),RED,al,0)
    for j in range(5): c.new_path(); c.arc(497,66+j*24,6,0,7); c.set_source_rgba(*(YEL if j<=k else (.35,.42,.52)),al); c.fill()
def header(c,ta):      # the new decade, huge
    for a,s,_ in DEC:
        q=ta-a
        if 0<=q<1.42: o=1-sm(q,1.18,1.42); z=210; font(c,z); L=tw(c,str(s)); pop(c,str(s),96+L/2,236,z,YEL,a,ta,o,ol=32); font(c,64); pop(c,'YEARS OLD',96+L+44,220,64,WHT,a+.12,ta,o,anchor='l',ol=18)
def movebar(c,ta):      # "your move" ribbon
    for k,(a,s,kw) in enumerate(MV):
        e=(S[6],S[9],S[13],S[17],S[22])[k]-.12
        if a<=ta<e:
            b=w((5,8,12,16,21)[k],kw)-.10; o=1-sm(ta,e-.2,e); q=back((ta-a)/.25); g=sm(ta,b-.05,b+.2); font(c,58); L=tw(c,s); ww=lerp(470,mx(470,L+230),g); z_=.86 if k==1 else 1; x=(1885-ww/2-ww*z_/2 if k in(1,4) else W/2-ww/2+130); y=62; c.save(); c.translate(x+ww/2,y+54); c.scale(q*z_,q*z_); c.translate(-(x+ww/2),-(y+54)); rr(c,x,y,ww,108,30); c.set_source_rgba(*G2,.96*o); c.fill()
            if g<.5: txt(c,'YOUR MOVE',x+ww/2,y+76,62,(.02,.10,.05),o*(1-g*2),'c',0)
            else: txt(c,'MOVE',x+36,y+48,28,(.02,.18,.08),o*(g*2-1),'l',0,'Bold'); txt(c,f'{20+10*k}s',x+36,y+92,48,(.02,.10,.05),o*(g*2-1),'l',0); txt(c,s,x+168,y+75,58,(.02,.10,.05),o*(g*2-1),'l',0)
            c.restore()
def phone(t,ta):      # the screen of the phone: a risk calculator (example person)
    s,c=surf(560,1190); g=cairo.LinearGradient(0,0,0,1190); g.add_color_stop_rgb(0,.05,.16,.34); g.add_color_stop_rgb(1,.02,.07,.16); c.set_source(g); rr(c,0,0,560,1190,66); c.fill(); rr(c,200,26,160,34,17); c.set_source_rgb(0,0,0); c.fill()
    txt(c,'30-YEAR RISK',280,140,62,WHT,1,'c',0); txt(c,'heart attack, stroke, heart failure',280,184,27,LAB,1,'c',0,'Bold',mw=500); a=B['fo1']+.9
    for j,(l,v) in enumerate((('Age','34'),('Blood pressure','134'),('Cholesterol','212'),('Smoking','No'),('Diabetes','No'))): q=sm(ta,a+.42*j,a+.42*j+.25); y=226+j*92; rr(c,36,y,488,78,20); c.set_source_rgba(1,1,1,.10); c.fill(); txt(c,l,60,y+51,34,LAB,1,'l',0,'Bold'); q>0 and txt(c,v,500,y+53,40,WHT,q,'r',0)
    b=w(8,'shows')-.35; q=sm(ta,b,b+1.1); cx,cy,R=280,980,190; c.set_line_cap(1); c.set_line_width(40); c.new_path(); c.arc(cx,cy,R,pi,2*pi); c.set_source_rgba(1,1,1,.16); c.stroke()
    for j,col in enumerate((GRN,YEL,ORG,RED)): u0,u1=j/4,(j+1)/4; u=min(u1,.52*q); u>u0 and (c.new_path(),c.set_line_cap(0),c.arc(cx,cy,R,pi+pi*u0,pi+pi*u),c.set_source_rgb(*col),c.stroke())
    an=pi+pi*.52*q; c.set_line_cap(1); c.move_to(cx,cy); c.line_to(cx+R*.70*math.cos(an),cy+R*.70*math.sin(an)); c.set_line_width(12); c.set_source_rgb(1,1,1); c.stroke(); c.arc(cx,cy,18,0,7); c.fill(); txt(c,f'{int(round(18*q))}%' if q>0 else '...',280,1090,92,YEL,1,'c',0); txt(c,'EXAMPLE PERSON',280,1140,28,LAB,1,'c',0,'Bold'); s.flush(); return s
def monitor(sy,di,pu,a=1,hot=RED,ttl=True):      # display of a blood pressure monitor
    s,c=surf(600,600); c.set_source_rgb(.72,.80,.74) if 0 else c.set_source_rgb(.015,.03,.05); rr(c,0,0,600,600,30); c.fill(); txt(c,'SYS',40,110,44,LAB,a,'l',0,'Bold'); txt(c,str(sy),565,220,230,hot,a,'r',0); txt(c,'DIA',40,330,44,LAB,a,'l',0,'Bold'); txt(c,str(di),565,430,200,hot,a,'r',0); txt(c,'PULSE',40,555,44,LAB,a,'l',0,'Bold'); txt(c,str(pu),565,560,92,WHT,a,'r',0); s.flush(); return s
CMT=[(w(24,'decade')-.05)]
def cbox(c,x,y,ww,s,a,ta,al=1,spd=.085):
    q=back((ta-a)/.22) if ta>a else 0
    if q<=0 or al<=0: return
    c.save(); c.translate(x,y); c.scale(q,q); rr(c,-ww/2,-88,ww,176,40); c.set_source_rgba(1,1,1,.97*al); c.fill(); c.new_path(); c.arc(-ww/2+100,0,54,0,7); c.set_source_rgba(*BLU,al); c.fill(); person(c,-ww/2+100,8,68,WHT,al,1); k=int(mx(0,(ta-a-.35)/spd)); u=s[:k]; txt(c,u or 'Add a comment...',-ww/2+182,32 if u else 16,92 if u else 46,(.05,.08,.14) if u else (.50,.54,.60),al,'l',0,'Black' if u else 'Bold'); c.restore()
def grp(n,ids,t): P_=[at(n,f'p{i}',t) for i in ids]; return sum(p[0] for p in P_)/len(P_),min(p[1] for p in P_)
def overlay(c,n,t,d,ta):
    end=1-sm(t,d-.14,d)
    # ================= hook
    if n=='fa1':
        yr=int(20+40*sm(t,.35,2.5)); pop(c,'HOW OLD',420,330,130,WHT,-1,ta,end,ol=26,mw=680); pop(c,'ARE YOU?',420,470,130,YEL,-1,ta,end,ol=26,mw=680,beat=w(0,'old')); txt(c,str(yr),1530,560,300,WHT,end,'c',34); txt(c,'HOLD ON TO YOUR NUMBER',1530,650,50,YEL,end*sm(ta,w(0,'Hold')-.1,w(0,'Hold')+.1),'c',16,mw=660)
    if n=='nk1': pop(c,'INSIDE YOUR',400,430,92,WHT,w(0,'inside')-.10,ta,end,ol=22); pop(c,'ARTERIES',400,560,130,RED,w(0,'arteries')-.08,ta,end,ol=26,mw=660); pop(c,'RIGHT NOW',400,690,100,YEL,w(0,'right')-.05,ta,end,ol=22)
    if n=='ag1':
        A_=[(w(1,k)-.08,k) for k in('20','30','40','50','60')]; pop(c,'1 ARTERY',W2,170,110,WHT,w(1,'one')-.08,ta,1-sm(ta,A_[0][0]-.15,A_[0][0]),ol=26)
        for j,(a,s) in enumerate(A_):
            if a<=ta<(A_[j+1][0] if j<4 else 1e9): pop(c,'AGE '+s,W2,190,150,YEL,a,ta,end,ol=30)
        o=sm(ta,A_[0][0]-.1,A_[0][0]+.1)*end; g=sum(sm(ta,a,a+.2) for a,_ in A_); c.set_line_cap(1); c.set_line_width(12); c.set_source_rgba(1,1,1,.25*o); c.move_to(560,905); c.line_to(1360,905); c.stroke(); c.set_source_rgba(*YEL,o); c.move_to(560,905); c.line_to(560+800*mx(0,min(1,(g-1)/4)),905); c.stroke(); c.new_path(); c.arc(560+800*mx(0,min(1,(g-1)/4)),905,22,0,7); c.set_source_rgba(1,1,1,o); c.fill()
    if n=='sp1': u=w(2,'every')-.06; pop(c,'EVERY AGE',430,170,96,WHT,u,ta,end,ol=24,mw=700); pop(c,'1 MOVE',430,290,128,G2,w(2,'one')-.06,ta,end,ol=28)
    if n=='gm1': pop(c,'MISS IT',430,370,120,WHT,w(2,'Miss')-.08,ta,end,ol=24); pop(c,'YOU FEEL',430,510,110,YEL,w(2,"won't")-.06,ta,end,ol=24); pop(c,'NOTHING',430,640,140,RED,w(2,'thing')-.25,ta,end,ol=28,mw=700)
    # ================= 20
    if n=='rn1': a=w(3,'194')-.10; count(c,1510,480,230,80,194,a-.2,a+.55,ta,end,WHT,mw=640,ol=30); pop(c,'BEATS A MINUTE',1510,580,72,YEL,a+.2,ta,end,ol=20); pop(c,'TOP SPEED',1510,280,80,LAB,a-.25,ta,end,ol=20); src(c,'Average estimate: 208 − 0.7 × age. It varies from person to person.',.85*sm(ta,a,a+.3)*end)
    if n=='rb1': lab(c,n,'art',290,-165,'YOUR ARTERY',w(3,'arteries')-.05,E_(n)-.1,ta,RED,sz=52); lab(c,n,'band',230,-160,'RUBBER BAND',w(3,'rubber')-.10,E_(n)-.1,ta,BLU,sz=52); pop(c,'STRETCHY',W2,890,110,G2,w(3,'stretch')-.08,ta,end,ol=26)
    if n=='iv1': pop(c,'LOOK CLOSER',W2,230,120,WHT,w(4,'closer')-.12,ta,1-sm(ta,w(4,'In')-.1,w(4,'In')+.05),ol=28); chip(c,1450,130,'DONATED HEARTS, 1 STUDY',dt(ta,w(4,'donated')-.05,.22),YEL,sz=44,al=end); lab(c,n,'probe',330,-260,'TINY ULTRASOUND PROBE',w(4,'tiny')-.05,w(4,'people')+.2 if 0 else E_(n)-.1,ta,TEAL,sz=50)
    if n=='pp4': a=w(4,'1')-.08; pop(c,'UNDER 20',W2-110,160,88,WHT,w(4,'under')-.08,ta,end,ol=24); pop(c,'1 IN 6',W2+390,165,130,RED,a,ta,end,ol=28); pop(c,'ALREADY HAD PLAQUE',W2,905,72,YEL,w(4,'already')-.08,ta,end,ol=20); src(c,'Tuzcu et al., Circulation, 2001: 17% of donors under 20',.85*end)
    if n=='tb1':
        a=w(5,'cholesterol')-.05; r_=w(5,'repeat')-.10; lab(c,n,'p2' if 0 else 'p0',430,-120,'CHOLESTEROL IS IN HERE',a+.45,r_-.1,ta,YEL,sz=50) if 0 else 0; o=1-sm(ta,r_-.15,r_); pop(c,'START AT',1500,430,84,WHT,w(5,'start')-.08,ta,o,ol=22); pop(c,'19',1500,610,210,YEL,w(5,'19')-.08,ta,o,ol=30); chip(c,1500,720,'NEW U.S. GUIDELINE, 2026',dt(ta,w(5,'new')-.05,.22),TEAL,sz=40,al=o); chip(c,1500,470,'SIMPLE BLOOD TEST',dt(ta,a+.55,.22),YEL,sz=48,al=1-sm(ta,w(5,'start')-.3,w(5,'start')-.1))
        for j in range(5): q=sm(ta,r_+.12+.16*j,r_+.32+.16*j)*end; x,y=at(n,f't{(2,0,1,3,4)[j] if 0 else j}',t); q>0 and txt(c,str(19+5*j),x,mx(330,y-26),62,YEL,q,'c',16)
        pop(c,'ABOUT EVERY 5 YEARS',W2,890,96,WHT,w(5,'5')-.35,ta,end,ol=26); src(c,'ACC/AHA cholesterol guideline, March 2026',.85*end)
    # ================= 30
    if n=='ag2': pass
    if n=='wl1': lab(c,n,'ldl',-430,-60,'CHOLESTEROL',w(6,'cholesterol')-.06,w(6,'fatty')-.25,ta,YEL,sz=54); lab(c,n,'mus',-60 if 0 else 60,150,'ARTERY WALL',w(6,'wall')-.06,E_(n)-.1,ta,RED,sz=46); lab(c,n,'pocket',480,-210,'FATTY POCKET',w(6,'fatty')-.08,E_(n)-.05,ta,ORG,sz=60)
    if n=='pp5':
        m1,wo,f1=w(7,'1')-.08,w(7,'women')-.08,w(7,'1',1)-.08; o=1-sm(ta,wo-.35,wo-.2); chip(c,W2+120,110,'AGES 30 TO 34',dt(ta,w(7,'study')-.05,.22),YEL,sz=46,al=end); pop(c,'MEN: 1 IN 5',W2+120,235,116,RED,m1,ta,o,ol=30); pop(c,'ADVANCED PLAQUE',W2,905,72,WHT,w(7,'advanced')-.08,ta,o,ol=20); pop(c,'WOMEN: 1 IN 12',W2+120,235,116,RED,f1,ta,end,ol=30); src(c,'McGill et al., Circulation, 2000. Young people who died of other causes.',.85*end)
    if n=='fo1':
        scr=[at(n,f's{i}',t) for i in range(4)]; meta('x:fo1') and screen(c,phone(t,ta),scr); pop(c,'FREE',1330,500,130,G2,w(8,'free')-.08,ta,end,ol=26); pop(c,'CALCULATOR',1330,610,96,WHT,w(8,'calculator')-.08,ta,end,ol=22); pop(c,"SEE WHERE YOU'RE HEADED",1330,740,60,YEL,w(8,'headed')-.40,ta,end,ol=18,mw=760); src(c,'PREVENT risk calculator, American Heart Association. Example numbers.',.85*end)
    # ================= 40
    if n=='ag3': pop(c,'THIS IS WHERE IT GETS',W2+60,870,64,WHT,w(9,'this')-.05,ta,end,ol=20); pop(c,'SNEAKY',1500,250,130,RED,w(9,'sneaky')-.08,ta,end,ol=28)
    if n=='pp6':
        fi=w(10,'fine')-.08; a=w(10,'2')-.08; b=w(10,'ages')-.06; o=1-sm(ta,a-.3,a-.1); chip(c,W2+130,110,'SPAIN: OVER 4,000 BANK WORKERS',dt(ta,w(10,'scanned')-.05,.22),YEL,sz=44,al=end); pop(c,'AGES 40 TO 54',W2+80,250,92,WHT,b,ta,1-sm(ta,fi-.3,fi-.1),ol=24); pop(c,'ALL FELT FINE',W2+80,270,120,G2,fi,ta,o,ol=28); pop(c,'ALMOST 2 IN 3',W2+80,270,130,RED,a,ta,end,ol=30); pop(c,'HAD PLAQUE SOMEWHERE',W2,905,72,WHT,w(10,'plaque')-.08,ta,end,ol=20); src(c,'PESA study, Circulation, 2015: 63%',.85*sm(ta,a,a+.3)*end)
    if n=='lg1': pop(c,'NOT THE HEART',440,430,88,WHT,w(11,"wasn't")-.06,ta,end,ol=22,mw=720); pop(c,'THE LEG',440,560,130,YEL,w(11,'legs')-.75,ta,end,ol=26); pop(c,'ARTERIES',440,690,130,YEL,w(11,'legs')-.60,ta,end,ol=26,mw=700)
    if n=='ct1':
        m_=w(12,'middle')-.06; o=1-sm(ta,w(12,'takes')-.2,w(12,'takes')-.05); chip(c,1420,270,'IF YOUR RISK IS IN THE MIDDLE',dt(ta,m_-.5,.22),YEL,sz=44,al=o); k=w(12,'10')-.08; pop(c,'10 MINUTES',1500,330,104,WHT,k,ta,end,ol=26,mw=720); zcross(c,1290,470,'NO NEEDLES',w(12,'needles')-.35,ta,True,70,WHT) if end>.4 else 0
    if n=='ca1': lab(c,n,'c0',430,-90,'HARD PLAQUE',w(12,'hard')-.06,E_(n)-.05,ta,TEAL,sz=60); pop(c,'BEFORE YOU',400,530,84,WHT,w(12,'before')-.06,ta,end,ol=20); pop(c,'FEEL IT',400,640,110,YEL,w(12,'feel')-.06,ta,end,ol=24)
    # ================= follow
    if n=='sp2':
        dl,pr,fu,fo=w(13,"don't")-.08,w(13,'present')-.08,w(13,'future')-.10,w(13,'follow')-.10; o=1-sm(ta,w(13,'You')-.15,w(13,'You')+.02); pop(c,'PASSED YOUR AGE?',W2+80,140,84,WHT,w(13,'passed')-.08,ta,o*(1-sm(ta,dl-.12,dl)),ol=24); pop(c,"DON'T LEAVE",W2+80,150,116,RED,dl,ta,o,ol=28); o=1-sm(ta,w(13,'What')-.15,w(13,'What')+.02); pop(c,'YOUR PRESENT',W2-20,150,102,YEL,pr,ta,o,ol=26); o=1-sm(ta,fo-.2,fo-.05); pop(c,'YOUR FUTURE',W2-20,150,106,TEAL,fu,ta,o,ol=28); subscribe(c,W2+80,125,fo,ta,end,1.0); pop(c,"AND IT WON'T SURPRISE YOU",W2+60,890,72,YEL,w(13,'surprise')-.75,ta,end,ol=22,mw=1400)
    # ================= 50
    if n=='ag4': pass
    if n=='pp7': a=w(14,'4')-.08; chip(c,W2+130,110,'SWEDEN: 25,000 PEOPLE, 50 TO 64',dt(ta,w(14,'25,000')-.25,.22),YEL,sz=44,al=end); pop(c,'NO KNOWN HEART DISEASE',W2+130,240,80,WHT,w(14,'known')-.08,ta,1-sm(ta,a-.3,a-.1),ol=22,mw=1040); pop(c,'4 IN 10',W2+130,275,140,RED,a,ta,end,ol=30); pop(c,'HAD PLAQUE ANYWAY',W2,905,72,WHT,w(14,'plaque')-.08,ta,end,ol=20); src(c,'SCAPIS study, Circulation, 2021: 42%',.85*sm(ta,a,a+.3)*end)
    if n=='mw1': x0,y0=at(n,'p0',t); x1,y1=at(n,'p1',t); a=w(15,'10')-.08; pop(c,'WOMEN:',1590,400,104,WHT,w(15,'women')-.08,ta,end,ol=24); pop(c,'ABOUT 10',1590,520,104,YEL,a-.2,ta,end,ol=24,mw=560); pop(c,'YEARS LATER',1590,630,92,YEL,w(15,'later')-.10,ta,end,ol=24,mw=560); pop(c,'NOT NEVER',1590,780,100,RED,w(15,'never')-.25,ta,end,ol=26,mw=640)
    if n=='bf1':
        L=[('BLOOD PRESSURE','Blood',0),('CHOLESTEROL','Cholesterol',0),('BLOOD SUGAR','Blood',1),('WEIGHT','Weight',0),('SMOKING','smoking',0)]
        if meta('x:bf1'):
            on1=sm(ta,w(16,'Blood')+.05,w(16,'Blood')+.2); on1>0 and screen(c,monitor(148,92,78,on1),[at(n,f'm{i}',t) for i in range(4)]); o3=sm(ta,w(16,'Blood',1)+.05,w(16,'Blood',1)+.2)
            if o3>0: s_,c_=surf(400,360); c_.set_source_rgb(.015,.03,.05); rr(c_,0,0,400,360,24); c_.fill(); txt(c_,'126',200,220,190,YEL,o3,'c',0); txt(c_,'mg/dL',200,315,60,LAB,o3,'c',0,'Bold'); s_.flush(); screen(c,s_,[at(n,f'g{i}',t) for i in range(4)])
        for j,(s,kw,jj) in enumerate(L): x,y=at(n,f'p{j}',t); a=w(16,kw,jj)-.06; ta>a and pop(c,s,x,mx(270,y-30),52 if t<D_BF else 44,YEL if j==mx(i for i,q in enumerate(L) if ta>=w(16,q[1],q[2])-.06) and ta<w(16,'smoking')+.6 else WHT,a,ta,end,ol=16,mw=360)
    if n=='pp8':
        a,b,m_=w(17,'none')-.08,w(17,'over')-.08,w(17,'all')-.10; x0,y0=grp(n,range(0,30,3),t); x1,y1=grp(n,range(30,60,3),t); chip(c,W2+130,110,'STUDY OF 2 MILLION PEOPLE',dt(ta,w(17,'2')-.10,.22),YEL,sz=44,al=end); pop(c,'NONE OF THE 5',mx(420,x0),mx(300,y0-90),76,G2,a,ta,end,ol=22,mw=720); pop(c,'ALL 5',min(1600,x1),mx(300,y1-90),84,RED,m_,ta,end,ol=22); pop(c,'10+ MORE YEARS',W2,830,116,YEL,b,ta,end,ol=30); pop(c,'without heart disease'.upper(),W2,905,50,WHT,w(17,'without')-.06,ta,end,ol=16); src(c,'Magnussen et al., NEJM, 2025. Women 13, men 11 more years.',.85*sm(ta,b,b+.3)*end)
    # ================= 60
    if n=='hb1': a=w(18,'2')-.25; count(c,1480,500,130,0,2.0e9,w(18,'beaten')-.2,a+.55,ta,end,YEL,step=1000000,mw=780); pop(c,'HEARTBEATS SO FAR',1480,600,66,WHT,a+.1,ta,end,ol=20)
    if n=='rb2': pop(c,'STIFFER NOW',W2,880,120,ORG,w(18,'stretched')-.10,ta,end,ol=28); 
    if n=='el1':
        b_,m_,f_,s_,p_=w(19,'before')-.06,w(19,'barely')-.08,w(19,'frays')-.08,w(19,'Stiffer')-.06,w(19,'blood')-.10; lab(c,n,'el',430,-230,'ELASTIC FIBERS',w(19,'elastic')-.05,b_+.3,ta,YEL,sz=56); o=1-sm(ta,m_-.25,m_-.05); pop(c,'MOSTLY MADE',W2+100,190,88,WHT,b_-.3,ta,o,ol=24); pop(c,'BEFORE YOU WERE BORN',W2+100,310,96,YEL,b_+.1,ta,o,ol=24,mw=1300); o=1-sm(ta,f_-.2,f_-.05); pop(c,'YOUR BODY BARELY',W2+100,190,88,WHT,m_,ta,o,ol=24); pop(c,'MAKES MORE',W2+100,310,110,RED,w(19,'more')-.10,ta,o,ol=26); o=1-sm(ta,s_-.2,s_-.02); lab(c,n,'br',420,-240,'IT FRAYS',f_,s_-.05,ta,RED,sz=76); lab(c,n,'col',-60 if 0 else 420,-260,'STIFF FIBERS',s_,p_-.05,ta,WHT,sz=60)
        k=sm(ta,p_,p_+.2)*end
        if k>0: pop(c,'BLOOD PRESSURE',W2+60,200,96,WHT,p_,ta,end,ol=24); pop(c,'CLIMBS',W2+60,330,130,RED,w(19,'climbs')-.12,ta,end,ol=28); up3(c,1560,560,260,ta,p_,RED,k,3,110)
    if n=='pp9': a=w(20,'7')-.08; pop(c,'7 IN 10',W2+120,220,160,RED,a,ta,end,ol=30); pop(c,'OVER 60: HIGH BLOOD PRESSURE',W2,905,72,WHT,w(20,'60')-.08,ta,end,ol=20); src(c,'CDC, 2021 to 2023: 72% of U.S. adults 60 and over',.85*end)
    if n=='mo1':
        q=sm(ta,w(21,'under')-.10,w(21,'control')+.35); v=lambda a_,b_:int(round(lerp(a_,b_,q))); jit=int(round(math.sin(ta*3)*.6)); meta('x:mo1') and screen(c,monitor(v(152,126)+(jit if 0 else 0),v(94,78),v(74,70),1,lerp3(RED,G2,q)),[at(n,f'm{i}',t) for i in range(4)]); s_=w(21,'In',0 if w(21,'In')>w(21,'control') else 1)-.05; o=sm(ta,s_,s_+.2)*end; chip(c,1480,280,'SAME STUDY',dt(ta,s_,.22),YEL,sz=42,al=end); pop(c,'LOWER IT IN',1500,400,80,WHT,w(21,'lowering')-.08,ta,end,ol=20); pop(c,'YOUR LATE 50s',1500,500,96,YEL,w(21,'late')-.08,ta,end,ol=22,mw=720); pop(c,'MOST EXTRA YEARS',1500,650,80,G2,w(21,'most')-.08,ta,end,ol=20,mw=720); pop(c,'without heart disease'.upper(),1500,722,46,WHT,w(21,'without')-.06,ta,end,ol=14); src(c,'Magnussen et al., NEJM, 2025. A link, not proof.',.85*o)
    # ================= too late?
    if n=='cp1':
        no,sh,ca,le=w(22,'No')-.06,w(22,'shrink')-.08,w(22,'cap')-.05,w(22,'less')-.08; pop(c,'TOO LATE?',W2,190,130,WHT,w(22,'late')-.12,ta,1-sm(ta,no-.12,no),ol=28); stamp(c,'NO',W2,230,230,no,ta,1-sm(ta,w(22,'With')+.1,w(22,'With')+.35),G2); lab(c,n,'core',-430,-300,'PLAQUE SHRINKS A LITTLE',sh,ca+.2,ta,YEL,sz=54); lab(c,n,'cap',430,-300,'THICKER CAP',ca+.25,E_(n)-.1,ta,G2,sz=60); pop(c,'LESS LIKELY TO BREAK OPEN',W2,890,80,G2,le,ta,end,ol=24,mw=1400); src(c,'PACMAN-AMI trial, JAMA, 2022: strong cholesterol treatment. Ask your doctor.',.85*sm(ta,sh,sh+.3)*end)
    if n=='wk1': pop(c,'THE NEXT',430,380,96,WHT,w(23,'next')-.08,ta,end,ol=24); pop(c,'10 YEARS',430,510,130,YEL,w(23,'10')-.08,ta,end,ol=28); pop(c,'ARE YOURS',430,630,96,G2,w(23,'years')+.1,ta,end,ol=24)
    if n in('sp3','sp4'):
        a=B['sp3']+.05; o=sm(ta,a,a+.25)*(1-sm(ta,B['sp4']-.15,B['sp4']+.05)); ye=w(24,'YES')-.08
        if n=='sp3':
            pop(c,'DID YOU MAKE YOUR MOVE?',W2,118,88,WHT,w(24,'your')-.10,ta,o,ol=26); cbox(c,W2,860,860,'40s: YES',w(24,'Comment')-.05,ta,o,.075)
            for j,s in enumerate(('CHOLESTEROL','30-YEAR RISK','CALCIUM SCAN','BIG FIVE','BLOOD PRESSURE')): q=back((ta-a-.10*j)/.22) if ta>a+.10*j else 0; x=280+j*340; q>0 and (rr(c,x-155,152,310,100,26),c.set_source_rgba(.02,.04,.09,.88*o),c.fill(),txt(c,f'{20+10*j}s',x,197,44,YEL,o*min(1,q),'c',0),txt(c,s,x,238,32,WHT,o*min(1,q),'c',0,'Bold',mw=290))
    if n=='sp4':
        f=w(25,'follow')-.10; mo=w(25,'move')-.08; kn=w(25,'know')-.10; ms=w(25,'Most')-.08; subscribe(c,430,112,f,ta,1,.95); pop(c,"NEXT DECADE?",430,258,78,WHT,mo,ta,1-sm(ta,ms-.12,ms),ol=22); pop(c,"YOU'LL BE READY",430,350,78,G2,kn,ta,1-sm(ta,ms-.12,ms),ol=22,mw=720); pop(c,'MOST PEOPLE',430,270,92,WHT,ms,ta,ol=24); pop(c,"WON'T",430,400,128,RED,w(25,"won't")-.08,ta,ol=28)
    header(c,ta); hud_(c,ta); movebar(c,ta)
D_BF=5.2
PUNCH=[(w(0,'arteries'),.06,.8,.5,.45),(w(1,'60'),.06,.7,.5,.5),(w(2,'feel'),.06,.7,.55,.5),(w(3,'194'),.06,.7,.45,.5),(w(4,'tiny'),.07,1.1,.4,.5),(w(4,'1'),.05,.8,.5,.25),(w(5,'19'),.05,.7,.45,.5),(w(6,'fatty'),.08,.9,.5,.6),(w(7,'1'),.05,.9,.5,.25),(w(8,'risk'),.05,.9,.35,.5),(w(9,'sneaky'),.06,.6,.5,.55),(w(10,'2'),.05,1.0,.5,.25),(w(11,'legs'),.06,.8,.5,.5),(w(12,'hard'),.06,.8,.5,.45),(w(14,'4'),.05,.9,.5,.25),(w(17,'over'),.04,.9,.5,.55),(w(18,'2'),.06,.8,.45,.5),(w(19,'frays'),.08,.8,.5,.5),(w(19,'climbs'),.05,.6,.5,.5),(w(20,'7'),.05,.9,.5,.25),(w(21,'control'),.05,.9,.45,.5),(w(22,'No'),.07,.6,.5,.5),(w(22,'thicker'),.06,1.0,.5,.5)]
FLASH=[(a,.30,(255,255,255),.26) for a,_,_ in DEC]+[(a,.35,(150,255,190),.24) for a,_,_ in MV]+[(w(22,'No')-.02,.35,(150,255,190),.32)]
import kitD; kitD.PUNCH=PUNCH
if __name__=='__main__': main(overlay,PUNCH,FLASH)
