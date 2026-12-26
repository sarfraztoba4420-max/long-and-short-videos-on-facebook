from kit import *
mx=max; L=YEL
def blocks(c,x,y,ww,h,gap,n,k,a,on,off,red=0,t=0):      # eight hour blocks, k filled
    for i in range(n):
        q=min(1,mx(0,k-i)); rr(c,x+i*(ww+gap),y,ww,h,14); c.set_source_rgba(.05,.08,.16,.86*a); c.fill_preserve(); e=.5+.5*math.sin(t*7-i*.6); col=RED if red and q<=0 else WHT; c.set_source_rgba(*col,(.35+.55*e*red if q<=0 else .9)*a); c.set_line_width(5); c.stroke()
        if q>0: rr(c,x+i*(ww+gap)+7,y+7,(ww-14)*q,h-14,9); c.set_source_rgba(*on,a); c.fill()
nrm=lambda u:.86-.62*sm(u,.10,.42)+.66*sm(u,.72,1.0)      # share of the night 10 PM..8 AM; blood pressure falls with sleep and climbs toward waking
def lst(u): return .90-.05*math.sin(u*9)*(u<.4)-.60*sm(u,.42,.62)+(.66*sm(u,.795,.83) if u>.795 else 0)
def night(c,ta,a):
    if a<=0: return
    x0,x1,y0,y1=120,960,266,424; c1=w(1,'pressure')-.1; c2=w(1,'sleep')+.55; r0=S[2]-.05; cut=w(2,'cut')-.05; r=ta>=r0; card(c,70,190,940,322,a); txt(c,'BLOOD PRESSURE OVERNIGHT',108,242,34,(.84,.89,.96),a,'l',0,'Bold')
    for u,s in((0,'10 PM'),(.4,'2 AM'),(.8,'6 AM'),(1,'8 AM')): txt(c,s,x0+(x1-x0)*u,474,29,WHT,.8*a,'l' if u==0 else 'r' if u==1 else 'c',0,'Bold')
    c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1+12); c.line_to(x1,y1+12); c.stroke(); p=sm(ta,c1,c2+.6)*1.0; curve(c,nrm,x0,x1,y0,y1,p,BLU,a*(1-.55*sm(ta,r0,r0+.2)),9,.42 if not r else .12,[16,14] if r else None,dot=not r)
    e=sm(ta,w(1,'break')-.1,w(1,'break')+.15)*(1-sm(ta,r0-.05,r0+.1)); txt(c,'YOUR HEART RESTS',x0+(x1-x0)*.56,y1-86,36,WHT,a*e,'c',7,'Bold')
    if r:
        q=.795*sm(ta,r0,cut)+.205*sm(ta,cut,cut+.16); curve(c,lst,x0,x1,y0,y1,q,RED,a,10,.30)
        if ta>cut: f=mx(0,1-(ta-cut)/.35); xm=x0+(x1-x0)*.8; c.set_line_width(5+10*f); c.set_source_rgba(*YEL,a); c.move_to(xm,y0-14); c.line_to(xm,y1+12); c.stroke(); pop(c,'ALARM',xm-14,y0+22,40,YEL,cut,ta,a,'r',8)
_g=np.cumsum([(1.27+.16*sm(i/240,.4,3.4))/240 for i in range(240*8)]); beat3=lambda t:float(np.interp(t,np.arange(len(_g))/240,_g)) if t>0 else 1.27*t
def lids(im,k,blur=0):      # sleepy driver: k=0 open, 1 closed
    if blur>.3: im=cv2.GaussianBlur(im,(0,0),blur)
    if k<=.01: return im
    h,w_=im.shape[:2]; X=(np.arange(w_,dtype=np.float32)/w_-.5)*2; up=(h*.62)*k*(1+.10*(1-X*X))-30; lo=h-(h*.44)*k*(1+.16*(1-X*X))+30; Y=np.arange(h,dtype=np.float32)[:,None]; m=np.clip((Y-up)/46+.5,0,1)*np.clip((lo-Y)/46+.5,0,1); return (im*m[...,None]+np.array([16,7,8],np.float32)*(1-m[...,None])).astype(np.uint8)
