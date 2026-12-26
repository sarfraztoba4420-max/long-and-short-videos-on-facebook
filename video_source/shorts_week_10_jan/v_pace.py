from fin import *
def trace(c,x0,x1,y,amp,beats,t,span=2.4,col=GRN,a=1,lw=7,spikes=(),bad=0):      # heart line from a list of beat times; spikes = pacemaker sparks
    if a<=0: return
    f=lambda q:sum(ecgw(max(0,min(.999,(q-b)/.80+.22)))*(0<(q-b)/.80+.22<1) for b in beats)+.012*math.sin(q*31); n=420; c.set_line_join(1); c.new_path()
    for k in range(n+1): q=t-span*(1-k/n); c.line_to(x0+(x1-x0)*k/n,y-f(q)*amp)
    c.set_source_rgba(0,0,0,.55*a); c.set_line_width(lw*2.2); c.stroke_preserve(); c.set_source_rgba(*col,a); c.set_line_width(lw); c.stroke()
    for s_ in spikes:
        if t-span<s_<=t: x=x0+(x1-x0)*(1-(t-s_)/span); c.move_to(x,y+amp*.25); c.line_to(x,y-amp*1.25); c.set_line_width(lw*.9); c.set_source_rgba(*YEL,a); c.stroke()
    c.arc(x1,y-f(t)*amp,lw*1.8,0,7); c.set_source_rgba(1,1,1,a); c.fill()
def battery(c,x,y,ww,hh,p,a,col=GRN):
    rr(c,x,y,ww,hh,28); c.set_source_rgba(.03,.05,.11,.88*a); c.fill_preserve(); c.set_source_rgba(1,1,1,a); c.set_line_width(8); c.stroke(); rr(c,x+ww+6,y+hh*.30,22,hh*.40,8); c.set_source_rgba(1,1,1,a); c.fill(); n=5; g=(ww-24-(n-1)*12)/n
    for k in range(n): q=sm(p*n-k); q>0 and (rr(c,x+12+k*(g+12),y+12,g,hh-24,14),c.set_source_rgba(*col,a*q),c.fill())
