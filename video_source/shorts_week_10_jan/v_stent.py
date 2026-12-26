from fin import *
L=YEL
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln); series(c,1,vis(ta,B['a2']+.1,B['a10']-.1,.25,.2)*(n not in('a7',)))
    if n=='a1':
        b=w(0,'90'); o=1-sm(t,d-.16,d); x,y=at(n,'gap',t); ring(c,x+20,y,185,ta,RED,sm(ta,b-.15,b+.05)*o); pop(c,'THIS HEART ARTERY IS',W/2,246,68,WHT,-1,ta,o,mw=940); pop(c,'90% BLOCKED',W/2,392,152,YEL,-1,ta,o,ol=20,mw=930,beat=b)
    if n=='a2':
        x,y=at(n,'spot',t); a=sm(t,.25,.5)*(1-sm(t,d-.15,d)); ring(c,x,y,92,ta,RED,a); pointer(c,x-60,y-70,300,640,'BLOCKED HERE',dt(B[n]+.35)*(ta<B[n]+d-.12)); pop(c,'NO OPEN CHEST',W/2,360,112,GRN,w(1,'without')-.05,ta,1-sm(t,d-.12,d),mw=960)
    if n=='a3': x,y=at(n,'wrist',t); pointer(c,x-14,y-10,330,900,'WAY IN: THE WRIST',dt(w(2,'wrist')-.75))
    if n=='a4': x,y=at(n,'tip',t); pointer(c,x-10,y-10,300,640,'THIN TUBE',dt(w(3,'tube')-.1)*(ta<w(3,'way'))); x,y=at(n,'heart',t); pointer(c,x-40,y+30,320,1090,'HEART',dt(w(3,'heart')-.25),dot=RED)
    if n=='a5':
        x,y=at(n,'tip',t); pointer(c,x-8,y-30,270,560,'WIRE',dt(w(4,'wire')-.05)*(ta<w(4,'thinner')-.05)); a=vis(ta,w(4,'thinner')-.10,B['a6'],.18,.15)
        if a>0:      # real sizes, both drawn to the same scale
            card(c,120,262,840,290,a); s=190; u=sm(ta,w(4,'thinner')-.05,w(4,'pencil')-.1); v=sm(ta,w(4,'pencil')-.1,w(4,'pencil')+.15)
            for yy_,mm,nm,col,q in((346,.36,'WIRE',(.86,.90,.96),u),(484,.50,'PENCIL LEAD',(.36,.39,.45),v)):
                h=mm*s; txt(c,nm,164,yy_-h/2-14,34,WHT,a*q,'l',0,'Bold'); rr(c,160,yy_-h/2,500*q+1,h,h*.4); g=cairo.LinearGradient(0,yy_-h/2,0,yy_+h/2); g.add_color_stop_rgba(0,*(min(1,z*.75) for z in col),a*q); g.add_color_stop_rgba(.35,*(min(1,z*1.35) for z in col),a*q); g.add_color_stop_rgba(1,*(z*.45 for z in col),a*q); c.set_source(g); c.fill(); txt(c,f'{mm:.2f} mm'.replace('0.50','0.5'),928,yy_+16,48,YEL if nm=='WIRE' else WHT,a*q,'r',0)
    if n=='a6': pointer(c,*(lambda p:(p[0]+20,max(330,min(p[1],1000))))(at(n,'bal',t)),270,540,'BALLOON',dt(w(5,'balloon')-.05)*(ta<w(5,'metal')-.1),dot=BLU); x,y=at(n,'mesh',t); pointer(c,x+60,max(560,y),780,470,'STENT (METAL MESH)',dt(w(5,'metal')-.08))
    if n=='a7':
        i=w(6,'inflates'); s=w(6,'aside'); k=w(6,'locks'); p=.10+.86*sm(ta,i-.05,s+.25); gauge(c,p,sm(t,.05,.3)*(1-sm(t,d-.15,d)),'ROOM FOR BLOOD',ta)
        for key,sg in(('plq',1),('plq2',-1)): x,y=at(n,key,t); q=vis(ta,s-.35,s+.55,.15,.2); arrow(c,x+sg*(-30+46*sm(ta,s-.3,s+.1)),y,0 if sg>0 else 180,120,YEL,q)
        pop(c,'LOCKED OPEN',W/2,340,122,GRN,k-.06,ta,1-sm(t,d-.12,d),mw=960)
    if n=='a8':
        o1,o2,r=w(7,'out'),w(7,'stays'),w(7,'rushes'); pop(c,'BALLOON OUT',W/2,340,92,BLU,o1-.3,ta,1-sm(ta,o2-.5,o2-.38)); pop(c,'STENT STAYS',W/2,340,92,WHT,o2-.38,ta,1-sm(ta,r-.35,r-.22)); pop(c,'BLOOD IS BACK',W/2,350,116,RED,r-.2,ta,1-sm(t,d-.12,d),mw=960)
        q=sm(ta,r-.1,r+.2)*(1-sm(t,d-.15,d))
        for k in range(3): u=(ta*1.5+k/3)%1; arrow(c,W/2+(-200,0,200)[k]*1.0,560+520*u,90,110,WHT,q*.75*math.sin(math.pi*u))
    if n=='a9': x,y=at(n,'strut',t); pointer(c,x-20,y,330,470,'MEDICINE COATING',dt(w(8,'medicine')-.1)*(ta<w(8,'keep')+.2),dot=GRN); x,y=at(n,'wall',t); pointer(c,min(990,x),y-60,600,470,'STOPS IT CLOSING AGAIN',dt(w(8,'keep')+.25),dot=GRN)
    if n=='a10':
        ms,on,dn=w(9,'miss'),w(9,'one'),w(9,"doesn't"); pop(c,'WHAT PEOPLE MISS',W/2,330,96,YEL,B[n]+.10,ta,1-sm(ta,on-.75,on-.6),mw=960); x,y=at(n,'stent',t); q=vis(ta,on-.55,B['a11'],.2,.15); ring(c,x,y,86,ta,GRN,q*(1-.45*sm(ta,dn-.1,dn+.1)),1)
        if q>0 and ta<dn-.12: pointer(c,x-50,y-60,300,600,'1 SPOT FIXED',dt(on-.35),dot=GRN)
        pop(c,'NOT A CURE',W/2,350,136,RED,dn-.02,ta,1-sm(t,d-.14,d),ol=18,mw=960)
        for k in range(5): x,y=at(n,f's{k}',t); tk_=w(9,'cure')-.10+k*.13; a=min(1,dt(tk_,.18))*(1-sm(t,d-.14,d)); (a>0 and 40<x<1040 and 500<y<1720) and ring(c,x,y,58+16*(1-back(a)),ta+k*.3,RED,a,1)
    if n=='a11':
        nv,bt,dc=w(10,'never'),w(10,'blood'),w(10,'doctor'); pop(c,'NEVER STOP',W/2,300,132,RED,nv-.05,ta,1,ol=18); pop(c,'YOUR BLOOD THINNERS',W/2,404,72,WHT,bt-.05,ta,1,mw=940); pop(c,'ON YOUR OWN',W/2,494,72,WHT,bt+.28,ta); x,y=at(n,'clot',t); pointer(c,x+40,y,800,760,'A CLOT CAN FORM',dt(bt+.55)); chip(c,W/2,1440,'ASK YOUR DOCTOR FIRST',dt(dc-.25),GRN)
    if n=='a12':
        s=w(11,'Send'); pop(c,'KNOW SOMEONE',W/2,280,86,WHT,B[n]+.05,ta); pop(c,'WITH A STENT?',W/2,390,110,YEL,B[n]+.35,ta,mw=960); q=dt(s-.08,.25)
        if q>0: k=back(q)*(1+.05*math.sin(ta*9)); c.save(); c.translate(W/2,600); c.scale(k,k); rr(c,-205,-62,410,124,62); c.set_source_rgba(.10,.46,1,1); c.fill_preserve(); c.set_source_rgba(1,1,1,1); c.set_line_width(6); c.stroke(); c.new_path(); c.move_to(-158,-30); c.line_to(-88,0); c.line_to(-158,30); c.line_to(-146,0); c.close_path(); c.set_source_rgba(1,1,1,1); c.fill(); txt(c,'SEND IT',44,22,62,WHT,1,'c',0); c.restore()
    if n=='a13':
        f,se,nx,cl=w(12,'Follow'),w(12,'front'),w(12,'next'),w(12,'clot'); g=sm(ta,cl-.06,cl+.42); tt=max(0,ta-nx+.25); a=sm(ta,nx-.25,nx-.02)
        ticket(c,W/2,380,ta,f+.12,al=1-g); follow(c,W/2,642,f-.02,ta,tap=.92,al=1-g)
        if a>0:
            cx,cy,ww,hh,r=grow(g,W/2,(1010 if a>=1 else 1010+(1-back(a))*300),430,470); window(c,clip('b6',.15+tt*1.0) if tt<1.35 else clip('b7',tt-1.35) if tt<2.3 else clip('b7b',tt-2.3),cx,cy,ww,hh,a,r,YEL,10*(1-g)); nexttag(c,W/2,cy-hh/2+4 if g<.02 else 330,'NEXT VIDEO',a*(1-sm(g,0,.3))); 
            if g>0: pop(c,'NEXT: A CLOT COMES OUT',W/2,330,78,WHT,cl+.30,ta,mw=950); pop(c,'OF A LIVING BRAIN',W/2,436,96,YEL,cl+.62,ta,mw=950); follow(c,W/2,1500,cl+.62,ta,tap=9,sz=54,label='FOLLOW TO SEE IT')
TR=dict(a2='zoom',a3='whipU',a4='zoom',a5='zoom',a6='whipU',a7='cut',a8='cut',a9='zoom',a10='whipL',a11='zoom',a12='whipU',a13='zoom')
PUNCH=[(w(0,'90'),.07,.6,.45,.52),(w(2,'wrist'),.06,.5,.6,.7),(w(4,'crosses'),.05,.5,.5,.55),(w(6,'locks'),.06,.6,.5,.5),(w(7,'rushes'),.06,.5,.5,.5),(w(9,"doesn't"),.06,.6,.5,.5),(w(10,'never'),.05,.4,.5,.4)]
FLASH=[(w(0,'90'),.18,(255,90,70),.28),(w(6,'inflates')+.02,.18,(235,245,255),.35),(w(9,"doesn't"),.20,(255,60,50),.30)]
main(overlay,TR,PUNCH,FLASH,skip0=0,hide=(0,),capy=dict(a3=1000,a13=1360))
