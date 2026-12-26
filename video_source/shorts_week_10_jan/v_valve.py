from fin import *
bpm=lambda ta:float(np.interp(ta,[B['d6'],w(5,'heart'),w(5,'fast')+.15],[72,78,180])); _g=np.arange(0,T+.5,1/240); _p=np.concatenate([[0],np.cumsum([bpm(x)/60/240 for x in _g])]); ph=lambda t:float(_p[max(0,min(len(_p)-1,int(t*240)))])
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln); o=1-sm(t,d-.14,d); series(c,4,vis(ta,B['d2']+.1,B['d11']-.1,.25,.2))
    if n=='d1': op=w(0,'open'); pop(c,'THIS HEART DOOR OPENS',W/2,262,74,WHT,-1,ta,o,mw=940); pop(c,'100,000 TIMES',W/2,392,136,YEL,-1,ta,o,ol=18,mw=940,beat=op); pop(c,'A DAY',W/2,486,84,WHT,-1,ta,o); q=dt(op+.25,.25)*o; q>0 and chip(c,W/2,1450,'HEALTHY',q,GRN,sz=54)
    if n=='d1b':      # healthy above, stuck below, both moving
        u=back(sm(t,0,.30)); window(c,clip('d1',t+.60),W/2,470,W+20,980*1,u*0+1,0,WHT,0); c.save(); c.rectangle(0,1920-(1920-960)*min(1,u),W,1920); c.clip(); window(c,clip('d1b',t),W/2,1450,W+20,980,1,0,WHT,0,zoom=1.0); c.restore(); c.rectangle(0,954-(0),W,12); c.set_source_rgba(1,1,1,min(1,u)); c.fill()
        chip(c,W/2,300,'SHOULD OPEN',dt(B[n]+.05),GRN,sz=60); chip(c,W/2,1076,'THIS ONE IS STUCK',dt(w(0,'barely')-.1),RED,sz=66)
    if n=='d2': ca,st=w(1,'Calcium'),w(1,'stiff'); x,y=at(n,'cal',t); pointer(c,x,y,300,470,'CALCIUM LUMPS',dt(ca-.02),dot=(.95,.88,.70)); pop(c,'STIFF',W/2,390,150,RED,st-.05,ta,o,ol=18)
    if n=='d2b': pu=w(1,'push'); x,y=at(n,'lv',t); pop(c,'THE HEART STRAINS',W/2,330,92,RED,B[n]+.05,ta,o,mw=950); [arrow(c,x+k*110,y-60-40*((ta*2.2)%1),-90,120,YEL,sm(ta,pu-.35,pu-.1)*o*(1-.7*((ta*2.2)%1))) for k in(-1,0,1)]
    if n=='d3': op=w(2,'opening'); x,y=at(n,'cut',t); pop(c,'BEFORE',W/2,290,84,WHT,B[n]+.05,ta,o); pop(c,'OPEN THE CHEST',W/2,394,104,RED,op-.08,ta,o,mw=950)
    if n=='d4': lg=w(3,'leg'); pop(c,'NOW',W/2,290,92,WHT,B[n]+.05,ta,o); x,y=at(n,'tip',t); pointer(c,x-8,min(1650,y),270,620,'NEW VALVE, FOLDED',dt(w(3,'new')-.05)*(ta<lg-.35),dot=GRN); pop(c,'THROUGH THE LEG',W/2,394,98,GRN,lg-.10,ta,o,mw=950)
    if n=='d5': fo,ins=w(4,'folded'),w(4,'inside'); x,y=at(n,'valve',t); pointer(c,x,y,300,470,'NEW VALVE ON A BALLOON',dt(fo-.05)*(ta<ins-.15),dot=GRN); x,y=at(n,'old',t); pointer(c,min(960,x),y,790,600,'OLD VALVE',dt(ins-.10)*o,dot=RED)
    if n=='d6':
        fa,pu=w(5,'fast'),w(5,'pumps'); a=sm(t,.12,.35)*o; card(c,110,230,860,250,a); heart(c,196,322,86*(1+.16*max(0,1-abs((ph(ta)%1)-.24)/.16)),RED,a,0); txt(c,f'{int(bpm(ta))}',270,352,108,RED if bpm(ta)>120 else WHT,a,'l',0); txt(c,'BEATS A MINUTE',500,350,44,WHT,a,'l',0,'Bold'); ecg(c,140,930,452,62,ph,ta,1.7,RED if bpm(ta)>120 else GRN,a,6); chip(c,W/2,1440,'ALMOST STILL, JUST FOR SECONDS',dt(pu-.45)*o,YEL)
    if n=='d7': up,asd=w(6,'up'),w(6,'aside'); pop(c,'BALLOON UP',W/2,330,118,BLU,up-.12,ta,1-sm(ta,asd-.75,asd-.6),mw=950); pop(c,'OLD VALVE',W/2,300,92,WHT,asd-.58,ta,o); pop(c,'PUSHED ASIDE',W/2,404,106,YEL,asd-.12,ta,o,mw=950); x,y=at(n,'old',t); arrow(c,x-40+34*math.sin(ta*8),y,0,130,YEL,vis(ta,asd-.3,B[n]+d,.2,.15)); arrow(c,W-x+40-34*math.sin(ta*8),y,180,130,YEL,vis(ta,asd-.3,B[n]+d,.2,.15))
    if n=='d7b': wk=w(6,'working'); pop(c,'WORKING',W/2,310,128,GRN,wk-.35,ta,o); pop(c,'RIGHT AWAY',W/2,418,98,WHT,wk+.05,ta,o,mw=950); burst(c,W/2,900,B[n]+.15,ta,40,11,1.4,v=900)
    if n=='d8': co,pi_=w(7,'cow'),w(7,'pig'); x,y=at(n,'leaf',t); pointer(c,x,y,720,560,'VALVE FLAP',dt(B[n]+.15)*(ta<co-.1),dot=YEL); pop(c,'COW',W/2-215,360,132,YEL,co-.06,ta,o); pop(c,'OR',W/2+10,350,64,WHT,(co+pi_)/2,ta,o); pop(c,'PIG',W/2+215,360,132,PNK,pi_-.06,ta,o); pop(c,'TISSUE',W/2,462,84,WHT,pi_+.22,ta,o)
    if n=='d9':
        nx=w(8,'next'); pop(c,'HOME',W/2-60,300,124,WHT,B[n]+.10,ta,o); pop(c,'THE NEXT DAY',W/2,418,104,YEL,nx-.10,ta,o,mw=950); u=sm(ta,nx-.55,nx+.05); x,y=880,250; r=58
        if u<.5: moon(c,x,y,r*(1-u),YEL,sm(t,.1,.3)*(1-u))
        else:
            c.set_line_cap(1); [(c.move_to(x+math.cos(k*math.pi/4+ta)*r*1.25,y+math.sin(k*math.pi/4+ta)*r*1.25),c.line_to(x+math.cos(k*math.pi/4+ta)*r*1.65,y+math.sin(k*math.pi/4+ta)*r*1.65),c.set_line_width(10),c.set_source_rgba(1,.80,.15,u*o),c.stroke()) for k in range(8)]; c.arc(x,y,r*u,0,7); c.set_source_rgba(1,.80,.15,o); c.fill()
        source(c,'Many patients go home the next day. Some stay longer.',.9*o,1560)
    if n=='d10':
        F=[('BREATHLESS','breathless'),('DIZZY','dizzy'),('CHEST PAIN','chest')]; ag=w(9,'blame')
        for k,(s_,wd) in enumerate(F):
            q=dt(w(9,wd)-.05,.24); a=1-sm(ta,ag-.2,ag-.05)
            if q>0 and a>0: k_=back(q); c.save(); c.translate(W/2,250+k*100); c.scale(k_,k_); font(c,58,'Black'); L=tw(c,s_)+150; rr(c,-L/2,-46,L,86,43); c.set_source_rgba(.75,.08,.10,.92*a); c.fill_preserve(); c.set_source_rgba(1,1,1,.85*a); c.set_line_width(4); c.stroke(); txt(c,'!',-L/2+58,20,66,YEL,a,'c',0); txt(c,s_,-L/2+100,18,58,WHT,a,'l',0); c.restore()
        pop(c,"DON'T JUST",W/2,290,92,WHT,ag-.12,ta,o); pop(c,'BLAME YOUR AGE',W/2,394,106,YEL,ag+.10,ta,o,mw=950)
    if n=='d11':
        li,se=w(10,'listen'),w(10,'send'); a=1-sm(ta,se-.32,se-.18); pop(c,'ASK A DOCTOR',W/2,300,100,WHT,B[n]+.05,ta,a,mw=940); pop(c,'TO LISTEN',W/2,406,116,GRN,li-.08,ta,a,mw=940); pop(c,'SEND THIS TO',W/2,300,92,WHT,se-.15,ta,o); pop(c,'YOUR PARENTS',W/2,406,116,YEL,w(10,'parents')-.05,ta,o,mw=950)
    if n=='d12':
        on,yo,fo=w(11,'one'),w(11,'you'),w(11,'Follow'); shield(c,W/2,330,250*(1+.03*math.sin(ta*4)),dt(B[n]+.15,.3)); a1=1-sm(ta,yo-.55,yo-.42); pop(c,'EVERY FAMILY NEEDS',W/2,560,80,WHT,B[n]+.35,ta,a1,mw=950); pop(c,'ONE PERSON WHO KNOWS',W/2,652,76,WHT,on-.05,ta,a1,mw=950); pop(c,'LET IT BE YOU',W/2,620,124,YEL,yo-.40,ta,1,ol=18,mw=950); follow(c,W/2,1452,fo-.10,ta,tap=.45,sz=70,done="YOU'RE THE ONE"); a=sm(ta,yo+.10,yo+.35)
        if a>0: window(c,clip('e1',1.0+(ta-yo)),W/2,936,470,400,a,40,YEL,9); nexttag(c,W/2,738,'NEXT: THIS HEART KEEPS STOPPING',a,34)
    source(c,'Sources: American Heart Association  •  NHLBI  •  Cleveland Clinic  •  Illustration, not to scale',.8*vis(ta,B['d2'],B['d9']),1700)
def POST(im,n,tt,t): return im
TR=dict(d1b='cut',d2='zoom',d2b='whipL',d3='whipU',d4='cut',d5='zoom',d6='whipL',d7='zoom',d7b='cut',d8='zoom',d9='whipL',d10='zoom',d11='whipU',d12='zoom')
PUNCH=[(w(0,'open'),.06,.5,.5,.5),(w(1,'stiff'),.05,.3,.5,.5),(w(3,'leg'),.05,.5,.5,.6),(w(6,'aside'),.06,.5,.5,.5),(w(6,'working'),.06,.6,.5,.5),(w(9,'blame'),.05,.5,.5,.4),(w(11,'you'),.06,.6,.5,.4)]
FLASH=[(B['d1b'],.18,(255,90,70),.30),(w(5,'fast'),.18,(255,70,60),.25),(w(6,'up')+.02,.18,(230,240,255),.35),(w(6,'working'),.20,(190,255,210),.30)]
main(overlay,TR,PUNCH,FLASH,skip0=0,hide=(0,),capy=dict(d12=1250),POST=POST)
