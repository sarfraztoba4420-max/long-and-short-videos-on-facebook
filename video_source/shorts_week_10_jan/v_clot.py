from fin import *
RATE=1.9e6/60; T0=0.; STOP=w(6,'floods')+.05      # average number of brain cells lost in a large stroke, per second
def lost(ta): return RATE*max(0,min(ta,STOP)-T0)
def counter(c,ta,a,y=196,big=False):      # keeps running while the viewer watches, stops when blood is back
    if a<=0: return
    done=sm(ta,STOP,STOP+.15); col=tuple(lerp(q,g,done) for q,g in zip(RED,GRN)); s=f'{int(lost(ta)):,}'; card(c,W/2-330,y,660,126,a,30); txt(c,'BRAIN CELLS LOST WHILE YOU WATCH' if done<.5 else 'LOSS STOPPED',W/2,y+42,29,(.84,.88,.95),a,'c',0,'Bold'); font(c,64,'Black'); Lm=tw(c,'8,888,888'); z=1+.14*max(0,1-abs(ta-STOP-.1)/.2); c.save(); c.translate(W/2,y+102); c.scale(z,z); txt(c,s,0,0,62,col,a,'c',0); c.restore()
    if done<.5 and math.sin(ta*9)>0: c.arc(W/2-298,y+32,10,0,7); c.set_source_rgba(*RED,a); c.fill()
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln); o=1-sm(t,d-.14,d)
    if n not in('b1','b8','b9','b10','b11','b12'): counter(c,ta,sm(ta,B['b2'],B['b2']+.15)*(1-sm(ta,B['b8']-.15,B['b8'])))
    if n=='b1':
        x,y=at(n,'clot',t); ring(c,x,y,86,ta,RED,1-sm(t,d-.2,d)); b=w(0,'2'); pop(c,'THIS CLOT KILLS ALMOST',W/2,250,68,WHT,-1,ta,o,mw=940); pop(c,'2 MILLION',W/2,398,158,YEL,-1,ta,o,ol=20,mw=930,beat=b); pop(c,'BRAIN CELLS A MINUTE',W/2,484,68,WHT,-1,ta,o,mw=940,beat=w(0,'minute'))
        card(c,190,1420,700,132,sm(t,.3,.55)*o); txt(c,'LOST SINCE THIS VIDEO STARTED',W/2,1464,30,(.84,.88,.95),sm(t,.3,.55)*o,'c',0,'Bold'); txt(c,f'{int(lost(ta)):,}',W/2,1530,66,RED,sm(t,.3,.55)*o,'c',0)
    if n=='b2': pop(c,'DOCTORS CAN',W/2,450,84,WHT,B[n]+.02,ta,o); pop(c,'PULL IT OUT',W/2,560,122,YEL,w(1,'pull')-.08,ta,o,mw=950)
    if n=='b3': x,y=at(n,'leg',t); pointer(c,x-10,y-10,250,760,'TOP OF THE LEG',dt(w(2,'leg')-.35)); x,y=at(n,'wrist',t); pointer(c,x+10,y-10,790,600,'OR THE WRIST',dt(w(2,'wrist')-.15))
    if n=='b4':
        for key,wd,s_,lx,ly in(('heart','heart','PAST THE HEART',760,560),('neck','neck','THROUGH THE NECK',300,700),('brain','brain','INTO THE BRAIN',760,540)):
            x,y=at(n,key,t); a0=w(3,wd)-.22; a1=(w(3,'neck') if wd=='heart' else w(3,'brain') if wd=='neck' else B[n]+d+1)-.28; (330<y<1700 and ta<a1) and pointer(c,x,y,lx,ly,s_,dt(a0),dot=YEL)
    if n=='b5': x,y=at(n,'mesh',t); pointer(c,min(960,x),min(1500,y),770,480,'TINY METAL MESH',dt(w(4,'mesh')-.1)*(ta<w(4,'grabs')-.25)); x,y=at(n,'clot',t); pop(c,'GOT IT!',W/2,500,140,GRN,w(4,'grabs')-.02,ta,o)
    if n=='b6':
        su,pu=w(5,'Suction'),w(5,'pull'); pop(c,'SUCTION ON',W/2,470,112,CYA,su-.02,ta,1-sm(ta,pu-.75,pu-.62),mw=950); pop(c,'SLOW PULL',W/2,470,122,YEL,pu-.62,ta,o,mw=950)
        for k in range(3): u=(ta*1.6+k/3)%1; arrow(c,(300,540,780)[k],1130-420*u,-90,96,CYA,.8*math.sin(math.pi*u)*sm(ta,su,su+.2)*o)
    if n=='b7': pop(c,'OUT IT COMES',W/2,470,122,YEL,w(6,'Out')-.05,ta,o,mw=950)
    if n=='b7b': pop(c,'BLOOD IS BACK',W/2,470,118,GRN,w(6,'floods')-.02,ta,o,mw=950)
    if n=='b8':
        x,y=at(n,'dead',t); pointer(c,x,y,270,700,'ALREADY LOST',dt(B[n]+.35)*o,dot=(.55,.50,.58)); x,y=at(n,'risk',t); pointer(c,x,y,760,600,'CAN STILL BE SAVED',dt(B[n]+.80)*o,dot=ORG)
        q=w(7,'24'); a=sm(ta,q-.35,q-.1)*o; h=24*sm(ta,q-.30,q+.55)
        if a>0: dial(c,240,330,118,(h%12),(h%1)*60,a,sector=(0,min(12,h),YEL)); pop(c,'UP TO',400,300,56,WHT,q-.2,ta,o,'l'); pop(c,'24 HOURS',398,398,108,YEL,q-.02,ta,o,'l',mw=580); pop(c,'FOR SOME PATIENTS',400,452,42,WHT,q+.2,ta,o,'l',9,'Bold')
    if n=='b9':
        cst=w(8,'costs'); pop(c,'EVERY MINUTE',W/2,270,92,WHT,B[n]+.10,ta,o,mw=940); pop(c,'COSTS MORE BRAIN',W/2,372,92,RED,cst-.05,ta,o,mw=950)
        card(c,150,1400,780,190,sm(t,.15,.4)*o); m=1+9*sm(t,.35,d-.35); txt(c,f'{int(m+.01)} MINUTE'+('S' if m>=1.99 else ''),190,1462,44,WHT,sm(t,.15,.4)*o,'l',0,'Bold'); txt(c,f'{1.9*int(m+.01):.1f} MILLION',890,1462,50,RED,sm(t,.15,.4)*o,'r',0); bar(c,190,1500,700,40,m/10,RED,sm(t,.15,.4)*o)
    if n=='b10':
        F=[('FACE DROOPS','Face'),('ARM IS WEAK','Arm'),('SPEECH IS STRANGE','Speech')]; cl=w(9,'Call')
        for k,(s_,wd) in enumerate(F):
            tk_=w(9,wd)-.05; q=dt(tk_,.24); a=1-sm(ta,cl-.12,cl+.05)
            if q>0 and a>0: k_=back(q); c.save(); c.translate(W/2,240+k*96); c.scale(k_,k_); font(c,56,'Black'); L=tw(c,s_)+150; rr(c,-L/2,-44,L,82,41); c.set_source_rgba(.75,.08,.10,.92*a); c.fill_preserve(); c.set_source_rgba(1,1,1,.85*a); c.set_line_width(4); c.stroke(); tick(c,-L/2+58,-3,44,WHT,a,.22); txt(c,s_,-L/2+104,17,56,WHT,a,'l',0); c.restore()
        if ta>cl-.05: pop(c,'CALL',W/2,300,96,WHT,cl-.05,ta); pop(c,'911',W/2,470,190,RED,cl+.12,ta,ol=22); ico_phone(c,W/2+290,440,330*back(dt(cl+.1,.25)),ta)
    if n=='b11':
        dr,wa,sa=w(10,'drive'),w(10,'wait'),w(10,'Save'); a=1-sm(ta,sa-.28,sa-.12)
        pop(c,"DON'T DRIVE",W/2,320,112,RED,dr-.25,ta,a,mw=930); pop(c,"DON'T WAIT",W/2,450,112,RED,wa-.25,ta,a,mw=930); f_=sm(ta,sa+.05,sa+.2); q=dt(sa-.1,.24)
        if q>0: pop(c,'SAVE THIS',W/2-60,390,122,YEL,sa-.1,ta); ico_save(c,W/2+390,346,150*back(q)*(1+.2*max(0,1-abs(ta-sa-.15)/.15)),1,f_); burst(c,W/2+390,346,sa+.08,ta,20,3,.9)
    if n=='b12':
        ls,yo,fo=w(11,'save'),w(11,'you',1),w(11,'Follow'); medal(c,W/2,300,92,ta,B[n]+.25,1); pop(c,'YOU CAN SAVE A LIFE NOW',W/2,590,72,WHT,ls-.1,ta,1-sm(ta,yo-.35,yo-.22),mw=950); pop(c,'PEOPLE LIKE YOU',W/2,574,84,WHT,yo-.22,ta,mw=950); pop(c,'BELONG HERE',W/2,674,104,YEL,yo+.12,ta,mw=950); follow(c,W/2,1452,fo-.10,ta,tap=.45,sz=70)
        a=sm(ta,yo+.55,yo+.80); (a>0) and (window(c,clip('c1',.2+(ta-yo-.55)),W/2,946,470,400,a,40,YEL,9,zoom=1.0),nexttag(c,W/2,748,'NEXT: A HOLE IN THIS HEART',a,34))
    source(c,'Sources: Saver, Stroke 2006  •  AHA/ASA 2026 guideline  •  Illustration, not to scale',.8*vis(ta,B['b2'],B['b10']),1700)
TR=dict(b2='zoom',b3='whipU',b4='zoom',b5='zoom',b6='cut',b7='cut',b7b='whipU',b8='cut',b9='zoom',b10='whipL',b11='zoom',b12='zoom')
PUNCH=[(w(0,'2'),.06,.5,.5,.55),(w(1,'pull'),.07,.5,.5,.55),(w(4,'grabs'),.07,.5,.5,.6),(w(6,'floods'),.06,.6,.5,.5),(w(8,'costs'),.05,.5,.45,.5),(w(9,'Call'),.07,.7,.5,.4),(w(10,'Save'),.05,.5,.5,.4)]
FLASH=[(w(0,'2'),.18,(255,90,70),.25),(w(4,'grabs'),.16,(230,255,240),.25),(w(6,'floods'),.20,(180,255,200),.30),(w(9,'Call'),.20,(255,60,50),.30)]
main(overlay,TR,PUNCH,FLASH,skip0=0,hide=(0,),capy=dict(b12=1250))
