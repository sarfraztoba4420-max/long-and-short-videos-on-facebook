from kit import *
L=ORG; te=EVS['d2']['ten']+1.15; LAND=[B['d2']+.05+(te-.05)*i/9+.27 for i in range(10)]; mx=max
g=lambda u:.14+.86*((u/.25)*math.exp(1-u/.25))**1.7 if u>0 else .14
def graph(c,p,a,ta,mark):      # blood sugar over two hours after a can
    if a<=0: return
    card(c,70,190,940,268,a); txt(c,'BLOOD SUGAR AFTER ONE SODA',108,240,32,(.84,.89,.96),a,'l',0,'Bold'); x0,x1,y0,y1=118,962,268,402
    c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1); c.line_to(x1,y1); c.stroke()
    for u,s in((.25,'30 min'),(.5,'1 hour'),(1,'2 hours')): txt(c,s,x0+(x1-x0)*u,438,27,YEL if u==.25 and mark>0 else WHT,a*(1 if p>=u-.03 else .45),'r' if u==1 else 'c',0,'Bold')
    if mark>0: xm=x0+(x1-x0)*.25; c.set_dash([10,9]); c.set_line_width(4); c.set_source_rgba(*YEL,a*sm(mark)); c.move_to(xm,y1); c.line_to(xm,y1-(y1-y0)*sm(mark)); c.stroke(); c.set_dash([])
    curve(c,g,x0,x1,y0,y1,p,L,a,9,.45)
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln)
    if n=='d1': pop(c,'ONE CAN OF SODA',W/2,284,128,WHT,-1,ta,ol=18,mw=940,beat=w(0,'soda')); pop(c,'FOLLOW THE SUGAR',W/2,396,104,YEL,w(0,'Follow')-.05,ta,ol=16,mw=940,beat=w(0,'sugar'))
    if n=='d2':
        a=sm(t,.02,.25)*(1-sm(t,d-.12,d)); k=sum(ta>=q for q in LAND); m=w(1,'more')-.1; lim=sm(ta,m,m+.3); card(c,70,190,940,250,a); txt(c,'SUGAR IN ONE 12 OZ CAN' if lim<.5 else 'DAILY LIMIT, AMERICAN HEART ASSOCIATION',108,242,32,(.84,.89,.96),a,'l',0,'Bold',mw=640)
        for i in range(10):
            q=dt(LAND[i],.16) if i<k else 0; s=46*(back(q) if q else 1); col=(.97,.97,1) if i<k else (.30,.34,.42)
            if lim>.4 and i>=6: col=(1,.62,.20) if i<9 else RED
            cube(c,112+i*62+24-s/2,322-s/2,s,col,a)
        z=1+.12*max(0,1-dt(LAND[k-1],.14)) if k else 1; c.save(); c.translate(870,322); c.scale(z,z); txt(c,str(k),0,0,128,(RED if lim>.5 else YEL) if k==10 else WHT,a,'c',0); c.restore(); txt(c,'TEASPOONS',870,360,30,WHT,a,'c',0,'Bold')
        for i,s,col,dl in((6,'women 6',ORG,0),(9,'men 9',RED,.28)):
            e=sm(ta,m+dl,m+dl+.25)*a; x=112+i*62-4
            if e>0: c.set_line_width(5); c.set_source_rgba(1,1,1,e); c.move_to(x,282); c.line_to(x,372); c.stroke(); txt(c,s,x,410,33,col,e,'c',0,'Bold')
    if n=='d3':
        chip(c,W/2,1440,'0 g FIBER',dt(w(2,'fiber')-.06),None,0,YEL,46,al=1-sm(ta,w(2,'Into')-.1,w(2,'Into')+.1)); x,y=at(n,'sto',t); q=w(2,'stomach')-.12; z=w(2,'small')-.12
        pointer(c,x,y,800,430,'STOMACH',dt(q),sz=46); x,y=at(n,'si',t); pointer(c,x,y,300,1130,'SMALL INTESTINE',dt(z),sz=46)
    if n=='d4':
        x,y=at(n,'tip',t); u=w(3,'Glucose')-.15; pointer(c,x,y,W/2,330,'YOUR INTESTINE LINING',dt(B['d4']+.12)*(ta<u)); ip=lambda T,X,Y:(float(np.interp(ta,T,X)),float(np.interp(ta,T,Y))); x,y=ip([13.5,13.65,13.8,13.95,14.1,14.25],[195,210,315,375,570,594],[570,675,645,630,645,765]); pointer(c,x,y,250,330,'GLUCOSE',min(dt(u+.05),1-sm(ta,14.14,14.30)),dot=ORG,sz=48); x,y=ip([13.95,14.1,14.25,14.4,14.55,14.7],[945,930,855,786,726,660],[645,675,840,825,810,735]); pointer(c,x,y,815,330,'FRUCTOSE',min(dt(w(3,'fructose')-.12),1-sm(ta,14.70,14.86)),dot=PNK,sz=48)
    if n=='d5': k=w(4,'peaks'); p=.02+.23*sm(ta,B['d5']+.2,k+.15)+.05*sm(ta,k+.6,B['d6']+.4); graph(c,p,vis(ta,B['d5']+.05,B['d6']+.05,.2,.1),ta,dt(w(4,'30')-.1,.35)); pop(c,'PEAK',118+844*.25+96,300,52,YEL,k+.02,ta,1-sm(t,d-.1,d),'l',9)
    if n=='d6': x,y=at(n,'pan',t); pointer(c,x,y,780,470,'PANCREAS',dt(w(5,'pancreas')-.12),sz=46); chip(c,W/2,1440,'INSULIN',dt(w(5,'insulin')-.06),CYA,1)
    if n=='d6b':
        x,y=at(n,'recL',t); pointer(c,mx(90,x),y,280,440,'INSULIN',dt(w(5,'key')-.12),dot=CYA,sz=46); x,y=at(n,'doorA',t); pointer(c,x,y,770,440,'SUGAR DOOR',dt(w(5,'lets')-.05),sz=46)
    if n=='d7': chip(c,W/2,1440,'FRUCTOSE',dt(w(6,'fructose')-.06),PNK,al=1-sm(ta,w(6,'liver')-.1,w(6,'liver')+.1)); x,y=at(n,'liv',t); pointer(c,x,y,300,430,'LIVER',dt(w(6,'liver')-.12),sz=50)
    if n=='d8':
        a=vis(ta,B['d8']+.05,B['d9']+.05); k=1+6*sm(ta,w(7,'every')-.1,w(7,'more')); z=1+.10*max(0,1-abs((k%1)-.02)/.2); txt(c,'EVERY DAY',W/2,216,36,(.84,.89,.96),a,'c',8,'Bold'); c.save(); c.translate(W/2,330); c.scale(z,z); txt(c,f'WEEK {int(k+.01)}',0,0,128,WHT,a,'c',16); c.restore()
        for i in range(7): rr(c,W/2-346+i*100,360,86,16,8); c.set_source_rgba(*(L if i<int(k+.01) else (.45,.5,.58)),a); c.fill()
        txt(c,'7-week study, 80 g of sugar a day (about 2 cans)',W/2,420,32,WHT,a,'c',7,'Bold',mw=930); x,y=at(n,'fat',t); pointer(c,x,y,770,1470,'NEW FAT DROPLETS',dt(w(7,'fat')-.15),dot=(1,.80,.35),sz=44)
    if n=='d9':
        v=w(8,'26%')-.05; a=vis(ta,w(8,'1',0)-.05,v-.02); pop(c,'1 OR 2',W/2,316,170,YEL,w(8,'1')-.06,ta,1-sm(ta,v-.12,v),ol=20); pop(c,'EVERY DAY',W/2,406,76,WHT,w(8,'day')-.06,ta,1-sm(ta,v-.12,v)); pop(c,'+26%',W/2,364,214,RED,v,ta,ol=22); pop(c,'TYPE 2 DIABETES RISK',W/2,446,68,WHT,w(8,'risk')-.05,ta,mw=930); txt(c,'compared with less than one a month',W/2,498,34,(.88,.92,.98),sm(ta,w(8,'risk')+.3,w(8,'risk')+.5),'c',7,'Bold')
    if n=='d10':
        o=w(9,'And')+.02; graph(c,.30+.68*sm(ta,w(9,'sugar')-.2,w(9,'down')+.35),vis(ta,B['d10']+.02,o+.1,.12,.12),ta,0); pop(c,'SAVE THIS AND SEND IT',W/2,262,66,WHT,o+.10,ta,mw=940); pop(c,'TO A SODA LOVER',W/2,366,98,YEL,o+.30,ta,mw=940)
    if n not in('d1',): source(c,'Sources: American Heart Association  •  Diabetes Care 2010  •  J Hepatol 2021  •  Illustration, not to scale',.8*vis(ta,B['d2'],T-.3))
TR=dict(d2='zoom',d3='whipU',d4='zoom',d5='zoom',d6='whipL',d6b='zoom',d7='whipR',d8='zoom',d9='zoom',d10='whipL')
PUNCH=[(.55,.05,.2,.5,.4),(w(1,'more'),.05,.5,.5,.62),(w(4,'peaks'),.05,.6,.5,.45),(w(6,'liver'),.06,.6,.42,.40),(w(8,'26%'),.05,.7,.5,.5)]
FLASH=[(.40,.16,(255,225,190),.30),(B['d6b'],.18,(150,235,255),.45),(w(8,'26%'),.18,(255,90,60),.28)]
main(overlay,TR,PUNCH,FLASH,skip0=4,hide=(0,),capy=dict(d2=880))
