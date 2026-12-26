# on-screen graphics for "What a 30-minute walk does inside your body". python3 v_walk.py out.png t1 t2 ... | full out.png t | seg k n
from kitW import *
def zoomP(s,tt):      # the clip's zoom together with the short push on key words, exactly as the picture gets it
    z,cx,cy=zoom(s,tt); t=s['t0']+tt
    for a,amt,hold,px,py in PUNCH:
        if a-.02<=t<a+hold+.5: e=sm(t,a-.02,a+.13)*(1-sm(t,a+hold,a+hold+.45)); z*=1+amt*e; cx,cy=lerp(cx,px,e),lerp(cy,py,e)
    return z,cx,cy
def at(s,key,tt):      # label points follow that push too
    s=SH[SI[s]] if isinstance(s,str) else s; m=meta(s['src'])
    if not m or key not in m[0]: return (W/2,H*.45)
    q=min(len(m)-1,max(0,srcf(s,tt))); i=int(q); j=min(len(m)-1,i+1); u=q-i; a,b=m[i][key],m[j][key]; x,y=a[0]*(1-u)+b[0]*u,a[1]*(1-u)+b[1]*u
    if s.get('flip'): x=1-x
    z,cx,cy=zoomP(s,tt); return W*(cx+(x-cx)*z),H*(cy+(y-cy)*z)
dt=lambda ta,a,ln=.3: mx(0,(ta-a)/ln)
E_=lambda n:B[n]+DU[n]
# ---- walk clock: jumps to each new minute, creeps in between
KM=[(S[5]-.05,0),(S[5]+.35,1),(S[9]-.1,1.9),(S[9]+.35,5),(S[12]-.1,6.9),(S[12]+.35,10),(S[14]-.1,12.9),(S[14]+.35,20),(S[17]-.1,22.9),(S[17]+.40,30)]
mins=lambda t:float(np.interp(t,[a for a,_ in KM],[b for _,b in KM]))
RX,RY,RR_=142,150,70; CK=w(4,'clock')-.05
def hudring(c,ta):
    if ta<S[5]-.12 or ta>S[18]-.05: return
    k=mx(0,1-min(abs(ta-S[l]-.18) for l in(5,9,12,14,17))/.30); m=mins(ta); d=m>=29.95; ring(c,RX,RY,RR_,m,1-sm(ta,S[18]-.25,S[18]-.05),GRN if d else YEL,1+.16*k)
HD=[(5,'MINUTE 1'),(9,'MINUTE 5'),(12,'MINUTE 10'),(14,'MINUTE 20'),(17,'MINUTE 30')]
def header(c,ta):
    for l,s in HD:
        a=S[l]-.04; q=ta-a
        if 0<q<1.55: o=1-sm(q,1.30,1.55); z=88 if l==17 else 108; font(c,z); L=tw(c,s); pop(c,s,262+L/2,184 if z>100 else 178,z,WHT,a,ta,o,ol=20); c.set_source_rgba(*YEL,o); g=sm(q,.10,.45); c.rectangle(264,214 if z>100 else 206,(L-6)*g,11); c.fill()
STG=[(S[18]-.02,'HOURS LATER'),(S[19]-.02,'TONIGHT'),(S[21]-.02,'3 DAYS'),(S[22]-.02,'3 MONTHS'),(S[25]-.02,'1 YEAR')]
def stage(c,ta):      # where we are after the walk, top left
    if not STG[0][0]<=ta<S[29]-.05: return
    k=mx(i for i,(a,_) in enumerate(STG) if ta>=a); a0=STG[k][0]; al=sm(ta,S[18]-.02,S[18]+.2)*(1-sm(ta,B['h2']-.12,B['h2']+.08))*(1-sm(ta,B['one']-.12,B['one']+.08)*(1-sm(ta,S[21]-.08,S[21]+.12)))*(1-sm(ta,B['sc1']-.12,B['sc1']+.08)*(1-sm(ta,S[25]-.08,S[25]+.12)))
    if al<=0: return
    card(c,48,40,430,138,al,26); z=.80+.20*back((ta-a0)/.22)+.08*mx(0,1-abs(ta-a0-.2)/.2); font(c,54); L=tw(c,STG[k][1]); c.save(); c.translate(263,84); c.scale(z,z); txt(c,STG[k][1],0,20,54,YEL,al); c.restore(); x0,x1,y=94,432,146; p=(k-1+sm(ta,a0,a0+.45))/4 if k else 0; c.set_line_cap(1); c.set_line_width(7); c.set_source_rgba(1,1,1,.25*al); c.move_to(x0,y); c.line_to(x1,y); c.stroke(); c.set_source_rgba(*YEL,al); c.move_to(x0,y); c.line_to(x0+(x1-x0)*p,y); c.stroke()
    for i in range(5): on_=i<k or (i==k and ta>=a0+.2); c.new_path(); c.arc(x0+(x1-x0)*i/4,y,11 if i==k else 8,0,7); c.set_source_rgba(*(YEL if on_ else (.35,.40,.50)),al); c.fill_preserve(); c.set_source_rgba(1,1,1,(.9 if i==k else .35)*al); c.set_line_width(2.5); c.stroke()
def zcross(c,x,y,s,a,ta,ok=False,sz=84,col=WHT):      # tick or cross, then words
    q=(ta-a)/.2
    if q<=0: return
    e=back(q); c.save(); c.translate(x,y); c.scale(e,e); c.new_path(); c.arc(0,0,sz*.52,0,7); c.set_source_rgba(*(GRN if ok else RED),1); c.fill_preserve(); c.set_source_rgba(1,1,1,.95); c.set_line_width(6); c.stroke(); (tick if ok else cross)(c,0,0,sz*.62,(.02,.10,.05) if ok else WHT); c.restore(); pop(c,s,x+sz*.84,y+sz*.36,sz,col,a+.03,ta,anchor='l',ol=18)
def lab(c,n,key,dx,dy,s,a,b,ta,dot=None,col=WHT,sz=44,pt=None):      # label tied to a 3D point
    t=ta-B[n]; al=dt(ta,a,.22)*(1-sm(ta,b-.18,b))
    if al<=0: return
    x,y=pt or at(n,key,t)
    if -20<x<W+20 and 30<y<H-70: pointer(c,x,y,x+dx,min(900,mx(150,y+dy)),s,al,col,dot,sz)
def mid(n,s,t,k): a,b=at(n,'thigh'+s,t),at(n,'calf'+s,t); return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)      # a point on the lower thigh
def up3(c,x,y,h,ta,a,col,al=1,n=3,sz=70,ang=-90,sp=1.1):      # stream of arrows
    if al<=0: return
    for k in range(n): f=((ta-a)*sp+k/n)%1; v=math.radians(ang); arrow(c,x+h*f*math.cos(v),y+h*f*math.sin(v),ang,sz,col,al*math.sin(pi*f)**.6)
