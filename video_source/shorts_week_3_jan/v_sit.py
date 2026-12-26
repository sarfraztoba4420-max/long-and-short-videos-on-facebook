from kit import *
mx=max; L=YEL
def ring(c,x,y,r,p,a,t):      # half an hour: 25 minutes sitting, 5 minutes walking
    c.arc(x,y,r,0,7); c.set_source_rgba(.03,.05,.11,.86*a); c.fill(); c.set_line_cap(0)
    for u0,u1,col in((0,25/30,(.45,.50,.60)),(25/30,1,GRN)):
        e=min(u1,p); 
        if e>u0: c.set_line_width(r*.24); c.set_source_rgba(*col,a); c.arc(x,y,r*.84,2*math.pi*u0-math.pi/2,2*math.pi*e-math.pi/2); c.stroke()
    q=2*math.pi*(p%1.0001)-math.pi/2; c.set_line_cap(1); c.move_to(x,y); c.line_to(x+r*.6*math.cos(q),y+r*.6*math.sin(q)); c.set_line_width(r*.07); c.set_source_rgba(1,1,1,a); c.stroke(); c.arc(x,y,r*.08,0,7); c.fill()
def switch(c,x,y,k,a):      # pump switch: k=0 on, 1 off
    ww,h=330,124; col=tuple(lerp(p,q,k) for p,q in zip((.18,.72,.36),(.45,.16,.16))); rr(c,x-ww/2,y-h/2,ww,h,h/2); c.set_source_rgba(*col,.96*a); c.fill_preserve(); c.set_source_rgba(1,1,1,.8*a); c.set_line_width(5); c.stroke(); kx=x+(ww/2-h/2)*(1-2*k); c.arc(kx,y,h/2-12,0,7); c.set_source_rgba(1,1,1,a); c.fill(); txt(c,'OFF' if k>.5 else 'ON',x+(52 if k>.5 else -52),y+23,64,WHT,a)
