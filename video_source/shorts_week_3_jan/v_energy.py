from kit import *
L=LIM; te=EVS['e2']['n']; LAND=[B['e2']+.05+(te-.05)*i/12+.27 for i in range(13)]; mx=max
K=[(S[1],0),(w(2,'10'),10),(w(3,'trick'),14),(w(5,'seat'),24),(w(6,'30')+.05,30),(w(6,'pressure'),32),(w(7,'percent'),44),(w(8,'60')+.05,60)]
def mins(t): return 0 if t<=K[0][0] else float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def clock(c,t,a):
    if a<=0: return
    m=mins(t); y=366; x0,x1=170,910; n=int(m+.02); hit=[w(2,'10'),w(6,'30'),w(8,'60')]; z=1+.18*max(max(0,1-abs(t-h-.06)/.2) for h in hit)
    txt(c,'TIME SINCE THE FIRST SIP',W/2,206,30,(.80,.86,.95),a,'c',7,'Bold'); c.save(); c.translate(W/2,310); c.scale(z,z); txt(c,f'{n} MIN',0,0,112,WHT,a,'c',14); c.restore()
    c.set_line_cap(1); c.set_line_width(12); c.set_source_rgba(1,1,1,.24*a); c.move_to(x0,y); c.line_to(x1,y); c.stroke(); px=x0+(x1-x0)*min(1,m/60); c.set_source_rgba(*L,a); c.move_to(x0,y); c.line_to(px,y); c.stroke()
    for q in(0,10,30,60): c.arc(x0+(x1-x0)*q/60,y,11,0,7); c.set_source_rgba(*(L if m>=q-.05 else (.45,.5,.58)),a); c.fill()
    c.arc(px,y,20+3*math.sin(t*7),0,7); c.set_source_rgba(*L,.35*a); c.fill(); c.arc(px,y,13,0,7); c.set_source_rgba(1,1,1,a); c.fill()