def panel(c,x,y,ww,h,ttl,al,sz=40): card(c,x,y,ww,h,al,30,al=.86); txt(c,ttl,x+ww/2,y+58,sz,LAB,al,'c',0,'Bold',mw=ww-50)
def battery(c,x,y,ww,h,p,col,a): rr(c,x,y,ww,h,26); c.set_source_rgba(.02,.04,.09,.82*a); c.fill_preserve(); c.set_source_rgba(1,1,1,.95*a); c.set_line_width(9); c.stroke(); rr(c,x+ww+7,y+h*.30,24,h*.40,8); c.set_source_rgba(1,1,1,.95*a); c.fill(); g=ww-36; rr(c,x+18,y+18,mx(30,g*p),h-36,14); c.set_source_rgba(*col,a); c.fill()
def note_(c,s,a=.85): src(c,s,a)
def overlay(c,n,t,d,ta):
    end=1-sm(t,d-.14,d); W2=W/2
    # ================= hook
    if n=='pk1':
        pop(c,'A 30-MINUTE WALK',1440,226,106,WHT,-1,ta,ol=22,mw=850,beat=w(0,'30')); pop(c,'WHAT DOES IT DO INSIDE YOU?',1440,316,58,YEL,-1,ta,ol=16,mw=850); q=sm(ta,w(0,'30')-.12,we(0,'walk')+.05); ring(c,1440,560,126,30*q,sm(ta,w(0,'30')-.25,w(0,'30')-.05),YEL,1,big=1)
    if n=='ft1':
        for a,y,s,ok,sz,col in((w(0,'gym')-.06,232,'NO GYM',0,80,WHT),(w(0,'equipment')-.06,356,'NO EQUIPMENT',0,80,WHT),(w(0,'shoes')-.10,500,'JUST SHOES',1,98,YEL)): zcross(c,1130,y,s,a,ta,ok,sz,col)
    if n=='pk2':
        o=1-sm(ta,WP-.10,WP+.05); pop(c,'ON THE OUTSIDE',1430,190,62,WHT,w(1,'outside')-.08,ta,o,ol=16); pop(c,'NOTHING',1430,352,168,YEL,w(1,'nothing')-.06,ta,o,ol=24)
    if WP<=ta<WP+WL+.02:      # scanning line
        y=scan(ta)*H; g=cairo.LinearGradient(0,y-90,0,y+26); g.add_color_stop_rgba(0,.25,.85,1,0); g.add_color_stop_rgba(.78,.35,.92,1,.42); g.add_color_stop_rgba(1,.35,.92,1,0); c.set_source(g); c.rectangle(0,y-90,W,116); c.fill(); c.set_source_rgba(.80,1,1,.95); c.rectangle(0,y-4,W,8); c.fill()
    if n=='gl1':
        o=1-sm(ta,S[2]-.18,S[2]-.02); pop(c,'INSIDE',1430,352,190,CYA,w(1,'inside')-.06,ta,o,ol=24)
        o3=1-sm(ta,w(2,'heart')-.05,w(2,'heart')+.15); pop(c,'THE NEXT',400,180,88,WHT,w(2,'next')-.06,ta,o3,ol=20); pop(c,'30 MINUTES',400,290,104,YEL,w(2,'half')-.05,ta,o3,ol=22); e=S[3]-.12
        lab(c,n,'heart',430,60,'HEART',w(2,'heart')-.05,e,ta,RED,sz=52); lab(c,n,'neck',-470,-20,'ARTERIES',w(2,'arteries')-.05,e,ta,(1,.45,.38),sz=52); lab(c,n,'thighL',430,60,'MUSCLES',w(2,'muscles')-.05,e,ta,ORG,sz=52,pt=mid(n,'L',t,.28)); lab(c,n,'brain',430,-60,'BRAIN',w(2,'brain')-.05,e,ta,PNK,sz=52)
        pop(c,'ALL 4 CHANGE',400,850,96,YEL,w(2,'change')-.06,ta,end,ol=20)
    if n=='br1':
        pop(c,'1 YEAR LATER',350,250,92,WHT,w(3,'year')-.10,ta,end,ol=20,mw=600); lab(c,n,'brain',-800,60,'VISIBLE ON A BRAIN SCAN',w(3,'brain')-.06,E_(n)-.1,ta,CYA,sz=44); pop(c,"WE'LL GET THERE",350,650,66,YEL,w(3,"We'll")-.05,ta,end,ol=16)
    if n=='crd':
        a=w(4,'More')-.08; o=sm(ta,a,a+.2)*end; card(c,180,44,1560,196,o,34,al=.86)
        for k in range(10): q=back((ta-a-.05*k)/.2); red=sm(ta,a+.05*k+.10,a+.05*k+.25)*(1 if k<5 else .28 if k==5 else 0); person(c,250+k*76,142,132*mx(.01,q),RED,o,1 if red>.99 else red)
        pop(c,'MORE THAN HALF',1360,138,74,RED,a+.10,ta,end,ol=0); pop(c,"DON'T MOVE THIS MUCH",1360,202,44,WHT,w(4,"don't")-.05,ta,end,ol=0,wt='Bold'); note_(c,'US adults, aerobic activity guideline. CDC, 2024')
    if n=='miss':
        pop(c,'WHAT ARE THEY MISSING?',W2,124,92,WHT,w(4,"let's")-.08,ta,1-sm(ta,CK-.12,CK+.05),ol=20); u=sm(ta,CK+.34,S[5]-.10); r=196*(1-u)+RR_*u; a=w(4,'missing')-.05; q=back((ta-a)/.25) if ta>a else 0; k=mx(0,1-abs(ta-CK-.06)/.16); pop(c,'START THE CLOCK',W2,860,92,YEL,w(4,'Start')-.05,ta,1-sm(ta,CK+.34,CK+.5),ol=20)
        if q>0: ring(c,lerp(W2,RX,u),lerp(520,RY,u),r,.9*sm(ta,CK,CK+.6)*(1-u),1,YEL,q*(1+.10*k),big=1-u)
    # ================= minute 1
    if n=='leg1': lab(c,n,'thighR',480,-60,'LEG MUSCLES',w(5,'legs')-.05,E_(n)-.05,ta,ORG,pt=mid(n,'R',t,.30))
    if n=='hr1':
        lab(c,n,'heart',480,-130,'HEART',B[n]+.05,E_(n),ta,RED); pop(c,'SPEEDS UP',1580,560,92,YEL,w(5,'speeds')-.05,ta,end,ol=20,mw=560); up3(c,1580,460,-0-150,ta,w(5,'speeds'),RED,sm(ta,w(5,'speeds'),w(5,'speeds')+.2)*0); a=B[n]; ph=lambda x:1.25*(x-a)+.42*mx(0,x-a)**2; ecg(c,140,1780,880,105,ph,ta,2.6,RED,sm(t,.05,.3)*end)
    if n=='sh1':
        a=B[n]+.15; o=sm(ta,a,a+.25)*end; cx,cy,R=1410,480,214; k=sm(ta,w(6,'lot')-.10,we(6,'more')+.10); share=.20*sm(ta,w(6,'fifth')-.35,w(6,'fifth')+.15)+.27*k; card(c,1040,70,740,820,o,40,al=.84); now=ta>w(6,'Now')-.05; txt(c,'WHERE YOUR BLOOD GOES',cx,140,42,LAB,o,'c',0,'Bold'); c.set_line_cap(0); c.new_path(); c.arc(cx,cy,R,0,7); c.set_line_width(86); c.set_source_rgba(.30,.36,.48,.85*o); c.stroke()
        if share>.004: c.new_path(); c.arc(cx,cy,R,-pi/2,-pi/2+2*pi*share); c.set_line_width(86+10*k*abs(math.sin(ta*5))); c.set_source_rgba(*(ORG if now else RED),o); c.stroke()
        if not now: pop(c,'1/5',cx,cy+36,128,WHT,w(6,'fifth')-.08,ta,o,ol=0); txt(c,'to muscles',cx,cy+88,36,LAB,o*sm(ta,w(6,'fifth'),w(6,'fifth')+.2),'c',0,'Bold')
        else: pop(c,'A LOT',cx,cy-2,84,YEL,w(6,'lot')-.08,ta,o,ol=0); pop(c,'MORE',cx,cy+78,84,YEL,w(6,'more',0)-.06,ta,o,ol=0)
        chip(c,cx,806,'WALKING' if now else 'AT REST',dt(ta,w(6,'Now')-.05 if now else a+.1,.25),ORG if now else BLU,sz=50,al=o)
    if n=='mus1':
        e=E_(n)-.1; lab(c,n,'art',-330,-250,'SMALL ARTERY',w(7,'arteries')-.05,w(7,'muscles')+.10,ta,RED); lab(c,n,'fib',-320,-30,'MUSCLE FIBER',w(7,'muscles')-.05,w(7,'blood')-.05,ta,ORG)
        a=w(7,'open')-.05; o=vis(ta,a,e,.12,.2); x,y=at(n,'art',t); g=30*sm(ta,a,a+.6)+7*math.sin(ta*8); [arrow(c,W2+dx,y+s*(120+g),90*s,96,YEL,o) for dx in(-120,120) for s in(-1,1)] if o>0 else 0; pop(c,'OPENS UP',1450,190,120,YEL,a,ta,(1-sm(ta,w(7,'blood')-.12,w(7,'blood')+.02)),ol=22); pop(c,'MORE BLOOD',1420,190,112,WHT,w(7,'rushes')-.06,ta,end,ol=22); up3(c,1180,252,480,ta,w(7,'rushes'),RED,sm(ta,w(7,'rushes'),w(7,'rushes')+.2)*end,3,92,0,1.4)
    if n=='cal1':
        e=E_(n)-.08; lab(c,n,'calfL',640,-30,'CALF MUSCLE',w(8,'calves')-.05,e,ta,ORG); pop(c,'SQUEEZE',1480,260,130,YEL,w(8,'squeeze')-.06,ta,end,ol=22); a=w(8,'back')-.05; o=vis(ta,a,e,.2,.2); x,y=at(n,'calfL',t); x2,y2=at(n,'calfR',t); xm=min(x,x2)-190; up3(c,xm,900,560,ta,a,BLU,o,4,84,-90,.95) if o>0 else 0; q=dt(ta,w(8,'heart')-.05,.22)
        if q>0: z=back(q)*(1+.10*abs(math.sin(ta*4.2))); heart(c,1330,392,118*z,RED,end); pop(c,'BACK TO YOUR HEART',1410,412,54,WHT,w(8,'heart')-.05,ta,end,'l',ol=14,mw=460)
    # ================= minute 5
    if n=='no1':
        e=E_(n)-.08; chip(c,1560,110,'INSIDE AN ARTERY',dt(ta,S[9]+.5,.25),RED,sz=42,al=1-sm(ta,w(10,'feel')-.22,w(10,'feel')-.08)); a=w(9,'faster')-.06; o=vis(ta,a,w(9,'brushing')-.05,.12,.2); pop(c,'FASTER',W2,250,140,YEL,a,ta,1-sm(ta,w(9,'brushing')-.2,w(9,'brushing')),ol=22); up3(c,620,340,680,ta,a,RED,o,4,96,0,1.5)
        lab(c,n,'lining',-360,-200,'ARTERY WALL',w(9,'walls')-.06,w(10,'feel')-.08,ta,PNK); a=w(10,'feel')-.06; pop(c,'THE WALL FEELS IT',W2,190,104,YEL,a,ta,end,ol=22)
        if ta>a:
            x,y=at(n,'lining',t)
            for k in range(3): f=((ta-a)*1.3+k/3)%1; c.new_path(); c.save(); c.translate(x,y); c.scale(1,.42); c.arc(0,0,40+260*f,0,7); c.restore(); c.set_source_rgba(1,.95,.5,(1-f)*.85*end); c.set_line_width(7); c.stroke()
    if n=='no3':
        e=E_(n)-.08; lab(c,n,'m115',-250,215,'A TINY BIT OF GAS',w(10,'gas')-.06,w(10,'And')-.2,ta,BLU); a=w(10,'nitric')-.06; o=1-sm(ta,w(10,'Relax')-.16,w(10,'Relax')-.03); pop(c,'NITRIC OXIDE',W2+70,170,128,WHT,a,ta,o,ol=22); q=back((ta-a)/.22) if ta>a else 0
        if q>0 and o>0: nomol(c,470,126,92*q,o)
        a=w(10,'message')-.06; pop(c,'ITS MESSAGE:',W2,330,64,LAB,a,ta,1,ol=16); a=w(10,'Relax')-.05; pop(c,'RELAX',W2,520,230,GRN,a,ta,end,ol=28,dur=.28)
        if a+.15<ta: g=46*sm(ta,a,a+.7)+6*math.sin(ta*6); [arrow(c,x,520-80+s*(215+g),90*s,110,GRN,end) for x in(500,1420) for s in(-1,1)]
    if n=='no2':
        a=w(11,'widen')-.08; pop(c,'WIDER ARTERY',1370,150,96,GRN,a,ta,end,ol=20); x,y=560,540; g=40*sm(ta,a,a+.8)+6*math.sin(ta*7); [arrow(c,x+dx,y+s*(190+g),90*s,110,GRN,sm(ta,a,a+.2)*end) for dx in(0,) for s in(-1,1)]; chip(c,1500,800,'DO IT OFTEN',dt(ta,w(11,'often')-.06,.22),sz=46,al=end); pop(c,'GETS BETTER AT IT',1440,905,66,YEL,w(11,'better')-.06,ta,end,ol=18,mw=820)
    # ================= minute 10
    if n=='fac':
        x,y=at(n,'head0',t); a=w(12,'sleepy')-.08; k=sm(ta,w(12,'change')-.35,w(12,'change')+.45); o=1-sm(ta,w(12,'where')-.05,w(12,'where')+.2); al=sm(ta,a,a+.15)*o
        if al>0: zed(c,x+210+10*math.sin(ta*3),y-130-14*((ta-a)*1.2%1),88,al)
        pop(c,'SLEEPY?',1440,330,130,WHT,a,ta,o,ol=22); o2=sm(ta,a+.10,a+.35)*end; battery(c,1180,460,500,170,.14+.68*k,lerp3(RED,GRN,k),o2); txt(c,'ENERGY',1430,700,52,LAB,o2,'c',10,'Bold'); pop(c,'WAKING UP',1440,330,122,GRN,w(12,'change')-.10,ta,end,ol=22)
    if n in('st1','st2'):
        z=sm(ta,E_('st2')-.14,E_('st2')) ; chip(c,1560,110,'1 SMALL STUDY',dt(ta,w(13,'small')-.06,.22),YEL,sz=46,al=1-z)
    if n=='st1': pop(c,'18 TIRED WOMEN',1500,300,84,WHT,w(13,'tired')-.06,ta,end,ol=20,mw=740); pop(c,'UP AND DOWN STAIRS',1500,410,68,YEL,w(13,'up')-.06,ta,end,ol=18,mw=740)
    if n=='st2':
        a=w(13,'10')-.10; q=back((ta-a)/.22) if ta>a else 0
        if q>0: ring(c,440,520,150,10*sm(ta,a,a+.55),end,YEL,q,big=1); pop(c,'10 MINUTES',440,840,92,YEL,a+.05,ta,end,ol=20)
    if n=='st3':
        a=w(13,'after')-.10; o=sm(ta,a,a+.2)*end; x0=70; card(c,x0,290,900,400,o,34,al=.88); txt(c,'HOW ENERGIZED THEY FELT',x0+450,360,46,LAB,o,'c',0,'Bold'); p1=sm(ta,w(13,'more')-.1,w(13,'energized')+.35); p2=sm(ta,w(13,'50')-.10,w(13,'caffeine')+.1); q=.70
        txt(c,'10 MIN OF STAIRS',x0+44,436,36,WHT,o,'l',0,'Bold'); bar(c,x0+44,456,812,56,p1*.96,GRN,o); txt(c,'50 MG OF CAFFEINE',x0+44,572,36,WHT,o*sm(ta,w(13,'50')-.15,w(13,'50')+.05),'l',0,'Bold'); bar(c,x0+44,592,812,56,p2*.60,ORG,o*sm(ta,w(13,'50')-.15,w(13,'50')+.05)); q=(ta-w(13,'energized'))/.2
        if q>0: tick(c,x0+816,484,44*back(q),(.02,.12,.05),o)
        pop(c,'MORE ENERGIZED',x0+450,800,92,GRN,w(13,'more')-.06,ta,end,ol=20); note_(c,'Randolph & O\'Connor, 2017. Bars show which was higher, not exact scores.')
    if n=='can': pop(c,'50 MG OF CAFFEINE',W2,120,84,WHT,B[n]+.10,ta,end,ol=20); pop(c,'ABOUT 1 CAN OF SODA',W2,218,84,YEL,w(13,'can',0)-.06 if ta<0 else w(13,'soda')-.45,ta,end,ol=20)
    # ================= minute 20
    if n=='mus2':
        e=E_(n)-.08; pop(c,'HUNGRY MUSCLES',1400,170,100,ORG,w(14,'hungry')-.06,ta,1-sm(ta,w(14,'sugar')-.16,w(14,'sugar')-.02),ol=22); lab(c,n,'c48',-60,-230,'SUGAR',w(14,'sugar')-.06,e,ta,YEL,sz=52); lab(c,n,'art',-380,230,'BLOOD VESSEL',w(14,'blood')-.06,e,ta,RED); pop(c,'OUT OF YOUR BLOOD',1400,170,86,YEL,w(14,'right')-.04,ta,end,ol=22)
    if n=='cel1':
        e=E_(n)-.08; lab(c,n,'sugar',30,-190,'SUGAR WAITS',w(15,'sugar')-.06,w(15,'unlock')-.04,ta,YEL); lab(c,n,'insL',-330,110,'INSULIN',w(15,'insulin')-.06,e,ta,GRN); a=w(15,'unlock')-.08; q=back((ta-a)/.22) if ta>a else 0
        if q>0: c.save(); c.translate(1560,250); c.rotate(.55*math.sin(mx(0,ta-a-.2)*5)*math.exp(-mx(0,ta-a-.2)*1.2)); key(c,0,0,190*q,YEL,end); c.restore(); pop(c,'THE KEY',1560,400,76,YEL,a+.05,ta,end,ol=18)
        lab(c,n,'doorA',430,150,'SUGAR DOOR',w(15,'door')-.06,e,ta,CYA)
    if n=='cel3':
        e=E_(n)-.08; pop(c,'OPENS ITS OWN DOORS',W2+130,150,92,GRN,w(15,'open')-.06,ta,end,ol=22,mw=1200); lab(c,n,'doorA',-520,120,'SUGAR DOOR',w(15,'doors')-.06,e,ta,CYA); a=w(15,'No')-.05; q=back((ta-a)/.22) if ta>a else 0
        if q>0: c.new_path(); c.arc(1600,490,150*q,0,7); c.set_source_rgba(.02,.04,.09,.80*end); c.fill(); key(c,1600,480,170*q,YEL,end); c.set_line_cap(1); c.set_line_width(20); c.set_source_rgba(*RED,end); c.new_path(); c.arc(1600,490,150*q,0,7); c.stroke(); c.move_to(1600-104*q,490+104*q); c.line_to(1600+104*q,490-104*q); c.stroke(); pop(c,'NO KEY NEEDED',1600,740,66,WHT,a+.05,ta,end,ol=18)
    if n=='eat': pop(c,'BEST TIME TO WALK?',W2+80,190,112,WHT,w(16,'best')-.06,ta,end,ol=22)
    if n=='sun1': pop(c,'RIGHT AFTER',1590,250,100,WHT,B[n]+.02 if w(16,'after')-.06<B[n] else w(16,'after')-.06,ta,end,ol=22,mw=590); pop(c,'YOU EAT',1590,380,150,YEL,w(16,'you',0)-.06,ta,end,ol=24,mw=590)
    if n=='sun2':
        a=w(16,'review')-.10; o=sm(ta,a,a+.25)*end; X,Y,A,Hh=1060,60,800,840; card(c,X,Y,A,Hh,o,36,al=.90); txt(c,'BLOOD SUGAR AFTER A MEAL',X+A/2,Y+66,42,LAB,o,'c',0,'Bold'); x0,x1,y0,y1=X+80,X+A-60,Y+150,Y+530; c.set_line_cap(1); c.set_line_width(4); c.set_source_rgba(1,1,1,.45*o); c.move_to(x0,y0-20); c.line_to(x0,y1); c.line_to(x1,y1); c.stroke(); txt(c,'EAT',x0,y1+44,30,LAB,o,'c',0,'Bold'); txt(c,'HOURS LATER',x1,y1+44,30,LAB,o,'r',0,'Bold')
        f=lambda u,h=1:.12+h*.86*(u/.32)**1.6*math.exp(1.6*(1-u/.32)) if u>0 else .12
        p1=sm(ta,w(16,'studies')-.7,w(16,'studies')+.5); p2=sm(ta,w(16,'lowered')-.45,w(16,'meal')+.1); curve(c,lambda u:f(u),x0,x1,y0,y1,p1,RED,o,10,.16); curve(c,lambda u:f(u,.80),x0,x1,y0,y1,p2,GRN,o,10,.22)
        txt(c,'SITTING',x1-6,y0+8,40,RED,o*sm(ta,w(16,'studies')+.2,w(16,'studies')+.5),'r',8,'Bold'); txt(c,'SHORT WALKS',x1-6,y0+58,40,GRN,o*sm(ta,w(16,'lowered')-.1,w(16,'lowered')+.2),'r',8,'Bold'); pop(c,'−17%',X+A/2,Y+730,190,GRN,w(16,'17')-.08,ta,end,ol=0,beat=w(16,'percent')); txt(c,'7 small studies, compared with sitting',X+A/2,Y+796,34,LAB,o*sm(ta,w(16,'compared')-.1,w(16,'compared')+.2),'c',0,'Bold'); note_(c,'Buffey et al., Sports Medicine, 2022',.85*end)
    # ================= minute 30 and after
    if n=='stp': pop(c,"YOU'RE DONE",1430,330,112,WHT,w(17,"You're")-.05,ta,end,ol=22,mw=820); pop(c,"YOUR BODY ISN'T",1430,470,96,YEL,w(17,'body')-.05,ta,end,ol=22,mw=820,beat=w(17,"isn't"))
    if n=='bp1':
        a=w(18,'blood')-.35; o1=1-sm(ta,a-.10,a+.05); pop(c,'JUST',1440,350,96,WHT,w(18,'single')-.10,ta,o1,ol=20); pop(c,'1 SESSION',1440,500,150,YEL,w(18,'single')-.02,ta,o1,ol=24)
        o=sm(ta,a,a+.25)*end; X,Y,A,Hh=1090,90,760,790; card(c,X,Y,A,Hh,o,36,al=.88); txt(c,'BLOOD PRESSURE',X+A/2,Y+76,54,LAB,o,'c',0,'Bold'); q=sm(ta,w(18,'5')-.1,w(18,'lower')+.1); x0,x1=X+70,X+A-70; yy0=Y+170; f=lambda u:.92-.62*sm(u,.12,.40)*(1-.0*u)
        c.set_line_cap(1); c.set_line_width(4); c.set_source_rgba(1,1,1,.35*o); c.set_dash([14,14]); c.move_to(x0,yy0+18); c.line_to(x1,yy0+18); c.stroke(); c.set_dash([]); txt(c,'before the walk',x1,yy0-4,30,LAB,o,'r',0,'Bold'); p=sm(ta,w(18,'pressure')-.2,w(18,'hours')+.3); curve(c,f,x0,x1,yy0,yy0+220,p,GRN,o,11,.22); pop(c,'5 TO 8',X+A/2,Y+560,170,GRN,w(18,'5')-.08,ta,end,ol=0); pop(c,'POINTS LOWER',X+A/2,Y+640,66,WHT,w(18,'points')-.06,ta,end,ol=0); chip(c,X+A/2,Y+722,'FOR HOURS',dt(ta,w(18,'hours')-.06,.22),sz=44,bg=(.10,.30,.16),al=end); lab(c,n,'heart',-420,-40,'HEART',a,E_(n)-.1,ta,RED) if 0 else 0
    if n=='slp':
        q=sm(ta,B[n],B[n]+.4); moon(c,1660,190,84,YEL,.95*q*end); zcross(c,1080,420,'SLEEP BETTER',w(19,'sleep')-.06,ta,True,84,WHT); zcross(c,1080,560,'LESS ANXIOUS',w(19,'less')-.06,ta,True,84,WHT); pop(c,'AFTER JUST 1 SESSION',1440,720,64,YEL,w(19,'one')-.06,ta,end,ol=18,mw=840); note_(c,'CDC, Health Benefits of Physical Activity for Adults',.85*sm(ta,w(19,'CDC')-.1,w(19,'CDC')+.2)*end)
    if n=='one': pop(c,'THAT WAS',1430,250,80,WHT,S[20]-.04,ta,end,ol=18); pop(c,'1 WALK',1430,440,200,YEL,w(20,'one')-.06,ta,end,ol=26)
    if n in('se1','se2','se3','se4'):
        k=int(n[2])-1; pop(c,'KEEP GOING',W2,900,150,YEL,B['se1']+.02 if w(20,'keep')-.06<B['se1'] else w(20,'keep')-.06,ta,1,ol=26); pop(c,('SPRING','SUMMER','FALL','WINTER')[k],1500,210,110,WHT,B[n]-.02,ta,1,ol=22,dur=.12)
        for i in range(4): c.new_path(); c.arc(1350+i*100,290,17,0,7); c.set_source_rgba(*((YEL if i<=k else (.30,.34,.42))),1); c.fill_preserve(); c.set_source_rgba(1,1,1,.9); c.set_line_width(4); c.stroke()
    if n=='gl3':
        a=w(21,'3')-.30; o=sm(ta,a,a+.25)*end; X,Y,A,Hh=960,110,900,760; card(c,X,Y,A,Hh,o,36,al=.90); txt(c,'HOW WELL INSULIN WORKS',X+A/2,Y+70,46,LAB,o,'c',0,'Bold'); x0,x1,y0,y1=X+70,X+A-50,Y+150,Y+560; c.set_line_cap(1); c.set_line_width(4); c.set_source_rgba(1,1,1,.45*o); c.move_to(x0,y0-10); c.line_to(x0,y1); c.line_to(x1,y1); c.stroke(); g2=w(21,'So')-.05; gx=lambda dd:x0+(x1-x0)*dd/7.4
        for k in range(8): txt(c,('NOW' if k==0 else f'DAY {k}') if k%1==0 else '',gx(k),y1+44,26,LAB,o,'c',0,'Bold')
        one=lambda dd:.14+.74*math.exp(-dd/1.25)*(1-sm(dd,2.4,3.3)*.9) if dd>=0 else .14
        k2=sm(ta,g2,g2+.3); p1=sm(ta,w(21,'3')-.1,w(21,'better')+.5); curve(c,lambda u:one(u*7.4),x0,x1,y0,y1,p1*(3.6/7.4),RED if k2>0 else ORG,o*(1-.70*k2),10,.14,dot=k2<.5)
        many=lambda dd:mx(one(dd%2.0),.14); p2=sm((ta-w(21,'walk',0)+.15)/(we(21,'out')-w(21,'walk',0)-.1)); curve(c,lambda u:many(u*7.4),x0,x1,y0,y1,p2,GRN,o*k2,11,.24,n=260)
        for k in range(4):
            q=(p2*7.4-2*k)/.25 if k else (ta-w(21,'3')+.1)/.2
            if q>0: shoe(c,gx(2*k)+16,y0-34,62*back(q),WHT,o)
        chip(c,X+A/2,Y+680,'UP TO 3 DAYS',dt(ta,w(21,'3')-.06,.22),ORG,sz=52,al=end*(1-k2)); pop(c,'NEVER RUNS OUT',X+A/2,Y+706,86,GRN,w(21,'never')-.06,ta,end,ol=0)
    if n=='hb1': pop(c,'3 MONTHS IN',W2,820,150,YEL,S[22]-.03,ta,end,ol=26); pop(c,'LOOK AT YOUR HEART',W2,908,62,WHT,w(22,'heart')-.06,ta,end,ol=18)
    if n=='hb2':
        o=sm(ta,w(22,'top')-.15,w(22,'top')+.1)*end; chip(c,1420,110,'DOZENS OF WALKING STUDIES',dt(ta,w(22,'dozens')-.06,.22),YEL,sz=42,al=end); X,Y,A,Hh=1140,420,700,440; card(c,X,Y,A,Hh,o,36,al=.88); txt(c,'TOP BLOOD PRESSURE NUMBER',X+A/2,Y+66,38,LAB,o,'c',0,'Bold',mw=A-60); q=sm(ta,w(22,'dropped')-.1,w(22,'4')+.25); txt(c,f'−{mx(1,int(round(4*q)))}',X+A/2-20,Y+280,220,GRN,o*sm(q,.06,.14),'c'); arrow(c,X+A/2,Y+214+16*math.sin(ta*7),90,190,GRN,o*(1-sm(q,.01,.08))); arrow(c,X+A-110,Y+206,90,120,GRN,o*sm(q,.2,.5)); pop(c,'POINTS',X+A/2,Y+376,72,WHT,w(22,'points')-.06,ta,end,ol=0); note_(c,'Cochrane review, 2021 (73 trials)',.85*end)
    if n in('hb3','hb4'): a0=B['hb3']; hr=lambda x:1.15*(x-a0)-.02*mx(0,x-w(22,'slowed'))
    if n=='hb3':
        o=sm(ta,w(22,'resting')-.15,w(22,'resting')+.1)*end; X,Y,A,Hh=1140,420,700,440; card(c,X,Y,A,Hh,o,36,al=.88); txt(c,'RESTING HEART RATE',X+A/2,Y+66,44,LAB,o,'c',0,'Bold'); txt(c,'ALMOST',X+A/2,Y+128,40,WHT,o*sm(ta,w(22,'almost')-.1,w(22,'almost')+.1),'c',0,'Bold'); q=sm(ta,w(22,'slowed')-.1,w(22,'3',1)+.2 if 1 else 0); txt(c,f'−{mx(1,int(round(3*q)))}',X+A/2-20,Y+306,200,GRN,o*sm(q,.06,.14),'c'); arrow(c,X+A/2,Y+230+16*math.sin(ta*7),90,190,GRN,o*(1-sm(q,.01,.08))); arrow(c,X+A-110,Y+236,90,120,GRN,o*sm(q,.2,.5)); pop(c,'BEATS A MINUTE',X+A/2,Y+388,60,WHT,w(22,'beats')-.06,ta,end,ol=0); note_(c,'Cochrane review, 2021 (lower certainty for heart rate)',.85*end)
    if n=='hb4':
        q=sm(ta,w(23,'day')-.25,w(23,'4')+.55); pop(c,'IN ONE DAY',1440,330,72,WHT,w(23,'day')-.10,ta,end,ol=18); o=sm(ta,w(23,'day')-.05,w(23,'day')+.15)*end; txt(c,f'{int(round(4000*q/50)*50):,}',1440,560,230,YEL,o,'c',26,mw=820); pop(c,'FEWER HEARTBEATS',1440,680,74,GRN,w(23,'fewer')-.06,ta,end,ol=18,mw=820)
    # ================= the scale and the belly fat
    if n=='sc1': pop(c,"YOUR SCALE WON'T",1440,200,96,WHT,w(24,'scale')-.06,ta,end,ol=20,mw=820); pop(c,'SHOW YOU THIS',1440,310,96,YEL,w(24,"won't")-.04,ta,end,ol=20,mw=820)
    if n=='fat1':
        chip(c,1500,110,'REVIEW OF 117 STUDIES',dt(ta,w(24,'big')-.06,.22),YEL,sz=42,al=end); lab(c,n,'belly',-560,-120,'DEEP BELLY FAT',w(24,'deep')-.06,E_(n)-.1,ta,YEL,sz=46); a=w(24,'6')-.08; pop(c,'ABOUT',1530,430,60,WHT,a-.05,ta,end,ol=16); pop(c,'−6%',1530,640,230,GRN,a,ta,end,ol=26,mw=600); (pop(c,'AROUND',1530,440,74,WHT,w(24,'around')-.05,ta,1-sm(ta,a-.20,a-.06),ol=18),pop(c,'YOUR ORGANS',1530,550,100,YEL,w(24,'organs')-.08,ta,1-sm(ta,a-.20,a-.06),ol=22,mw=640)) if ta<a else pop(c,'WITH EXERCISE',1530,730,54,WHT,a+.1,ta,end,ol=14); note_(c,'Verheggen et al., Obesity Reviews, 2016',.85*end)
    if n=='sc2': pop(c,'SAME WEIGHT',1440,230,120,WHT,w(24,"didn't")-.06,ta,end,ol=22,mw=820); pop(c,'LESS DEEP FAT',1440,350,84,GRN,w(24,'lose')-.02,ta,end,ol=20,mw=820)
    # ================= one year: the brain
    if n=='br2': pop(c,'1 YEAR',1620,270,144,YEL,S[25]-.03,ta,end,ol=24,mw=520); pop(c,'THE BRAIN SCAN',1620,380,68,WHT,w(25,'brain')-.06,ta,end,ol=18,mw=520)
    if n=='hip1':
        e=E_(n)-.1; lab(c,n,'hippo',-820,-10,'HIPPOCAMPUS',w(26,'hippocampus')-.06,e,ta,YEL,sz=54); chip(c,322,520,'MAKES NEW MEMORIES',dt(ta,w(26,'memories')-.55,.22),PNK,sz=37,al=1-sm(ta,w(26,'older')-.2,w(26,'older'))); a=w(26,'slowly')-.05; pop(c,'SHRINKS',310,560,108,RED,a+.10,ta,end,ol=22,mw=520); pop(c,'WITH AGE',310,650,70,WHT,a+.2,ta,end,ol=16); arrow(c,310,790,90,150,RED,sm(ta,a+.1,a+.3)*end)
    if n=='old1':
        chip(c,1560,110,'1 STUDY, 120 PEOPLE',dt(ta,w(27,'study')-.06,.22),YEL,sz=42,al=end); pop(c,'60 WALKED',1480,320,116,GRN,w(27,'walked')-.35,ta,end,ol=22,mw=760); pop(c,'40 MINUTES',1480,440,84,WHT,w(27,'40')-.06,ta,end,ol=20); pop(c,'3 DAYS A WEEK',1480,550,84,WHT,w(27,'3')-.06,ta,end,ol=20)
    if n=='old2': pop(c,'60 STRETCHED',W2+240,190,120,ORG,w(27,'60',1)-.04,ta,end,ol=22)
    if n=='h2':
        a=B[n]+.05; al=sm(ta,a,a+.25)*end; pop(c,'A YEAR LATER',W2,106,74,YEL,a,ta,1-sm(ta,w(27,'grown')-.3,w(27,'grown')-.1),ol=18); x1,x2=at(n,'hl',t)[0],at(n,'hr',t)[0]; txt(c,'STRETCHING',x1,206,72,ORG,al,'c',16); txt(c,'WALKING',x2,206,72,GRN,al,'c',16); pop(c,'SHRANK',x1,810,72,RED,w(27,'shrunk')-.06,ta,end,ol=18); pop(c,'MORE THAN 1%',x1,894,72,RED,w(27,'1')-.06,ta,end,ol=18); pop(c,'GREW 2%',x2,870,120,GRN,w(27,'grown')-.06,ta,end,ol=22,beat=w(27,'2')); note_(c,'Hippocampus size after 1 year. Change drawn larger than real. Erickson et al., PNAS, 2011',.85*end)
    if n=='old3':
        chip(c,1500,130,'ONLY 1 STUDY',dt(ta,w(28,'one')-.06,.22),ORG,sz=54,al=end); pop(c,'BUT A GOOD DEAL',1430,280,88,YEL,w(28,'good')-.10,ta,end,ol=20,mw=820); note_(c,'Memory scores did not clearly differ between the two groups.',.9*sm(ta,w(28,'one'),w(28,'one')+.3)*end)
    # ================= steps
    if n=='ped':
        a=w(29,'No')-.05; o=1-sm(ta,w(29,'number')-.15,w(29,'number')+.05); pop(c,'10,000 STEPS',W2,140,110,WHT,w(29,'10,000')-.06,ta,o,ol=22) if ta<S[30] else 0; q=(ta-a)/.18
        if q>0 and o>0: z=2.6-1.6*sm(q); c.save(); c.translate(W2,560); c.rotate(-.16); c.scale(z,z); al=min(1,q*1.5)*o; rr(c,-270,-150,540,300,40); c.set_source_rgba(.98,.96,.90,.94*al); c.fill_preserve(); c.set_source_rgba(*RED,al); c.set_line_width(18); c.stroke(); txt(c,'NO',0,86,240,RED,al); c.restore()
        pop(c,'FROM A PEDOMETER AD',W2,130,96,WHT,w(29,'pedometer')-.06,ta,end,ol=22); pop(c,'JAPAN, 1960s',W2,900,96,YEL,w(29,'Japan')-.06,ta,end,ol=22)
    if n=='pk3':
        a=w(30,'people')-.15; o=sm(ta,a,a+.25)*end; X,Y,A,Hh=1050,60,810,840; card(c,X,Y,A,Hh,o,36,al=.90); txt(c,'RISK OF DYING, BY STEPS A DAY',X+A/2,Y+64,40,LAB,o,'c',0,'Bold',mw=A-60); y1=Y+552; hh=370; p7=sm(ta,w(30,'7,000')-.1,w(30,'7,000')+.5); p2=sm(ta,w(30,'2,000')-.1,w(30,'2,000')+.45); fin=sm(ta,w(30,'47')-.1,w(30,'lower')); c.set_line_width(4); c.set_source_rgba(1,1,1,.45*o); c.move_to(X+60,y1); c.line_to(X+A-60,y1); c.stroke()
        for x,p,hx,col,s in((X+240,sm(ta,a+.1,a+.6),1.0,RED,'2,000'),(X+570,p7,1-.47*fin,GRN,'7,000')): h=hh*hx*p; h>2 and (rr(c,x-105,y1-h,210,h,16),c.set_source_rgba(*col,.95*o),c.fill()); txt(c,s,x,y1+62,54,WHT,o*(sm(p,.0,.2)),'c',0); txt(c,'steps',x,y1+104,32,LAB,o*sm(p,.0,.2),'c',0,'Bold')
        if fin>0: x=X+570; ytop=y1-hh; c.set_dash([12,12]); c.set_line_width(4); c.set_source_rgba(1,1,1,.6*o*fin); c.move_to(X+345,ytop); c.line_to(x+115,ytop); c.stroke(); c.set_dash([]); arrow(c,x,ytop+94*fin,90,150*mx(.2,fin),YEL,o*fin)
        pop(c,'47% LOWER',X+A/2,Y+794,116,YEL,w(30,'47')-.08,ta,end,ol=0,mw=A-60); note_(c,'Ding et al., Lancet Public Health, 2025',.85*end)
    if n=='pk4': pop(c,'A LINK, NOT PROOF',1430,250,92,WHT,w(30,"can't")-.06,ta,end,ol=20,mw=840); pop(c,'BUT HARD TO IGNORE',1430,370,92,YEL,w(30,'hard')-.12,ta,end,ol=20,mw=840)
    if n=='tri':
        pop(c,'ALL AT ONCE?',W2,130,96,WHT,w(31,'have')-.06,ta,1-sm(ta,T3-.35,T3-.2),ol=22)
        for k in range(3):
            x=320+640*k; a=T3+.42*k; q=dt(ta,a,.2); pop(c,('MORNING','LUNCH','EVENING')[k],x,120,66,WHT,a,ta,end,ol=18)
            if q>0: ring(c,x,800,86,10*sm(ta,a,a+.45),end,(YEL,ORG,PNK)[k],back(q))
            if k and q>0: pop(c,'+',x-320,836,130,WHT,a,ta,end,ol=20)
        a=w(31,'one')-.30; o=sm(ta,a,a+.2)*end
        if o>0: rr(c,W2-560,400,1120,150,40); c.set_source_rgba(.02,.05,.10,.90*o); c.fill_preserve(); c.set_source_rgba(*GRN,.9*o); c.set_line_width(6); c.stroke(); txt(c,'BLOOD PRESSURE: ABOUT AS GOOD AS 1 LONG WALK',W2,494,54,WHT,o,'c',0,mw=1060)
        note_(c,'For blood pressure',.9*sm(ta,w(31,'blood')-.1,w(31,'blood')+.1)*end)
    if n=='tlk':
        pop(c,'HOW FAST?',420,190,104,WHT,S[32]-.03,ta,end,ol=22); x,y=at(n,'head0',t); x2,y2=at(n,'head1',t); a=w(32,'talk')-.08; q=back((ta-a)/.22) if ta>a else 0
        if q>0: c.save(); c.translate(330,470); c.scale(q,q); bubble(c,-250,-96,500,170,.96*end); txt(c,'TALK',-150 if 0 else -40,28,96,(.05,.08,.14),end); tick(c,160,-12,84,(.10,.68,.28),end); c.restore()
        a=w(32,"can't")-.05; q=back((ta-a)/.22) if ta>a else 0
        if q>0: c.save(); c.translate(1580,470); c.scale(q,q); bubble(c,-290,-96,580,170,.96*end); txt(c,'SING',-130,28,96,(.05,.08,.14),end); note(c,72,-10,92,(.05,.08,.14),end); cross(c,206,-12,84,RED,end); c.restore()
    if n=='wrn':
        a=S[33]-.03; q=back((ta-a)/.22) if ta>a else 0; o=1-sm(ta,w(33,'stop')-.15,w(33,'stop'))
        if q>0 and o>0: c.save(); c.translate(300,330); c.scale(q*(1+.04*math.sin(ta*9)),q*(1+.04*math.sin(ta*9))); c.new_path(); c.move_to(0,-120); c.line_to(140,110); c.line_to(-140,110); c.close_path(); c.set_line_join(1); c.set_source_rgba(1,.78,.10,o); c.set_line_width(34); c.stroke_preserve(); c.fill(); txt(c,'!',0,88,190,(.05,.05,.08),o); c.restore(); pop(c,'WARNING',300,570,84,YEL,a+.05,ta,o,ol=20)
        e=E_(n)-.1; lab(c,n,'heart',520,40,'CHEST PAIN',w(33,'chest')-.06,e,ta,RED,sz=56); hx,hy=at(n,'head',t); lab(c,n,'head',520,40,'FEELING FAINT',w(33,'faint')-.06,e,ta,BLU,sz=56,pt=(hx,mx(76,hy))); a=w(33,'stop')-.06; pop(c,'STOP',250,440,150,RED,a,ta,end,ol=24,mw=390); pop(c,'GET MEDICAL',250,540,62,WHT,w(33,'medical')-.20,ta,end,ol=18,mw=400); pop(c,'HELP',250,612,62,WHT,w(33,'medical')-.12,ta,end,ol=18,mw=400)
    # ================= your turn
    if n=='d1':
        a=S[34]-.03; z=w(34,'zero')-.05; q=back((ta-a)/.25) if ta>a else 0; o=1-sm(ta,w(35,'comment')-.25,w(35,'comment')-.05); m=30*(1-sm(ta,w(34,'back')-.15,z+.15)); k=mx(0,1-abs(ta-z-.2)/.2)
        if q>0 and o>0: ring(c,400,330,170,m,o,YEL if m>.2 else GRN,q*(1+.10*k),big=1)
        pop(c,'YOUR TURN',1480,300,138,YEL,w(34,'your')-.06,ta,o,ol=26,mw=780); a=w(35,'shoes')-.08; qq=back((ta-a)/.22) if ta>a else 0
        if qq>0 and o>0: shoe(c,1480,480,300*qq,WHT,o)
    if n in('d1','end'):
        a=w(35,'comment')-.08; o=sm(ta,a,a+.2)*(1-sm(ta,w(35,'send')-.20,w(35,'send')-.02))
        if o>0: rr(c,W2-560,330,1120,190,40); c.set_source_rgba(1,1,1,.97*o); c.fill(); c.new_path(); c.arc(W2-450,425,56,0,7); c.set_source_rgba(*BLU,o); c.fill(); person(c,W2-450,432,70,WHT,o,1); s='DAY 1'; k=int(5*sm(ta,w(35,'DAY')-.10,w(35,'1')+.18)+.01); txt(c,s[:k] if k else 'Add a comment...',W2-360,458 if k else 440,110 if k else 48,(.05,.08,.14) if k else (.50,.54,.60),o,'l',0,'Black' if k else 'Bold'); (k and int(ta*3)%2==0) and (font(c,110),c.rectangle(W2-350+tw(c,s[:k]),372,8,96),c.set_source_rgba(.1,.4,1,o),c.fill()); pop(c,'COMMENT',W2,280,76,YEL,a,ta,o,ol=20)
    if n=='end':
        a=w(35,'send')-.08; pop(c,'SEND THIS TO',W2,128,96,WHT,a,ta,ol=22); pop(c,'YOUR WALKING PARTNER',W2,234,96,YEL,w(35,'person')-.10,ta,ol=22); q=back((ta-a)/.25) if ta>a else 0
        if q>0: arrow(c,1500+40*math.sin(ta*5),470,0,170*q,GRN)
    header(c,ta); hudring(c,ta); stage(c,ta)