def spikes(u,h): return .10+sum(h*(max(0,(u-m)/.075)*math.exp(1-max(0,(u-m)/.075)))**1.6 for m in(.06,.55))*.86
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln)
    if n=='t1':
        o=1-sm(ta,w(0,'Look')-.22,w(0,'Look')-.02); pop(c,"YOU'VE BEEN SITTING",W/2,1214,74,WHT,-1,ta,o,mw=940); pop(c,'8 HOURS',W/2,1396,196,L,-1,ta,o,ol=22,beat=w(0,'8')); h=9+8*sm(ta,.0,w(0,'hours')+.35); dial(c,868,322,116,h%12,(h%1)*60,o,sector=(9,h,(1,.30,.24)))
    if n=='t2':
        x,y=at(n,'calf',t); a=dt(w(1,'down')-.12); b=dt(w(1,'up')-.12); s=14*math.sin(t*7)
        if a: arrow(c,190,700+s,90,300*back(a),RED,1); chip(c,190,930,'EASY',a,sz=46)
        if b: arrow(c,880,700-s,-90,300*back(b),BLU,1); chip(c,880,930,'HARD',dt(w(1,'hard')-.1),sz=46)
    if n=='t3': ip=lambda T,X,Y:(float(np.interp(ta,T,X)),float(np.interp(ta,T,Y))); x,y=ip([8.7,8.8,8.9,9.0,9.1,9.2,9.3,9.35,9.4,9.45,9.5,9.6,9.7,9.9,10.0,10.05,10.1,10.2],[549,555,750,780,786,795,780,780,585,570,576,576,605,632,600,800,870,945],[270,291,450,450,495,540,570,600,540,555,576,630,654,705,726,745,750,780]); pointer(c,x,y,780,230,'ONE-WAY VALVE',min(dt(w(2,'one-way')-.1),1-sm(ta,10.06,10.18)),sz=50)
    if n=='t3b': x,y=at(n,'calf',t); x-=70; pointer(c,x,y,300,380,'CALF MUSCLE',dt(B['t3b']+.03,.2),sz=50); chip(c,W/2,1440,'THE PUMP',dt(w(2,'pump')-.08),None,0,YEL,54)
    if n=='t4':
        x,y=at(n,'mid',t); a=vis(ta,w(3,'step')-.1,w(3,'valves')+.1); per=1.02; ph=((t-(EVS['t4']['step']-.12))%per)/per; k=math.exp(-((ph-.22)/.16)**2) if t>EVS['t4']['step']-.12 else 0
        for sd in(-1,1): xx_=W/2+sd*(430-46*k); arrow(c,xx_,y-20,0 if sd<0 else 180,150+30*k,YEL,a)
        pop(c,'EVERY STEP',W/2,300,104,WHT,w(3,'step')-.08,ta,1-sm(ta,w(3,'valves')-.1,w(3,'valves')+.05)); x,y=(float(np.interp(ta,[14.1,14.2,14.3,14.4,14.6,14.8,15.7,15.95],q)) for q in([570,565,590,590,600,615,630,640],[375,490,600,735,855,890,880,930])); pointer(c,x,y,W/2,300,'VALVE SHUTS',min(dt(w(3,'stop')-.10),1-sm(ta,15.84,15.97)),sz=56)
    if n=='t5': k=sm(ta,w(4,'shuts')+.0,w(4,'shuts')+.22); a=sm(t,.1,.35); txt(c,'CALF PUMP',W/2,262,62,WHT,a,'c',12); switch(c,W/2,356,k,a)
    if n=='t5b':
        ip=lambda T,Q:float(np.interp(t,T,Q)); T_=[1.33,2.0,2.33,2.67,3.0,3.58]
        pointer(c,ip(T_,[438,497,529,579,623,649]),ip(T_,[1000,880,810,760,700,640]),810,420,'BLOOD POOLS',dt(w(5,'pools')-.12),dot=RED,sz=48); pointer(c,ip([2.67,3.0,3.58],[635,697,765]),1150,810,930,'SWOLLEN ANKLE',dt(w(5,'ankles')-.12),sz=48)
    if n=='t6': pop(c,'3 HOURS',W/2,330,164,L,w(6,'3')-.06,ta,ol=18); pop(c,'OF SITTING',W/2,412,62,WHT,w(6,'hours')-.02,ta); chip(c,W/2,1440,'ARTERIES WIDEN LESS',dt(w(6,'worse')-.08),RED,sz=46)
    if n=='t7':
        z=w(7,'clot')-.10; pop(c,'4+ HOURS',W/2,318,160,L,w(7,'4')-.06,ta,ol=18); a=vis(ta,w(7,'long')-.15,z+.0); u=(ta-w(7,'long')+.15)/2.6
        if a>0: plane(c,lerp(150,930,u),lerp(500,404,u),200,a)
        x,y=at(n,'clot',t); pointer(c,x,y,800,520,'BLOOD CLOT',dt(w(7,'blood')-.12),dot=RED,sz=52); txt(c,'The risk is small for most people',W/2,1440,38,WHT,sm(ta,w(7,'risk')-.1,w(7,'risk')+.2),'c',8,'Bold')
    if n=='t8':
        a,b,e=w(8,'swollen')-.08,w(8,'painful')-.08,w(8,'get')-.06
        for s,q,y in(('SWOLLEN',a,300),('PAINFUL',b,404)):
            k=dt(q,.22)
            if k>0: v=back(k); c.save(); c.translate(W/2,y); c.scale(v,v); rr(c,-250,-46,500,92,26); c.set_source_rgba(.02,.04,.09,.86); c.fill_preserve(); c.set_source_rgba(1,1,1,.25); c.set_line_width(3); c.stroke(); tick(c,-196,0,52,RED); txt(c,s,-142,21,60,WHT,1,'l'); c.restore()
        k=dt(e,.22)
        if k>0: v=back(k)*(1+.03*math.sin(t*12)); c.save(); c.translate(W/2,1450); c.scale(v,v); rr(c,-370,-56,740,112,30); c.set_source_rgba(.86,.10,.10,.96); c.fill(); txt(c,'GET IT CHECKED TODAY',0,20,56,WHT,1,'c',0,mw=690); c.restore()
    if n=='t9':
        p=w(9,'5')-.06; q=w(9,'half')-.06; a=sm(t,.05,.3); pg=.02+.98*sm(ta,B['t9']+.2,w(9,'hour')+.2); ring(c,222,318,128,pg,a,t); pop(c,'WALK 5 MIN',W/2,1424,124,GRN,p,ta,1,'c',18,mw=900); pop(c,'every 30 minutes',W/2,1506,64,WHT,q,ta,1,'c',12,'Bold',mw=860)
    if n=='t10':
        a=sm(t,.05,.3); card(c,70,556,940,330,a); txt(c,'BLOOD SUGAR AFTER MEALS',108,608,34,(.84,.89,.96),a,'l',0,'Bold'); x0,x1,y0,y1=118,962,634,812; c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1); c.line_to(x1,y1); c.stroke()
        p1=sm(ta,B['t10']+.15,w(10,'that')+.1); p2=sm(ta,w(10,'cut')-.05,w(10,'spikes')+.35); curve(c,lambda u:spikes(u,1),x0,x1,y0,y1,p1,RED,a,9,.30,dot=p1<1); curve(c,lambda u:spikes(u,.42),x0,x1,y0,y1,p2,GRN,a,9,.35)
        for x,s,col,e in((128,'sitting all day',RED,sm(p1,.2,.5)),(440,'5 min walk every 30 min',GRN,sm(p2,.1,.4))): c.arc(x+10,850,11,0,7); c.set_source_rgba(*col,a*e); c.fill(); txt(c,s,x+32,861,32,WHT,a*e,'l',0,'Bold')
        pop(c,'−58%',W/2,1062,196,GRN,w(10,'58')-.08,ta,ol=22); pop(c,'small study, 11 adults',W/2,1122,40,WHT,w(10,'percent')-.1,ta,1,'c',9,'Bold')
    if n=='t11': pop(c,'SEND THIS TO SOMEONE',W/2,1420,62,WHT,S[11]+.55,ta,mw=940); pop(c,'WHO SITS ALL DAY',W/2,1518,92,L,S[11]+.75,ta,mw=940)
    if n not in('t1','t11'): source(c,'Sources: CDC  •  Columbia University 2023  •  Thosar 2014, 2015  •  Illustration, not to scale',.8*vis(ta,B['t2'],B['t11']))
TR=dict(t2='zoom',t3='zoom',t3b='zoom',t4='zoom',t5='zoom',t5b='zoom',t6='whipU',t7='whipL',t8='zoom',t9='whipR',t10='whipL',t11='zoom')
PUNCH=[(w(0,'inside'),.05,.5,.5,.5),(w(3,'squeezes'),.05,.4,.5,.5),(w(4,'shuts'),.05,.5,.5,.5),(w(7,'clot'),.07,.6,.55,.40),(w(10,'58'),.05,.6,.5,.4)]
FLASH=[(w(4,'shuts')+.12,.18,(10,14,24),.45),(w(7,'clot'),.20,(255,60,40),.30)]
def post(out,n,tt,t):      # the last shot keeps moving to the very end
    return warp(out,1.004+.050*tt/2.3,cx=.5,cy=.40) if n=='t11' else out
main(overlay,TR,PUNCH,FLASH,skip0=6,capy={},POST=post)