P0=[-.55,.26,1.02,4.32,5.02,5.8]; P4=[B['e4']+q for q in(-.35,.45,1.20)]+[B['e4']+4.95]; P8=[B['e8']+q for q in(-.44,.36,1.16,3.62,4.42)]; PX=[.26+.80*k for k in range(80)]
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln); o=1-sm(t,d-.14,d); series(c,5,vis(ta,B['e2']+.1,B['e11']-.1,.25,.2)*(n!='e6'))
    if n=='e1':
        st,bk=EVS['e1']['stop'],EVS['e1']['back']; run_=st<ta<bk; pop(c,'THIS HEART',W/2,250,96,WHT,-1,ta,o); pop(c,'KEEPS STOPPING',W/2,370,112,YEL,-1,ta,o,ol=18,mw=940,beat=w(0,'stopping')); card(c,110,1392,860,244,o); q=max(0,min(ta,bk)-st); col=RED if run_ else GRN; trace(c,146,934,1580,86,P0,ta,2.2,col,o); txt(c,'NO HEARTBEAT' if run_ else 'BEATING',150,1450,40,col,o,'l',0,'Black'); txt(c,f'{q:.1f} s',930,1454,58,col if ta>st else WHT,o,'r',0)
        for l,s_ in((1,'1'),(2,'2'),(3,'3')): a0=S[l]; e=1-(sm(ta,a0+.62,a0+.92) if l<3 else sm(ta,bk-.06,bk+.06)); (a0-.02<ta<a0+.95) and pop(c,s_,W/2,1000,430,WHT,a0-.05,ta,.94*e,ol=26)
        pop(c,"IT'S BACK",W/2,560,120,GRN,bk+.02,ta,o)
    if n=='e2': sp,he=w(4,'spark'),w(4,'here'); x,y=at(n,'sa',t); pop(c,'EVERY HEARTBEAT',W/2,320,88,WHT,B[n]+.05,ta,o,mw=950); pop(c,'STARTS WITH A SPARK',W/2,420,84,YEL,sp-.08,ta,o,mw=950); ring(c,x,y,96,ta,YEL,sm(ta,he-.25,he)*o); pointer(c,x-10,y+90,300,1090,'RIGHT HERE',dt(he-.15)*o,dot=YEL)
    if n=='e3': wi,sq=w(5,'wiring'),w(5,'squeezes'); x,y=at(n,'av',t); pointer(c,x,y,300,470,"THE HEART'S WIRING",dt(wi-.25)*(ta<sq-.25),dot=YEL); pop(c,'MUSCLE SQUEEZES',W/2,360,98,RED,sq-.12,ta,o,mw=950)
    if n=='e4':
        fa=w(6,'fails'); x,y=at(n,'cut',t); pop(c,'WIRING FAILS',W/2,320,112,RED,fa-.08,ta,o,mw=950); card(c,110,1392,860,190,sm(t,.1,.35)*o); trace(c,146,934,1530,96,P4,ta,2.6,YEL if ta<w(6,'pause')-.1 else RED,sm(t,.1,.35)*o); L_=[('SKIPS','skip'),('SLOWS DOWN','slow'),('PAUSES','pause')]
        cur=[k for k,(_,wd) in enumerate(L_) if ta>=w(6,wd)-.06]
        for k in cur: s_,wd=L_[k]; pop(c,s_,(230,540,850)[k],440,58,YEL if k==cur[-1] else WHT,w(6,wd)-.06,ta,o,ol=12,mw=300)
    if n=='e5': bo,wi=w(7,'box'),w(7,'wires'); x,y=at(n,'box',t); pointer(c,x+10,y-20,760,520,'BOX UNDER THE SKIN',dt(bo-.10),dot=BLU); x,y=at(n,'lead',t); pointer(c,x-10,y-10,270,680,'WIRES INSIDE',dt(wi-.10),dot=YEL); pop(c,'THE USUAL FIX',W/2,340,96,WHT,B[n]+.08,ta,1-sm(ta,bo+.3,bo+.45),mw=940)
    if n=='e6':
        th,wh,vi=w(8,'this'),w(8,'whole'),w(8,'vitamin'); pop(c,'A WHOLE PACEMAKER',W/2,250,86,YEL,wh-.10,ta,o,mw=950); (x0,y0),(x1,y1)=at(n,'ct',t),at(n,'cb',t); a=sm(ta,wh+.30,wh+.55)*o*(1 if 60<x0<1000 else 0)*(1-sm(abs(x0-x1),50,120))
        if a>0:      # ruler runs beside the device and turns with it
            th_=.55*(1-sm(t,3.822,4.322)); cx_,cy_=at(n,'cap',t); L=y1-y0; c.save(); c.translate(cx_,cy_); c.rotate(th_); c.translate(L*.195,0); c.set_line_width(7); c.set_source_rgba(1,1,1,a); [(c.move_to(-20,q),c.line_to(20,q),c.stroke()) for q in(-L/2,L/2)]; c.move_to(0,-L/2); c.line_to(0,-52); c.stroke(); c.move_to(0,L/2); c.line_to(0,120); c.stroke(); c.translate(0,34); c.rotate(-th_); txt(c,'1 INCH' if th_>.02 else '1 IN',85*th_/.55,0,54,WHT,a,'c',12); c.restore()
        x,y=at(n,'vt',t); (x<1000) and pointer(c,x,y+20,min(850,x),y-70,'VITAMIN',dt(vi-.36)*o,dot=ORG)
    if n=='e7': x,y=at(n,'tip',t); pointer(c,x+8,y-10,770,560,'UP A LEG VEIN',dt(w(9,'vein')-.35)*o,dot=GRN)
    if n=='e7b': pop(c,'HOOKS ON',W/2,340,128,YEL,w(9,'hooks')-.05,ta,o)
    if n=='e8':
        li,mi,sp=w(10,'listens'),w(10,"doesn't"),w(10,'spark'); a=sm(t,.05,.3)*o; card(c,90,1392,900,214,a); trace(c,130,950,1560,92,P8,ta,3.1,GRN if ta<mi-.05 else RED if ta<sp+.02 else YEL,a,spikes=(B[n]+3.56,)); pop(c,'IT LISTENS',W/2,330,112,GRN,li-.08,ta,1-sm(ta,mi-.55,mi-.4),mw=940); pop(c,'BEAT MISSING',W/2,330,112,RED,mi-.10,ta,1-sm(ta,sp-.35,sp-.22),mw=950); pop(c,'SPARK SENT',W/2,330,124,YEL,sp-.10,ta,o,mw=950)
        for b in P8[1:3]:
            X=950-820*(ta-b)/3.1; (b<ta<b+3.1) and tick(c,X,1432,34,GRN,a,.24)
    if n=='e9': fv=w(11,'5'); pop(c,'BATTERY LASTS',W/2,300,88,WHT,B[n]+.05,ta,o,mw=940); y_=int(5+10*sm(ta,fv+.05,w(11,'years')+.1)); pop(c,f'5 TO {y_} YEARS' if y_>5 else '5 YEARS',W/2,420,112,GRN,fv-.08,ta,o,mw=950); battery(c,W/2-240,1400,470,140,sm(ta,B[n]+.1,w(11,'years')+.1),sm(t,.05,.3)*o)
    if n=='e10': pop(c,'EVER FAINTED',W/2,300,104,WHT,w(12,'fainted')-.25,ta,o,mw=950); pop(c,'FOR NO REASON?',W/2,406,108,YEL,w(12,'reason')-.35,ta,o,mw=950)
    if n=='e10b': ge,ck=w(12,'Get'),w(12,'checked'); a1=1-sm(ta,ge-.2,ge-.08); pop(c,"DON'T SHRUG",W/2,300,104,WHT,B[n]+.02,ta,a1,mw=950); pop(c,'IT OFF',W/2,410,112,YEL,B[n]+.22,ta,a1); pop(c,'GET YOUR HEART',W/2,300,96,WHT,ge-.08,ta,o,mw=950); pop(c,'CHECKED',W/2,418,128,GRN,ck-.08,ta,o); a=sm(t,.05,.3)*o; card(c,110,1392,860,190,a); trace(c,146,850,1530,92,PX,ta,2.4,GRN,a); q=dt(ck,.22); q>0 and (c.arc(912,1486,46*back(q),0,7),c.set_source_rgba(.10,.72,.36,a),c.fill(),tick(c,912,1482,44*back(q),WHT,a,.24))
    if n=='e11': pop(c,'WOULD YOU TRUST',W/2,290,88,WHT,B[n]+.05,ta,o,mw=950); pop(c,'A MACHINE THIS SMALL?',W/2,390,82,YEL,B[n]+.30,ta,o,mw=960); yesno(c,560,ta,w(13,'trust')+.35,76); x,y=at(n,'cap',t); ring(c,x,y,120,ta,YEL,sm(ta,w(13,'small')-.4,w(13,'small'))*o,1)
    if n=='e12':
        fo,nx,sy=w(14,'follow'),w(14,'next'),w(14,'symptom'); tp=sy+.55; a=sm(ta,nx-.25,nx); op=sm(ta,tp+.02,tp+.25); pop(c,'FOLLOW',W/2,310,130,WHT,fo-.10,ta,1-sm(ta,nx-.25,nx-.12)); pop(c,'NEXT: THE SYMPTOM',W/2,290,80,WHT,nx-.05,ta,mw=950); pop(c,'YOU KEEP IGNORING',W/2,392,92,YEL,sy+.05,ta,mw=950)
        if a>0:
            im=cv2.GaussianBlur(cv2.resize(clip('d10',3.0+(ta-nx)*.8),(288,512)),(0,0),lerp(11,8,op)); window(c,im,W/2,(800 if a>=1 else 800+(1-back(a))*300),520,600,a,46,GOLD,10,dim=lerp(.42,.16,op),zoom=1.25); lock(c,W/2,770+6*math.sin(ta*5)*(1-op),250*(1+.12*max(0,1-abs(ta-tp-.08)/.15)),back(a),op); burst(c,W/2,790,tp+.02,ta,46,13,1.4,v=900)
        follow(c,W/2,1452,fo-.02,ta,tap=tp-fo+.02,sz=66,label='FOLLOW TO UNLOCK',done="YOU'RE IN")
    source(c,'Sources: Cleveland Clinic  •  FDA  •  Illustration, slowed down, not to scale',.8*vis(ta,B['e2'],B['e10']),1700)
TR=dict(e2='cut',e3='zoom',e4='zoom',e5='whipL',e6='zoom',e7='whipU',e7b='cut',e8='zoom',e9='whipL',e10='whipL',e10b='whipU',e11='zoom',e12='zoom')
PUNCH=[(S[1],.05,.35,.5,.5),(S[2],.07,.35,.5,.5),(S[3],.09,.35,.5,.5),(EVS['e1']['back'],.10,.3,.5,.5),(w(4,'spark'),.06,.4,.4,.45),(w(6,'fails'),.05,.5,.5,.45),(w(9,'hooks'),.06,.5,.6,.5),(w(10,'spark'),.07,.6,.6,.5),(w(12,'checked'),.05,.4,.5,.5)]
FLASH=[(EVS['e1']['back']+.02,.25,(255,235,200),.45),(w(4,'spark')+.02,.18,(255,240,170),.35),(w(6,'fails'),.18,(255,70,60),.25),(w(10,'spark')+.02,.20,(255,240,170),.40)]
main(overlay,TR,PUNCH,FLASH,skip0=0,hide=(0,1,2,3),capy=dict(e5=1480,e11=860,e12=1250))