PUNCH=[(w(0,'walk'),.05,.5,.44,.4),(w(5,'heart'),.05,.6,.5,.4),(w(7,'open'),.07,1.0,.5,.5),(w(8,'squeeze'),.06,.7,.45,.6),(w(9,'walls'),.07,1.2,.5,.35),(w(10,'feel'),.07,.8,.5,.35),(w(10,'nitric'),.06,1.2,.5,.3),(w(10,'Relax'),.05,.8,.5,.5),(w(12,'sleepy'),.06,.9,.44,.4),(w(14,'sugar'),.07,1.0,.5,.5),(w(17,"isn't"),.07,.6,.45,.35),(w(18,'5'),.04,1.0,.4,.4),(w(24,'deep'),.07,1.6,.45,.6),(w(26,'hippocampus'),.07,1.4,.5,.35),(w(26,'shrinks'),.05,.5,.5,.35),(w(27,'grown'),.06,1.2,.68,.5),(w(29,'No'),.09,.5,.5,.5),(w(33,'chest'),.06,.9,.45,.45),(w(33,'stop'),.06,.8,.45,.4),(w(34,'zero'),.05,.6,.5,.5)]
FLASH=[(WP+WL-.05,.35,(150,235,255),.20),(CK,.30,(255,255,255),.30),(w(10,'Relax')-.05,.35,(150,255,190),.22),(w(17,'thirty')+.30,.35,(150,255,190),.25),(S[22]-.04,.30,(255,255,255),.22),(S[25]-.04,.35,(255,255,255),.30),(w(29,'No')-.03,.25,(255,120,100),.30),(w(34,'zero')+.08,.35,(150,255,190),.25)]
if __name__=='__main__': main(overlay,PUNCH,FLASH,post)
