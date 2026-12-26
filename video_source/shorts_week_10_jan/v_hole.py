from fin import *
def cells(c,x0,y0,x1,y1,ta,a,col,n=5,sz=15):      # little cells that run along a line
    for k in range(n): u=(ta*.9+k/n)%1; q=a*math.sin(math.pi*u); x,y=lerp(x0,x1,u),lerp(y0,y1,u)+10*math.sin(u*9+k); c.save(); c.translate(x,y); c.scale(1,.78); c.arc(0,0,sz,0,7); c.restore(); c.set_source_rgba(*col,q); c.fill_preserve(); c.set_source_rgba(0,0,0,.35*q); c.set_line_width(4); c.stroke()
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln); o=1-sm(t,d-.14,d); series(c,3,vis(ta,B['c2']+.1,B['c11']-.1,.25,.2))
    if n=='c1': x,y=at(n,'hole',t); h=w(0,'hole'); ring(c,x,y,lerp(74,118,sm(t,0,2)),ta,YEL,1-sm(t,d-.2,d)); pop(c,"THERE'S A HOLE",W/2,300,128,YEL,-1,ta,o,ol=18,mw=940,beat=h); pop(c,'IN THIS HEART',W/2,400,88,WHT,-1,ta,o,mw=940); pop(c,'AND THEY HAVE NO IDEA',W/2,1450,70,WHT,w(0,'idea')-.55,ta,o,mw=940)
    if n=='c2':
        x,y=at(n,'hole',t); X,Y=at(n,'holeR',t); LX,LY=at(n,'holeL',t); lk=w(1,'leaks'); pointer(c,LX,LY,800,380,'LEFT SIDE',dt(B[n]+.30),dot=RED); pointer(c,X,Y,250,480,'RIGHT SIDE',dt(B[n]+.55),dot=BLU)
        a=sm(ta,lk-.15,lk+.15)*o; an=math.degrees(math.atan2(Y-LY,X-LX)); u=.5+.5*math.sin(ta*7); arrow(c,x-14*u*math.cos(math.radians(an))*-1,y+14*u*math.sin(math.radians(an)),an,190,YEL,a)
    if n=='c3':
        yr=w(2,'years'); k=1+34*sm(ta,yr-.05,B[n]+d-.35)**1.2; a=sm(t,.05,.25)*o; card(c,W/2-250,214,500,150,a,30); txt(c,'YEARS PASS',W/2,258,32,(.84,.88,.95),a,'c',0,'Bold'); txt(c,f'+{int(k)}',W/2,342,82,YEL,a,'c',0)
        s_=w(2,'stretches'); x,y=at(n,'tric',t); q=sm(ta,s_-.35,s_+.1)*o; pointer(c,x-60,y+20,300,520,'RIGHT SIDE STRETCHES',dt(s_-.35)*o,dot=BLU)
        for an in(150,205,95): r_=lerp(40,115,sm(ta,s_-.3,s_+.4)); arrow(c,x-40+r_*math.cos(math.radians(an))*1.2,y+30+r_*math.sin(math.radians(an))*1.2,an,92,YEL,q)
    if n=='c3b':
        l=w(2,'lungs'); x,y=at(n,'lung',t); X,Y=at(n,'lungR',t); hx,hy=at(n,'heart',t); pop(c,'TOO MUCH BLOOD',W/2,330,104,RED,w(2,'much')-.05,ta,o,mw=950); pop(c,'IN THE LUNGS',W/2,428,84,WHT,l-.12,ta,o,mw=940); a=sm(t,.1,.35)*o; cells(c,hx,hy-60,x,y-40,ta,a,RED,5,14); cells(c,hx,hy-60,X,Y-40,ta+.4,a,RED,5,14)
    if n=='c4':
        th,pe=w(3,'thinner'),w(3,'pencil'); x,y=at(n,'plug',t); pointer(c,x,y-20,270,470,'THE FIX, FOLDED UP',dt(w(3,'fix')+.1)*(ta<th-.05),dot=GRN)
        pop(c,'THINNER THAN A PENCIL',W/2,330,88,YEL,th-.05,ta,o,mw=960); a=sm(ta,pe-.05,pe+.12)*o
        if a>0:
            for (k0,k1),s_ in((('tl','tr'),'TUBE'),(('pl','pr'),'PENCIL')): (x0,y0),(x1,y1)=at(n,k0,t),at(n,k1,t); yy_=max(y0,y1)+30; c.set_line_width(7); c.set_source_rgba(*(GRN if s_=='TUBE' else WHT),a); [(c.move_to(q,yy_-20),c.line_to(q,yy_+20),c.stroke()) for q in(x0,x1)]; c.move_to(x0,yy_); c.line_to(x1,yy_); c.stroke(); txt(c,s_,(x0+x1)/2,yy_+78,44,GRN if s_=='TUBE' else WHT,a,'c',10)
    if n=='c5': x,y=at(n,'tip',t); pointer(c,x+10,y-10,770,620,'UP A LEG VEIN',dt(w(4,'vein')-.35)*o)
    if n=='c5b': pop(c,'THROUGH THE HOLE',W/2,360,104,YEL,w(4,'through')-.06,ta,o,mw=950)
    if n=='c6': op=w(5,'opens'); pop(c,'DISC 1',W/2,320,120,GRN,w(5,'One')-.05,ta,o); pop(c,'OPENS ON THE FAR SIDE',W/2,414,62,WHT,op-.03,ta,o,mw=940)
    if n=='c7':
        th,se=w(6,'this'),w(6,'sealed'); pop(c,'DISC 2',W/2,320,120,GRN,w(6,'second')-.05,ta,1-sm(ta,se-.32,se-.2)); pop(c,'OPENS ON THIS SIDE',W/2,414,62,WHT,th-.15,ta,1-sm(ta,se-.32,se-.2),mw=940); pop(c,'SEALED',W/2-64,370,160,GRN,se-.06,ta,o,ol=20); x,y=at(n,'near',t); q=dt(se,.25); q>0 and burst(c,x,y,se+.02,ta,26,5,1.0)
        if q>0: z=back(q)*o; c.arc(W/2+372,312,58*z,0,7); c.set_source_rgba(.10,.72,.36,1); c.fill(); tick(c,W/2+372,308,56*z,WHT,min(1,z),.22)
    if n=='c8':
        mo,ow=w(7,'months'),w(7,'own'); p=sm(ta,mo-.2,B[n]+d-.35); a=sm(t,.1,.35)*o; card(c,150,1392,780,150,a); txt(c,'YOUR OWN TISSUE COVERS IT',190,1448,38,WHT,a,'l',0,'Bold'); bar(c,190,1476,700,34,p,GRN,a); pop(c,'YOUR BODY',W/2,330,104,WHT,ow-.15,ta,o); pop(c,'FINISHES THE JOB',W/2,430,94,GRN,ow+.18,ta,o,mw=950)
    if n=='c9':
        s_,ot=w(8,'Small'),w(8,'Others'); a1=1-sm(ta,ot-.28,ot-.15); pop(c,'NOT EVERY HOLE',W/2,300,92,WHT,B[n]+.05,ta,1-sm(ta,s_-.3,s_-.18),mw=950); pop(c,'NEEDS THIS',W/2,400,92,WHT,B[n]+.30,ta,1-sm(ta,s_-.3,s_-.18),mw=950); x,y=at(n,'hole',t); ring(c,x,y,110,ta,GRN,vis(ta,s_-.1,ot-.2,.2,.2),1); pop(c,'SMALL',W/2,310,122,GRN,s_-.06,ta,a1); pop(c,'MAY NEVER CAUSE TROUBLE',W/2,404,60,WHT,s_+.35,ta,a1,mw=950); pop(c,'OTHERS',W/2,310,122,ORG,ot-.06,ta,o); pop(c,'NEED SURGERY',W/2,410,84,WHT,w(8,'surgery')-.1,ta,o,mw=950)
    if n=='c10':
        on,fl,nv=w(9,'1'),w(9,'tiny'),w(9,'never'); a=sm(ta,on-.25,on-.05)*o; pop(c,'1 IN 4 ADULTS',W/2,310,118,YEL,on-.06,ta,o,mw=950)
        for k in range(4): q=dt(on+.05+k*.09,.2); q>0 and ico_person(c,W/2+(k-1.5)*130,440,150*back(q),YEL if k==0 else (.62,.68,.78),a)
        x,y=at(n,'flap',t); pointer(c,x-20,y,330,690,'A TINY FLAP (PFO)',dt(fl-.05)*(ta<nv-.3),dot=YEL); chip(c,W/2,1440,'MOST NEVER NEED TREATMENT',dt(w(9,'Most')-.05)*o,GRN)
    if n=='c11': pop(c,'WOULD YOU',W/2,290,96,WHT,B[n]+.05,ta,o); pop(c,'WANT TO KNOW?',W/2,396,110,YEL,B[n]+.30,ta,o,mw=950); yesno(c,1110,ta,w(10,'yes')-.12)
    if n=='c12':
        nv,yo,fo,va=w(11,'never'),w(11,'You'),w(11,'Follow'),w(11,'heart'); g=sm(ta,va-.10,va+.40); a1=1-sm(ta,yo-.30,yo-.18); a2=1-g
        pop(c,'MOST PEOPLE',W/2,300,92,WHT,B[n]+.05,ta,a1); pop(c,'NEVER SEE THIS',W/2,404,100,WHT,nv-.05,ta,a1,mw=950); pop(c,'YOU JUST DID',W/2,350,132,YEL,yo-.08,ta,a2,ol=18,mw=950); burst(c,W/2,330,yo+.05,ta,46,9,1.5,v=900); follow(c,W/2,540,fo-.08,ta,tap=.60,sz=66,al=a2)
        nx=w(11,'next'); a=sm(ta,nx-.1,nx+.12)
        if a>0:
            tt=ta-nx+.1; cx,cy,ww,hh,r=grow(g,W/2,(970 if a>=1 else 970+(1-back(a))*300),440,480); window(c,clip('d1b',tt) if tt<.9 else clip('d1',tt-.9),cx,cy,ww,hh,a,r,YEL,10*(1-g)); nexttag(c,W/2,cy-hh/2+4 if g<.02 else 330,'NEXT VIDEO',a*(1-sm(g,0,.3)))
            if g>0: pop(c,'NEXT: INSIDE',W/2,330,92,WHT,va+.22,ta,mw=950); pop(c,'A HEART VALVE',W/2,436,108,YEL,va+.40,ta,mw=950); follow(c,W/2,1500,va+.42,ta,tap=9,sz=54,label="DON'T MISS IT")
    source(c,'Sources: American Heart Association  •  MedlinePlus  •  JAMA  •  Illustration, not to scale',.8*vis(ta,B['c2'],B['c11']),1700)
TR=dict(c2='zoom',c3='zoom',c3b='whipU',c4='zoom',c5='whipU',c5b='zoom',c6='zoom',c7='cut',c8='zoom',c9='whipL',c10='whipL',c11='zoom',c12='zoom')
PUNCH=[(w(0,'hole'),.06,.5,.5,.42),(w(1,'leaks'),.06,.6,.45,.45),(w(2,'stretches'),.05,.4,.4,.5),(w(4,'through'),.06,.4,.5,.5),(w(5,'opens'),.05,.5,.6,.55),(w(6,'sealed'),.08,.6,.5,.5),(w(9,'1'),.05,.5,.6,.4),(w(11,'You'),.06,.5,.5,.35)]
FLASH=[(w(0,'hole'),.18,(255,230,150),.25),(w(6,'sealed'),.20,(190,255,210),.35),(w(11,'You'),.18,(255,235,170),.30)]
main(overlay,TR,PUNCH,FLASH,skip0=0,hide=(0,),capy=dict(c11=880,c12=1340))