K1=EVS['s6']['four']; K2=EVS['s6']['limit']; bump=lambda t,a,ln:math.exp(-((t-a)/ln)**4)
def POST(im,n,t,ta):
    if n!='s6': return im
    k=mx(bump(t,.62,.10),bump(t,1.55,.12)*.9,.62*sm(t,K1-1.5,K1-.45)+.36*sm(t,K1-.45,K1-.12) if t<K1-.06 else 0,.95*(1-sm(t,K1-.06,K1+.10)) if t>=K1-.06 else 0,bump(t,K1+1.9,.10)*.8,(.55*sm(t,K2-1.7,K2-.5)+.40*sm(t,K2-.5,K2-.05)) if K2-1.75<t<K2 else 0,.95*(1-sm(t,K2,K2+.15)) if t>=K2 else 0)
    return lids(im,min(1,k),7*k)
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln)
    if n=='s1':
        o=1-sm(ta,w(0,'Watch')-.06,w(0,'Watch')+.16); k=4*sm(ta,.02,w(0,'hours')+.1) if ta>.03 else 4; pop(c,'YOU SLEPT',W/2,262,92,WHT,-1,ta,o); pop(c,'4 HOURS',W/2,436,200,L,-1,ta,o,ol=22,beat=w(0,'4')); blocks(c,84,480,102,54,14,8,k,o,L,WHT,1,ta)
    if n=='s2': night(c,ta,vis(ta,B['s2']+.1,B['s3']+.02,.25,.1))
    if n=='s3':
        a=sm(t,.1,.35); f=w(3,'5')-.06; v=sm(ta,f,f+.45); card(c,70,190,940,330,a); txt(c,'HEART RATE, THE NEXT DAY',108,242,34,(.84,.89,.96),a,'l',0,'Bold'); ph=beat3(t); q=mx(0,1-((ph-.22)%1)/.35); heart(c,176,352,104*(1+.16*q),RED,a); z=1+.16*mx(0,1-abs(ta-f-.35)/.25); c.save(); c.translate(270,398); c.scale(z,z); L_=txt(c,str(int(round(76+5*v))),0,0,150,RED if v>.5 else WHT,a,'l',0); c.restore(); txt(c,'beats a minute',270+L_+36,398,38,WHT,a,'l',0,'Bold'); pop(c,'+5',900,374,124,L,f,ta,a,'c',12); ecg(c,110,968,494,52,beat3,t,2.6,RED,a,5); txt(c,'Study of 18 men: 3.6 vs 8 hours of sleep',W/2,564,32,WHT,a,'c',7,'Bold')
    if n=='s4':
        a=sm(t,.05,.25); f=w(4,'6')-.06; v=sm(ta,f-.35,f+.3); card(c,150,190,780,300,a); txt(c,'BLOOD PRESSURE',W/2,242,34,(.84,.89,.96),a,'c',0,'Bold'); txt(c,f'{int(round(123+6*v))}/{int(round(76+3*v))}',W/2-20,390,150,RED if v>.5 else WHT,a,'c',0); txt(c,'mmHg',W/2-20,452,36,WHT,a,'c',0,'Bold'); pop(c,'+6',W/2+330,300,120,L,f,ta,a,'c',14)
    if n=='s5':
        x,y=at(n,'recL',t); u=w(5,'worse')-.12; z=w(5,'*sugar')-.10; pointer(c,mx(90,x),y,270,330,'INSULIN',dt(w(5,'respond')-.15),dot=CYA,sz=48); x,y=at(n,'doorA',t); pointer(c,x,y,780,330,'DOOR STAYS SHUT',dt(u)*(ta<z),sz=44); x,y=at(n,'sugar',t); pointer(c,x,y,790,330,'SUGAR STUCK OUTSIDE',dt(z),dot=ORG,sz=40)
    if n=='s6':
        v=w(6,'4',1)-.06; o=1-sm(ta,S[7]-.15,S[7]+.1); a=sm(ta,w(6,'Drivers')-.05,w(6,'Drivers')+.2)*o; b=sm(ta,v-.05,v+.45)
        if a>0:
            card(c,70,190,940,280,a); txt(c,'CRASH RATE BY HOURS OF SLEEP',108,240,32,(.84,.89,.96),a,'l',0,'Bold')
            for y,s,p,col in((262,'7+ h',1/4.6,GRN),(342,'4–5 h',(1+3.3*b)/4.6,RED)): txt(c,s,226,y+44,46,WHT,a,'r',0); rr(c,250,y,575*p,58,14); c.set_source_rgba(*col,a); c.fill()
            txt(c,'Drivers in crashes, AAA Foundation',W/2,446,29,WHT,.85*a,'c',0,'Bold')
        pop(c,'4x',912,398,112,L,v,ta,o,'c',16); q=S[7]+.12; pop(c,'ABOUT THE SAME AS THE',W/2,262,58,WHT,q,ta,1-sm(t,d-.12,d)); pop(c,'LEGAL ALCOHOL LIMIT',W/2,370,98,RED,w(7,'legal')-.06,ta,1-sm(t,d-.12,d),mw=960,ol=16)
    if n=='s7':
        a=sm(t,.1,.4); q0=w(8,'night',1)-.15; k=1+(6*min(1,mx(0,(ta-q0)/2.4)) if ta>q0 else 0)
        for i in range(7):
            on=i<int(k+1e-6) or i==0; z=1+.25*mx(0,1-abs(k-i-1.1)/.35) if i else 1; x=126+i*138; rr(c,x-60,206,120,150,26); c.set_source_rgba(.02,.04,.09,.84*a); c.fill_preserve(); c.set_source_rgba(1,1,1,.2*a); c.set_line_width(3); c.stroke(); c.save(); c.translate(x,264); c.scale(z,z); moon(c,-3,0,33,(L if i==0 and k<1.05 else RED) if on else (.35,.40,.50),a); c.restore(); txt(c,'4 h' if on else '',x,340,36,WHT,a,'c',0,'Bold')
        pop(c,'ONE BAD NIGHT IS OK',W/2,452,70,GRN,w(8,'bad')-.05,ta,1-sm(ta,q0-.1,q0+.05),mw=940); chip(c,W/2,1420,'HIGH BLOOD PRESSURE',dt(w(8,'high')-.06),RED,1,sz=48); chip(c,W/2,1530,'HEART DISEASE',dt(w(8,'*heart')-.06),RED,1,sz=48)
    if n=='s8':
        o=1-sm(ta,S[10]-.12,S[10]+.06); k=7*sm(ta,B['s8']+.15,w(9,'hours')); pop(c,'7+ HOURS',W/2,400,176,GRN,w(9,'*7')-.06,ta,o,ol=20); txt(c,'MOST ADULTS NEED',W/2,238,62,WHT,sm(t,.1,.3)*o,'c',12); blocks(c,84,460,102,54,14,8,k,o,GRN,WHT,0,ta); q=dt(S[10]+.10,.25)
        if q>0: v=back(q); c.save(); c.translate(W/2,330); c.scale(v,v); bubble(c,-420,-120,840,200,1,(.98,.98,1)); txt(c,'COMMENT YOUR HOURS',0,-34,62,(.05,.07,.13),1,'c',0,mw=760); txt(c,'I sleep __ hours',0,44,54,(.80,.14,.14),1,'c',0,'Bold'); c.restore()
    if n not in('s1','s8'): source(c,'Sources: Hypertension 1996  •  JCEM 2010  •  AAA Foundation 2016  •  CDC  •  Illustration',.8*vis(ta,B['s2'],B['s8']))
TR=dict(s2='zoom',s3='zoom',s4='zoom',s5='zoom',s6='whipL',s7='zoom',s8='zoom')
PUNCH=[(w(0,'*heart'),.05,.6,.5,.52),(w(2,'cut'),.06,.4,.5,.45),(w(3,'5'),.05,.6,.5,.48),(w(4,'6'),.05,.4,.5,.5),(w(8,'high'),.05,.5,.5,.48)]
FLASH=[(w(2,'cut')-.05,.22,(255,70,40),.42),(B['s6']+EVS['s6']['four'],.25,(255,240,210),.35)]
main(overlay,TR,PUNCH,FLASH,skip0=4,POST=POST)