def signal(c,p,a,blocked,t):
    if a<=0: return
    card(c,150,1392,780,150,a); txt(c,'TIRED SIGNAL',190,1448,38,WHT,a,'l',0,'Bold'); q=sm(blocked); txt(c,'BLOCKED' if q>.5 else f'{int(p*100)}%',890,1450,42,RED if q>.5 else VIO,a,'r',0); bar(c,190,1476,700,34,p,VIO,a)
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln)
    if n=='e1':
        o=1-sm(ta,w(0,"Here's")-.15,w(0,"Here's")+.08); b=w(0,'energy')
        if o>0: pop(c,'YOU JUST OPENED AN',W/2,250,66,WHT,-1,ta,o,mw=930); pop(c,'ENERGY DRINK',W/2,384,136,L,-1,ta,o,ol=18,mw=960,beat=b)
        a=w(0,'60')-.08; pop(c,"HERE'S THE NEXT",W/2,238,66,WHT,w(0,"Here's")-.05,ta); pop(c,'60 MINUTES',W/2,370,142,L,a,ta,ol=18,mw=960)
    if n=='e2':
        a=sm(t,.10,.35)*(1-sm(t,d-.12,d)); k=sum(ta>=q for q in LAND); card(c,70,196,940,178,a); txt(c,'SUGAR IN ONE 16 OZ CAN',112,248,32,(.82,.87,.95),a,'l',0,'Bold')
        for i in range(13): q=dt(LAND[i],.16) if i<k else 0; s=38*(back(q) if q else 1); cube(c,112+i*49+19-s/2,318-s/2,s,(.97,.97,1) if i<k else (.30,.34,.42),a)
        z=1+.12*max(0,1-dt(LAND[k-1],.14)) if k else 1; c.save(); c.translate(880,322); c.scale(z,z); txt(c,str(k),0,0,122,L if k==13 else WHT,a,'c',0); c.restore(); txt(c,'TSP' if k<13 else 'TEASPOONS',880,356,28,WHT,a,'c',0,'Bold')
    if n in('e3','e4','e5','e5b','e6','e8'): clock(c,ta,vis(ta,B['e3']-.02,B['e7'],.2,.12) if n!='e8' else vis(ta,B['e8'],B['e9'],.15,.12))
    if n=='e3': chip(c,W/2,1440,'CAFFEINE',dt(w(2,'caffeine')-.05),L)
    if n=='e4': x,y=at('e4','brain',t); pointer(c,x+40,y-20,800,520,'YOUR BRAIN',dt(w(3,'brain')-.12))
    if n=='e5':
        p=sm(ta,w(4,'builds')-.1,w(4,'tired')+.2); x,y=at('e5','out',t); pointer(c,min(960,mx(120,x)),mx(520,y),330,470,'ADENOSINE',dt(w(4,'adenosine')-.1)*(ta<w(4,'tells')+.1),dot=PNK); signal(c,.08+.92*p,sm(ta,w(4,'builds')-.35,w(4,'builds')-.1),0,ta)
    if n=='e5b':
        h=w(5,'seat')-.1; p=1-.94*sm(ta,h,h+.35); x,y=at('e5b','seat',t); pointer(c,x,y,330,470,'CAFFEINE',dt(w(5,'steals')-.12)*(ta<w(5,'still')-.10),dot=L); signal(c,p,1-sm(t,d-.15,d),sm(ta,h+.2,h+.3),ta)
        pop(c,'STILL TIRED',W/2,520,96,RED,w(5,'still')-.05,ta,1-sm(ta,w(5,'feel')+.5,w(5,'feel')+.7))
    if n=='e6': chip(c,W/2,1420,'STRESS HORMONES',dt(w(6,'Stress')-.05),ORG,1); chip(c,W/2,1520,'BLOOD PRESSURE',dt(w(6,'blood')-.05),RED,1)
    if n=='e7':
        a=vis(ta,B['e7']+.1,w(7,'one')-.05); txt(c,'MAYO CLINIC STUDY',W/2,270,72,WHT,a,'c',14); txt(c,'25 healthy young adults',W/2,336,44,(.85,.90,.97),a*sm(ta,w(7,'healthy')-.1,w(7,'healthy')+.1),'c',9,'Bold'); u=w(7,'one')-.03; v=w(7,'6')-.06
        pop(c,'1 CAN',W/2,300,120,WHT,u,ta,1-sm(ta,v-.12,v)); pop(c,'+6%',W/2,376,226,RED,v,ta,ol=22); pop(c,'BLOOD PRESSURE',W/2,452,62,WHT,v+.10,ta)
    if n=='e8': a=vis(ta,w(8,'Nearly')-.1,B['e9']+.1); p=.99*sm(ta,w(8,'Nearly')-.05,w(8,'in.')+.05); card(c,150,1392,780,150,a); txt(c,'CAFFEINE ABSORBED',190,1448,38,WHT,a,'l',0,'Bold'); txt(c,f'{int(round(p*100))}%',890,1450,44,L,a,'r',0); bar(c,190,1476,700,34,p,L,a)
    if n=='e9':
        a=sm(t,.05,.3); h=4+5*sm(ta,w(9,'and')-.05,w(9,'9.')+.02); lab='4 PM' if h<4.5 else f'{int(h+.02)} PM'; dial(c,205,330,122,h%12,(h%1)*60,a,sector=(4,h,L)); z=1+.16*max(0,1-abs(ta-w(9,'9.')-.08)/.2); c.save(); c.translate(205,548); c.scale(z,z); txt(c,lab,0,0,82,L if h>8.95 else WHT,a,'c',12); c.restore()
        p=.5**((h-4)/5); x0,y0,ww,hh=835,214,110,250; rr(c,x0,y0,ww,hh,30); c.set_source_rgba(.03,.05,.11,.85*a); c.fill(); c.save(); rr(c,x0,y0,ww,hh,30); c.clip(); c.rectangle(x0,y0+hh*(1-p),ww,hh*p); c.set_source_rgba(*L,.95*a); c.fill(); c.restore(); rr(c,x0,y0,ww,hh,30); c.set_source_rgba(1,1,1,a); c.set_line_width(7); c.stroke(); txt(c,f'{int(round(p*100))}%',890,548,82,WHT if p>.51 else L,a,'c',12); txt(c,'caffeine left',890,594,34,WHT,a,'c',7,'Bold')
    if n=='e10':
        a=sm(ta,w(10,'400')-.25,w(10,'400')); f=.80*sm(ta,w(10,'cans')-.05,w(10,'300')+.12); x0,y0,ww,hh=70,470,130,660
        if a>0:
            rr(c,x0,y0,ww,hh,36); c.set_source_rgba(.03,.05,.11,.88*a); c.fill(); c.save(); rr(c,x0,y0,ww,hh,36); c.clip(); c.rectangle(x0,y0+hh*(1-f),ww,hh*f); c.set_source_rgba(*(RED if f>.5 else L),.95*a); c.fill(); c.restore(); rr(c,x0,y0,ww,hh,36); c.set_source_rgba(1,1,1,a); c.set_line_width(7); c.stroke()
            for k in(1,2,3): c.move_to(x0+ww-34,y0+hh*(1-k/4)); c.line_to(x0+ww,y0+hh*(1-k/4)); c.set_line_width(5); c.set_source_rgba(1,1,1,.8*a); c.stroke()
        pop(c,'400 mg',60,350,120,L,w(10,'400')-.05,ta,1,'l',16); pop(c,'most adults, whole day',62,412,42,WHT,w(10,'400')+.12,ta,1,'l',9,'Bold'); q=w(10,'300')-.06; y=y0+hh*(1-f)
        pop(c,'300+ mg',222,mx(y+18,620),84,RED,q,ta,1,'l',14); pop(c,'in some cans',224,mx(y+72,674),40,WHT,q+.12,ta,1,'l',9,'Bold')
    if n=='e11': pop(c,'SEND THIS TO SOMEONE',W/2,262,64,WHT,S[11]+.10,ta,mw=940); pop(c,'WHO DRINKS THESE',W/2,360,92,L,S[11]+.32,ta,mw=940)
    if n not in('e1','e11'): source(c,'Sources: FDA  •  Mayo Clinic, JAMA 2015  •  Harvard  •  Illustration, not to scale',.8*vis(ta,B['e2'],B['e11']))
TR=dict(e2='zoom',e3='zoom',e4='whipU',e5='zoom',e5b='cut',e6='zoom',e7='whipL',e8='zoom',e9='whipU',e10='whipL',e11='zoom')
PUNCH=[(.40,.05,.25,.5,.30),(w(1,'13'),.05,.5,.5,.62),(w(5,'steals'),.07,.8,.5,.52),(w(7,'6'),.06,.7,.5,.45),(w(9,'half'),.05,.6,.5,.40),(w(10,'300'),.05,.4,.5,.5)]
FLASH=[(.40,.16,(225,255,190),.35),(B['e5b'],.20,(200,255,120),.55)]
main(overlay,TR,PUNCH,FLASH,skip0=6,hide=(0,),capy=dict(e2=1010))
