from kitL import *
L_=(.72,1,.10); L=YEL; mx=max; GRY=(.45,.50,.58); LAB=(.84,.89,.96)
E=json.load(open('shotsL.json')); dt_=lambda ta,a,ln=.3:max(0,(ta-a)/ln)
def vis(t,a,b,i=.25,o=.2): return sm(t,a,a+i)*(1-sm(t,b-o,b))
BD=[S[10]-.02,S[17]-.02,S[23]-.02,S[30]-.02,w(34,'habit')-.12]      # when each habit is stamped
GD=[w(44,'break')-.05,w(45,'none')-.05,w(46,'back')-.05,w(47,'never')-.05,w(48,'nap')+.05]      # when each one is fixed
# ---- day clock: real time jumps between chapters, then creeps forward
K=[(S[4],6.5),(S[10]+1.2,6.62),(S[11]-.1,6.7),(S[11]+.35,8.0),(w(13,'10')-.3,8.02),(w(13,'10')+.2,8.1667),(w(16,'30')-.4,8.2),(w(16,'30')+.2,8.5),(S[18]-.1,8.6),(S[18]+.35,11.0),(S[24]-.1,11.1),(S[24]+.35,13.0),(w(26,'30')-.4,13.05),(w(26,'30')+.3,13.5),(S[31]-.1,13.6),(S[31]+.35,15.0),(S[35]-.1,15.1),(S[35]+.35,17.5),(S[37]-.1,17.6),(S[37]+.35,20.0),(S[38]-.1,20.1),(S[38]+.35,24.0),(S[39]-.05,24.1),(S[39]+.40,30.5),(S[40],30.55)]
K2=[(S[44]-.05,6.5),(S[45]-.1,6.6),(S[45]+.3,8.0),(S[46]-.1,8.1),(S[46]+.3,11.0),(S[47]-.1,11.1),(S[47]+.3,13.0),(S[48]-.1,13.1),(S[48]+.3,15.0),(S[49]-.1,15.4),(S[49]+.5,23.5),(S[50],23.6)]
hr=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k])); snap=lambda h:round(h*12)/12
HEAD=[(4,'6:30 AM'),(11,'8:00 AM'),(18,'11:00 AM'),(24,'1:00 PM'),(31,'3:00 PM'),(35,'5:30 PM'),(37,'8:00 PM'),(38,'MIDNIGHT')]
HPOS={(4,'6:30 AM'):(W/2,700),(38,'MIDNIGHT'):(W/2,690),(44,'6:30 AM'):(W/2,800),(46,'11:00 AM'):(470,310),(18,'11:00 AM'):(410,345,162),(31,'3:00 PM'):(1490,350),(49,'TONIGHT'):(W/2,780)}      # where the big time goes, so it never covers a face
def header(c,ta):      # the time, big, for a moment at each chapter
    for l,s in HEAD:
        a=S[l]-.04; q=ta-a
        if 0<q<1.25: o=1-sm(q,1.0,1.25); xh,yh,zh=(HPOS.get((l,s),(W/2,300))+(190,))[:3]; pop(c,s,xh,yh,zh,WHT,a,ta,o,ol=22); c.set_source_rgba(*YEL,o*sm(q,.1,.3)); g=sm(q,.08,.45); c.rectangle(xh-300*g,yh+36,600*g,12); c.fill()
    for l,s in((44,'6:30 AM'),(45,'8:00 AM'),(46,'11:00 AM'),(47,'1:00 PM'),(48,'3:00 PM'),(49,'TONIGHT')):
        a=S[l]-.04; q=ta-a
        if 0<q<.95: o=1-sm(q,.72,.95); xh,yh,zh=(HPOS.get((l,s),(W/2,300))+(170,))[:3]; pop(c,s,xh,yh,zh,GRN,a,ta,o,ol=22)
def sub(c,s,x,y,sz,a,col=WHT,al='c',ol=8,mw=None): txt(c,s,x,y,sz,col,a,al,ol,'Bold',mw)
def five(c,y,t,ts,r=70,gap=230,lit=RED,al=1,lab=True,x=W/2):
    for k in range(5):
        q=(t-ts[k])/.22
        if q<=0: continue
        e=back(q); X=x+(k-2)*gap; c.save(); c.translate(X,y); c.scale(max(.01,e),max(.01,e)); disc(c,0,0,r,lit,al,WHT,5); ico(c,k,0,0,r*1.12,WHT,al); c.restore()
        if lab: sub(c,NAMES[k],X,y+r+44,27,al*sm(q,.5,1),ol=6,mw=gap-14)
# ---- the loop diagram
CX,CY,RR=960,505,300; ANG=[-90,-18,54,126,198]; LN=['SHORT SLEEP','TIRED','SITTING','SUGAR','CAFFEINE']; LI=[0,None,2,3,1]
def zz(c,x,y,s,a=1): [txt(c,'z',x+q*s,y+p*s,z*s,WHT,a,'c',0) for q,p,z in((-.32,.38,.62),(.05,.10,.78),(.42,-.22,.98))]
def loop(c,t,nodes,arcs,brk=None,al=1,names=True,spin=True,zm=1.0):
    c.save(); c.translate(CX,CY); c.scale(zm,zm); c.translate(-CX,-CY); loop_(c,t,nodes,arcs,brk,al,names,spin); c.restore()
def loop_(c,t,nodes,arcs,brk,al,names,spin):      # nodes, arcs = times each one appears
    c.set_line_cap(1)
    for i,(a) in enumerate(arcs):
        q=sm(t,a,a+.45)
        if q<=0: continue
        g=0 if brk is None else sm(t,brk+.05*i,brk+.35+.05*i); a0,a1=ANG[i]+19,ANG[i]+72-19; a1=a0+(a1-a0)*q; dx=g*70*math.cos(math.radians((a0+a1)/2)); dy=g*70*math.sin(math.radians((a0+a1)/2)); col=lerp3(RED,GRN,g); c.new_path(); c.arc(CX+dx,CY+dy,RR,math.radians(a0),math.radians(a1)); c.set_source_rgba(0,0,0,.7*al*(1-.75*g)); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(*col,al*(1-.75*g)); c.set_line_width(16); c.stroke()
        th=math.radians(a1+3); x,y=CX+dx+RR*math.cos(th),CY+dy+RR*math.sin(th); arrow(c,x,y,a1+93,58,col,al*(1-.75*g),wd=30)
        if spin and (brk is None or t<brk) and q>=1: f=(t*.9+i*.31)%1; th=math.radians(a0+(a1-a0)*f); c.new_path(); xx,yy=CX+RR*math.cos(th),CY+RR*math.sin(th); fa=al*math.sin(math.pi*f); c.arc(xx,yy,26,0,7); c.set_source_rgba(1,.80,.2,.35*fa); c.fill(); c.new_path(); c.arc(xx,yy,13,0,7); c.set_source_rgba(1,1,.92,fa); c.fill()
    for i,a in enumerate(nodes):
        q=(t-a)/.22
        if q<=0: continue
        e=back(q); g=0 if brk is None else sm(t,brk+.06*i,brk+.4+.06*i); th=math.radians(ANG[i]); x,y=CX+RR*math.cos(th),CY+RR*math.sin(th); e*=1+(.13*mx(0,1-abs((t*2.2)%5-i)/.7) if brk is None or t<brk else 0); c.save(); c.translate(x,y); c.scale(max(.01,e),max(.01,e)); disc(c,0,0,74,lerp3(RED,GRN,g),al,WHT,6); zz(c,0,6,58,al) if LI[i] is None else ico(c,LI[i],0,0,82,WHT,al); c.restore()
        if names: k=(1.0 if i in(1,2) else -1.0) if i else 0; sub(c,LN[i],x+(104 if k>0 else -104 if k<0 else 0),(y+14 if i else y-96),46,al*sm(q,.6,1.4),al='l' if k>0 else 'r' if k<0 else 'c',ol=10)
def lerp3(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def signal(c,p,a,blocked,x=600,y=780):
    if a<=0: return
    card(c,x,y,720,112,a,24); txt(c,'TIRED SIGNAL',x+34,y+46,32,WHT,a,'l',0,'Bold'); q=sm(blocked); txt(c,'BLOCKED' if q>.5 else f'{int(p*100)}%',x+686,y+48,36,RED if q>.5 else VIO,a,'r',0); bar(c,x+34,y+66,652,26,p,VIO,a)
bp=lambda u,full:(lambda v:v)(.80-.52*full*(1/(1+math.exp(-(u-.17)*34)))*(1/(1+math.exp((u-.80)*30)))+.05*math.sin(u*19)*.5+.10*(1/(1+math.exp(-(u-.88)*30))))
beat=lambda t,b:t*b/60
def overlay(c,n,t,d,ta):
    dt=lambda a,ln=.3:max(0,(ta-a)/ln); end=1-sm(t,d-.12,d)
    # ---- hook
    if ta<B['watch']: pop(c,'ONE NORMAL DAY',W/2,710,176,WHT,-1,ta,ol=22,beat=w(0,'normal')); pop(c,'INSIDE YOUR BODY',W/2,832,104,YEL,-1,ta,ol=18)
    if n in('watch','five'):
        a=vis(ta,B['watch']+.15,B['count']); p=sm(ta,w(1,'midnight')-.2,w(1,'times')+.1); z=1+.12*mx(0,1-abs(ta-w(1,'times')-.15)/.25); o=1-sm(ta,B['five']-.05,B['five']+.2)
        pop(c,'WATCH THIS HEART',W/2,170,104,WHT,B['watch']+.05,ta,1-sm(ta,w(1,'By')-.1,w(1,'By')+.1),ol=16); q=a*sm(ta,w(1,'By')-.05,w(1,'By')+.2)
        c.save(); c.translate(W/2,170); c.scale(z,z); txt(c,f'{int(100000*p**1.4/100)*100:,}',0,24,150,YEL if p>.98 else WHT,q,'c',18); c.restore(); sub(c,'HEARTBEATS BY MIDNIGHT',W/2,250,44,q,ol=9)
        five(c,758,ta,[w(1,'five')-.05+.13*k for k in range(5)],62,230,lab=True)
    if n=='count':
        pop(c,'KEEP COUNT',W/2,176,140,YEL,w(2,'keep')-.06,ta,ol=18); pop(c,'HOW MANY ARE YOU?',W/2,170,110,WHT,B['count']+.02,ta,1-sm(ta,w(2,'keep')-.14,w(2,'keep')-.02),ol=16); five(c,758,ta,[-9]*5,62,230,al=1)
        q=dt(w(2,'three')-.05,.22)
        if q>0:
            for k in range(3): r=84+8*math.sin(ta*9); c.new_path(); c.arc(W/2+(k-2)*230,758,r*min(1,q),0,7); c.set_source_rgba(*YEL,min(1,q)); c.set_line_width(9); c.stroke()
    if n=='inside': pop(c,'24 HOURS',W/2,196,170,WHT,w(3,'24')-.06,ta,ol=20); pop(c,'FROM THE INSIDE',W/2,300,84,YEL,w(3,'inside')-.35,ta,ol=14)
    if n[:2]=='rw' or n[:2]=='rx':
        r=n[:2]=='rw'; a0=B[n[:2]+'0']; pop(c,'SAME DAY AGAIN',W/2,470,150,WHT,a0+.05,ta,ol=20); pop(c,'5 SMALL CHANGES' if r else 'TAKE 2',W/2,610,120,GRN,(w(3,'five') if r else w(43,'day'))-.06,ta,ol=18)
        for k in range(3): x=W/2-90+k*62; c.new_path(); c.move_to(x+44,250); c.line_to(x,286); c.line_to(x+44,322); c.close_path(); c.set_source_rgba(1,1,1,.55+.45*math.sin(ta*14-k)); c.fill()
        c.set_source_rgba(0,0,0,.16); [c.rectangle(0,y,W,3) for y in range(0,H,9)]; c.fill()
    # ---- 6:30 AM
    if n=='bed': q=w(4,'4')-.06; pop(c,'4 HOURS',1490,470,150,RED,q,ta,end,ol=20); pop(c,'OF SLEEP',1490,556,72,WHT,q+.18,ta,end,ol=13); pop(c,'BODY HITS THE GAS',W/2,860,84,YEL,w(5,'gas')-.2,ta,end,ol=15)
    if n=='gas': chip(c,W/2,300,'STRESS HORMONES',dt(w(5,'Stress')-.05),ORG,1,sz=54); chip(c,W/2,430,'BLOOD PRESSURE',dt(w(5,'blood')-.05),RED,1,sz=54)
    if n=='risk':
        a=sm(ta,w(6,'heart')-.15,w(6,'heart')+.1)*end; pop(c,'NORMAL',420,560,96,GRN,w(6,'normal')-.06,ta,1-sm(ta,w(6,'heart')-.2,w(6,'heart')-.05),ol=16); h=6+6*sm(ta,w(6,'between')-.05,w(6,'noon')+.1); dial(c,420,500,190,h%12 if h<12 else 0,(h%1)*60,a,rim=WHT,sector=(6,mx(6.02,h),RED)); sub(c,'6 AM TO NOON',420,770,62,a,RED,ol=12); pop(c,'HEART ATTACKS',1500,470,92,WHT,w(6,'heart')-.06,ta,end,ol=16); pop(c,'MORE LIKELY',1500,570,92,RED,w(6,'more')-.06,ta,end,ol=16)
    if n=='dip':
        a=sm(t,.10,.35)*end; x0,x1,y0,y1=1040,1800,330,640; card(c,990,220,870,540,a,30); txt(c,'BLOOD PRESSURE OVERNIGHT',1040,280,34,LAB,a,'l',0,'Bold'); cut=w(7,'cut')-.05; g=sm(ta,w(7,'sleep')-.05,w(7,'drop')+.5); k=sm(ta,cut,cut+.35); c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1); c.line_to(x1,y1); c.stroke(); f=lambda u:bp(u,1)
        for u,s in((.02,'10 PM'),(.50,'2 AM'),(.98,'6 AM')): txt(c,s,x0+(x1-x0)*u,y1+46,28,WHT,a,'l' if u<.1 else 'r' if u>.9 else 'c',0,'Bold')
        curve(c,f,x0,x1,y0,y1,g,BLU,a*(1-.70*k),10,.30,dot=g<1)
        if k>0: h=lambda u:bp(u,1) if u>.50 else .80+.02*math.sin(u*19); curve(c,h,x0,x1,y0,y1,k,RED,a,10,.35,dot=k<1)
        pop(c,'10 TO 20% LOWER',1408,486,44,BLU,w(7,'10')-.06,ta,(1-sm(ta,cut-.1,cut+.05))*end,ol=11); pop(c,"YOUR HEART'S BREAK",1425,850,70,BLU,w(7,'break')-.3,ta,(1-sm(ta,cut-.1,cut+.05))*end,ol=13); pop(c,'BREAK CUT IN HALF',1425,850,76,RED,cut+.05,ta,end,ol=14)
    if n=='extra':
        a=sm(t,.1,.35); f=w(8,'5')-.06; v=sm(ta,f,f+.45); card(c,1010,230,850,470,a,30); txt(c,'HEART RATE, THE NEXT DAY',1056,290,34,LAB,a,'l',0,'Bold'); ph=beat(t,76+5*v); q=mx(0,1-((ph-.22)%1)/.35); heart(c,1128,410,110*(1+.16*q),RED,a); z=1+.16*mx(0,1-abs(ta-f-.35)/.25); c.save(); c.translate(1230,462); c.scale(z,z); LL=txt(c,str(int(round(76+5*v))),0,0,164,RED if v>.5 else WHT,a,'l',0); c.restore(); txt(c,'beats',1230+LL+34,424,38,WHT,a,'l',0,'Bold'); txt(c,'a minute',1230+LL+34,466,38,WHT,a,'l',0,'Bold'); pop(c,'+5',1752,440,124,L,f,ta,a,'c',12); ecg(c,1050,1810,630,74,lambda q:beat(q,78),t,2.6,RED,a,6); txt(c,'Small study, 18 men: 3.6 vs 8 hours of sleep',1435,752,30,WHT,a,'c',7,'Bold'); pop(c,'TINY?',1435,868,110,YEL,w(8,'tiny')-.06,ta,ol=17)
    if n=='sum':
        a=sm(t,.0,.2)*end; p=sm(ta,w(9,'waking')-.1,w(9,'5,000')+.15); card(c,1010,230,850,470,a,30); txt(c,'EXTRA BEATS TODAY',1435,300,40,LAB,a,'c',0,'Bold'); z=1+.12*mx(0,1-abs(ta-w(9,'5,000')-.2)/.25); c.save(); c.translate(1435,500); c.scale(z,z); txt(c,f'+{int(4800*p/10)*10:,}',0,30,210,RED if p>.97 else WHT,a,'c',0); c.restore(); txt(c,'5 beats  ×  60 minutes  ×  16 hours',1435,632,36,WHT,a,'c',0,'Bold')
    if n=='six': a=sm(t,.05,.25)*end; f=w(9,'6')-.06; v=sm(ta,f-.35,f+.3); card(c,610,200,700,300,a,30); txt(c,'BLOOD PRESSURE',W/2,256,36,LAB,a,'c',0,'Bold'); txt(c,f'{int(round(123+6*v))}/{int(round(76+3*v))}',W/2-10,410,150,RED if v>.5 else WHT,a,'c',0); txt(c,'mmHg',W/2-10,466,34,WHT,a,'c',0,'Bold'); pop(c,'+6',1420,400,150,L,f,ta,end,'c',18)
    for k,q in enumerate(('b1','b2','b3','b4','b5')):
        if n==q: badge(c,k,BD[k],ta,B[q]+DU[q])
    # ---- 8 AM
    if n=='can': pop(c,'TIRED',420,560,130,VIO,w(11,'tired')-.06,ta,1-sm(ta,w(11,'So')+.1,w(11,'So')+.3),ol=18); pop(c,'ENERGY DRINK',W/2,880,120,L_,w(11,'energy')-.06,ta,end,ol=18)
    if n=='cubes':
        a=sm(t,.08,.3)*end; e2=w(12,'13')+.10-B['cubes']; LAND=[B['cubes']+.05+(e2-.05)*i/12+.27 for i in range(13)]; k=sum(ta>=q for q in LAND); m=w(12,'more')-.1; lim=sm(ta,m,m+.3); card(c,60,214,640,560,a,30); txt(c,'SUGAR IN ONE 16 OZ CAN',104,272,34,LAB,a,'l',0,'Bold')
        for i in range(13): q=dt(LAND[i],.16) if i<k else 0; s=52*(back(q) if q else 1); cube(c,106+(i%7)*80,330+(i//7)*92,s*.94,(.97,.97,1) if i<k else (.30,.34,.42),a)
        z=1+.12*mx(0,1-dt(LAND[k-1],.14)) if k else 1; c.save(); c.translate(200,600); c.scale(z,z); txt(c,str(k),0,40,150,L_ if k==13 else WHT,a,'c',0); c.restore(); txt(c,'teaspoons',310,634,46,WHT,a,'l',0,'Bold')
        if lim>0: txt(c,'WHOLE-DAY LIMIT (AHA)',104,692,26,LAB,a*lim,'l',0,'Bold'); txt(c,'Women 6   •   Men 9',104,738,42,RED,a*lim,'l',0)
    if n=='caf': chip(c,W/2,330,'CAFFEINE',dt(w(13,'caffeine')-.05),L_,sz=60); pop(c,'ABOUT 10 MINUTES',W/2,850,88,WHT,w(13,'10')-.06,ta,end,ol=15)
    if n=='head': x,y=at(n,'brain',t); pointer(c,x,y,1420,420,'YOUR BRAIN',dt(w(13,'brain')-.12),sz=56)
    if n=='syn': p=sm(ta,w(14,'builds')-.1,w(14,'tired')+.1); x,y=at(n,'out',t); pointer(c,x,y,400,420,'ADENOSINE',dt(w(14,'adenosine')-.1),dot=PNK,sz=54); pop(c,'"YOU\'RE TIRED"',1500,440,84,VIO,w(14,'tired')-.35,ta,end,ol=14); signal(c,.08+.92*p,sm(ta,w(14,'builds')-.3,w(14,'builds')),0)
    if n=='steal': h=w(15,'steals')-.05; p=1-.94*sm(ta,h,h+.4); x,y=at(n,'seat',t); pointer(c,x,y,400,420,'CAFFEINE',dt(h-.05)*(ta<w(15,'You')),dot=L_,sz=54); signal(c,p,end,sm(ta,h+.25,h+.35)); pop(c,'STILL TIRED',W/2,250,110,RED,w(15,"isn't")-.06,ta,1-sm(ta,w(15,'You')-.1,w(15,'You')+.05),ol=17); pop(c,"YOU JUST CAN'T HEAR IT",W/2,250,96,WHT,w(15,'You')-.02,ta,end,ol=16)
    if n=='ves': pop(c,'BLOOD VESSELS TIGHTEN',W/2,300,92,WHT,w(16,'vessels')-.06,ta,1-sm(ta,w(16,'In')-.1,w(16,'In')+.05),ol=15); pop(c,'MAYO CLINIC STUDY',W/2,300,92,WHT,w(16,'Mayo')-.06,ta,end,ol=15); sub(c,'25 healthy young adults',W/2,366,46,sm(ta,w(16,'young')-.1,w(16,'young')+.1)*end,ol=9)
    if n=='mayo': u=w(16,'6')-.06; pop(c,'1 CAN',420,560,130,WHT,w(16,'one')-.05,ta,end,ol=18); pop(c,'+6%',1500,520,230,RED,u,ta,end,ol=24); pop(c,'BLOOD PRESSURE',1500,610,62,WHT,u+.12,ta,end,ol=12); pop(c,'IN 30 MINUTES',1500,700,62,YEL,w(16,'30')-.06,ta,end,ol=12)
    # ---- 11 AM
    if n=='desk': pop(c,'3 HOURS',470,500,150,WHT,w(18,'3')-.06,ta,1-sm(ta,w(18,'So')-.1,w(18,'So')+.1),ol=20); pop(c,'IN THIS CHAIR',470,586,70,WHT,w(18,'3')+.10,ta,1-sm(ta,w(18,'So')-.1,w(18,'So')+.1),ol=13); pop(c,'LOOK AT YOUR LEGS',W/2,880,92,YEL,w(18,'look')-.06,ta,end,ol=16)
    if n=='leg':
        q=sm(ta,w(19,'climb')-.15,w(19,'climb')+.1)*end; pop(c,'BACK TO THE HEART',350,420,64,WHT,w(19,'climb')-.06,ta,end,ol=13,mw=540)
        for k in range(4): f=(ta*.9+k/4)%1; arrow(c,420,860-360*f,-90,80,BLU,q*math.sin(math.pi*f),wd=36)
    if n=='valve': x,y=at(n,'vR',t); pointer(c,x,y,1280,300,'ONE-WAY VALVE',dt(w(19,'one-way')-.1),sz=56)
    if n=='calf': x,y=at(n,'calf',t); pointer(c,x,y,1480,420,'CALF MUSCLE',dt(w(19,'calf')-.12),sz=54); pop(c,'= THE PUMP',1480,540,96,YEL,w(19,'pump')-.06,ta,end,ol=16)
    if n in('pump','pump2'):
        g=n=='pump2'; s=w(20,'quiet')-.35 if not g else 1e9; on=1-sm(ta,s,s+.12); a=sm(t,.1,.3)*end; card(c,700,214,520,120,a,60); c.arc(770,274,24+4*math.sin(ta*9)*on,0,7); c.set_source_rgba(*lerp3(RED,GRN,on),a); c.fill(); txt(c,'PUMP ON' if on>.5 else 'PUMP OFF',820,296,62,lerp3(RED,GRN,on),a,'l',0)
        if g: pop(c,'EVERY STEP COUNTS',W/2,880,84,GRN,B[n]+.35,ta,end,ol=15)
    if n=='ank': pop(c,'BLOOD SLOWS DOWN',W/2,250,96,RED,w(21,'slows')-.06,ta,1-sm(ta,w(21,'Fluid')-.1,w(21,'Fluid')+.05),ol=16); x,y=at(n,'ank',t); pointer(c,x,y,430,520,'FLUID LEAKS OUT',dt(w(21,'leaks')-.12)*(ta<w(21,'socks')-.1),dot=BLU,sz=50); pop(c,'SOCK MARKS?',W/2,250,110,YEL,w(21,'socks')-.06,ta,end,ol=17)
    if n=='lining': pop(c,'3 HOURS OF SITTING',W/2,330,96,WHT,w(22,'3')-.06,ta,end,ol=16); chip(c,W/2,860,'LEG ARTERIES WIDEN LESS',dt(w(22,"don't")-.08),RED,sz=54)
    # ---- 1 PM
    if n=='soda': pop(c,'LUNCH + A SODA',W/2,880,104,WHT,w(24,'Lunch')-.06,ta,end,ol=17)
    if n=='ten': f=w(24,'10')-.06; pop(c,'12 OZ CAN',430,470,84,WHT,w(24,'12')-.05,ta,end,ol=14); pop(c,'10',430,680,230,YEL,f,ta,end,ol=24); pop(c,'TEASPOONS OF SUGAR',430,760,52,WHT,f+.14,ta,end,ol=11)
    if n=='gut': x,y=at(n,'sto',t); pointer(c,x,y,1420,360,'STOMACH',dt(w(25,'stomach')-.12)*(ta<w(25,'small')-.1),sz=54); x,y=at(n,'si',t); pointer(c,x,y,1440,620,'SMALL INTESTINE',dt(w(25,'small')-.08),sz=54)
    if n=='villi': pop(c,'MILLIONS OF TINY FINGERS',W/2,250,82,WHT,w(25,'millions')-.06,ta,1-sm(ta,w(26,'Here')-.12,w(26,'Here')+.02),ol=15); x,y=at(n,'glu',t); x2,y2=at(n,'vein',t); q=sm(ta,w(26,'Glucose')-.05,w(26,'Glucose')+.45); x,y=x+(x2-x)*q,y+(y2-y)*q; pointer(c,x,y,380,460,'GLUCOSE',dt(w(26,'splits')-.02),dot=(1,.75,.2),sz=54); x,y=at(n,'fru',t); pointer(c,x,y,1560,460,'FRUCTOSE',dt(w(26,'splits')+.14),dot=PNK,sz=54); pop(c,'TO YOUR BLOOD',380,560,56,(1,.80,.30),w(26,'blood')-.3,ta,end,ol=11)
    if n in('peak','cut58'):
        a=sm(t,.05,.3)*end; x0,x1,y0,y1=470,1450,300,600; card(c,400,214,1120,490,a,30)
        if n=='peak':
            k=w(26,'peaks'); p=.02+.24*sm(ta,B[n]+.1,k+.05)+.10*sm(ta,k+.4,k+1.6); g_=lambda u:.08+.86*(mx(0,u/.25)*math.exp(1-mx(0,u/.25)))**1.5; txt(c,'BLOOD SUGAR AFTER ONE SODA',470,272,36,LAB,a,'l',0,'Bold')
            for u,s in((.25,'30 min'),(.5,'1 hour'),(1,'2 hours')): txt(c,s,x0+(x1-x0)*u,658,34,YEL if u==.25 and ta>w(26,'30') else WHT,a,'r' if u==1 else 'c',0,'Bold')
            c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1); c.line_to(x1,y1); c.stroke(); curve(c,g_,x0,x1,y0,y1,p,YEL,a,11,.40); pop(c,'PEAK',x0+(x1-x0)*.25+130,346,70,YEL,k-.05,ta,end,ol=12)
        else:
            spk=lambda u,h:.10+sum(h*(mx(0,(u-m)/.075)*math.exp(1-mx(0,(u-m)/.075)))**1.6 for m in(.06,.55))*.86; txt(c,'BLOOD SUGAR AFTER MEALS',470,272,36,LAB,a,'l',0,'Bold'); c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1); c.line_to(x1,y1); c.stroke(); p1=sm(t,.1,.9); p2=sm(ta,w(46,'cut')-.05,w(46,'spikes')+.3); curve(c,lambda u:spk(u,1),x0,x1,y0,y1,p1,RED,a,10,.28,dot=p1<1); curve(c,lambda u:spk(u,.42),x0,x1,y0,y1,p2,GRN,a,10,.35)
            for x,s,col,e in((480,'sitting all day',RED,sm(p1,.2,.5)),(880,'5 min walk every 30 min',GRN,sm(p2,.1,.4))): c.arc(x+10,650,12,0,7); c.set_source_rgba(*col,a*e); c.fill(); txt(c,s,x+36,662,36,WHT,a*e,'l',0,'Bold')
            pop(c,'−58%',W/2,872,150,GRN,w(46,'58')-.06,ta,end,ol=20); sub(c,'small study, 11 adults',1400,860,36,sm(ta,w(46,'percent')-.1,w(46,'percent')+.1)*end)
    if n=='panc': x,y=at(n,'pan',t); pointer(c,x,y,1460,400,'PANCREAS',dt(w(27,'pancreas')-.12),sz=54); chip(c,W/2,860,'INSULIN',dt(w(27,'insulin')-.06),CYA,1,sz=60)
    if n=='key': x,y=at(n,'insL',t); pointer(c,x,y,330,430,'INSULIN = THE KEY',dt(w(27,'key')-.12),dot=CYA,sz=50); x,y=at(n,'doorA',t); pointer(c,x,y,1500,330,'SUGAR DOOR',dt(w(27,'lets')-.05),sz=50)
    if n=='last': pop(c,'LAST NIGHT: 4 HOURS',W/2,720,120,WHT,B[n]+.05,ta,end,ol=18)
    if n=='worse': u=w(28,'worse')-.12; z=w(28,'sugar')-.10; x,y=at(n,'insL',t); pointer(c,x,y,330,430,'INSULIN',dt(w(28,'responded')-.15),dot=CYA,sz=50); x,y=at(n,'doorB',t); pointer(c,x,y,1520,800,'FEWER DOORS OPEN',dt(u)*(ta<z+.05),dot=CYA,sz=50); pop(c,'SUGAR STAYS IN YOUR BLOOD',W/2,250,84,ORG,z,ta,end,ol=15); sub(c,'small study, 9 healthy adults',W/2,900,34,vis(ta,w(28,'study')-.1,u+.5),ol=8)
    if n=='fru': chip(c,W/2,860,'FRUCTOSE',dt(w(29,'fructose')-.06)*(ta<w(29,'liver')+.4),PNK,sz=60); x,y=at(n,'liv',t); pointer(c,x,y,430,430,'YOUR LIVER',dt(w(29,'liver')-.12),sz=56)
    if n=='fat': pop(c,'TOO MUCH, TOO OFTEN',W/2,250,92,WHT,B[n]+.05,ta,1-sm(ta,w(29,'turns')-.1,w(29,'turns')+.05),ol=16); x,y=at(n,'fat',t); pointer(c,x,y,1480,330,'NEW FAT DROPLETS',dt(w(29,'turns')-.05),dot=(1,.80,.35),sz=50)
    # ---- 3 PM
    if n=='wall': q=w(31,'wall')-.05; sh=10*math.sin(ta*60)*mx(0,1-dt(q,.4)) if ta>q else 0; pop(c,'THE WALL',W/2+sh,880,150,RED,q,ta,ol=20)
    if n=='clock':
        a=sm(t,.08,.3)*end; x0,x1,y0,y1=1238,1838,330,560; card(c,1190,220,696,470,a,30); txt(c,'HOW ALERT YOU FEEL',1238,280,34,LAB,a,'l',0,'Bold'); f=lambda u:.80-.45*math.exp(-((u-.52)/.13)**2)-.35*sm(u,.80,1.0); p=sm(ta,B[n]+.2,w(32,'afternoon')+.2); c.set_line_width(3); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y1); c.line_to(x1,y1); c.stroke(); curve(c,f,x0,x1,y0,y1,p,VIO,a,10,.35)
        for u,s in((.0,'8 AM'),(.52,'2–4 PM'),(1,'10 PM')): txt(c,s,x0+(x1-x0)*u,612,32,YEL if u==.52 and p>.5 else WHT,a,'l' if u==0 else 'r' if u==1 else 'c',0,'Bold')
        txt(c,'Illustration of the daily pattern',1238,660,26,LAB,a,'l',0,'Bold'); pop(c,'BODY CLOCK',430,470,96,WHT,w(32,'body')-.06,ta,1-sm(ta,w(32,'even')-.1,w(32,'even')+.05),ol=16); pop(c,'EVEN IF YOU',430,470,80,WHT,w(32,'even')-.05,ta,end,ol=14); pop(c,'SKIP LUNCH',430,566,96,YEL,w(32,'skip')-.06,ta,end,ol=16)
    if n=='back': pop(c,"LOOK WHO'S BACK",W/2,250,110,PNK,w(33,'look')-.05,ta,1-sm(ta,w(33,'never')-.1,w(33,'never')+.05),ol=17); p=sm(ta,w(33,'never')-.1,w(33,'seat')); signal(c,.06+.94*p,sm(t,.1,.3)*end,0); pop(c,'IT WAS WAITING FOR A SEAT',W/2,250,84,WHT,w(33,'waiting')-.06,ta,end,ol=15)
    if n=='again': pop(c,'CAN NUMBER 2',W/2,880,120,RED,w(34,'another')-.06,ta,end,ol=18)
    # ---- evening
    if n=='drive':
        pop(c,'MOST DANGEROUS PART?',W/2,260,96,RED,w(35,'most')-.06,ta,1-sm(ta,S[36]-.1,S[36]+.08),ol=16); f=w(36,'4',1)-.06; v=w(36,'legal')-.10; a=sm(ta,S[36]-.02,S[36]+.25)*(1-sm(ta,v-.35,v-.15)); b=sm(ta,f-.05,f+.45)
        if a>0:
            card(c,440,196,1040,310,a,30); txt(c,'CRASH RATE BY HOURS OF SLEEP',490,250,34,LAB,a,'l',0,'Bold')
            for y,s,p,col in((276,'7+ h',1/4.6,GRN),(362,'4–5 h',(1+3.3*b)/4.6,RED)): txt(c,s,640,y+48,48,WHT,a,'r',0); rr(c,666,y,610*p,64,14); c.set_source_rgba(*col,a); c.fill()
            txt(c,'Drivers in crashes, AAA Foundation 2016',W/2,474,28,WHT,.85*a,'c',0,'Bold'); pop(c,'4x',1384,420,120,L,f,ta,a,'c',16)
        pop(c,'ABOUT THE SAME AS THE',W/2,270,62,WHT,v-.12,ta,end,ol=13); pop(c,'LEGAL ALCOHOL LIMIT',W/2,392,116,RED,v,ta,end,ol=18)
    if n=='half':
        a=sm(t,.05,.3)*end; h=15+5*sm(ta,B[n]+.15,w(37,'half')+.1); p=.5**((h-15)/5); x0,y0,ww,hh=1500,260,150,430; rr(c,x0,y0,ww,hh,36); c.set_source_rgba(.03,.05,.11,.85*a); c.fill(); c.save(); rr(c,x0,y0,ww,hh,36); c.clip(); c.rectangle(x0,y0+hh*(1-p),ww,hh*p); c.set_source_rgba(*L_,.95*a); c.fill(); c.restore(); rr(c,x0,y0,ww,hh,36); c.set_source_rgba(1,1,1,a); c.set_line_width(8); c.stroke(); txt(c,f'{int(round(p*100))}%',x0+ww/2,796,110,L_ if p<.52 else WHT,a,'c',16); sub(c,'of the 3 PM caffeine',x0+ww/2,850,36,a); dial(c,372,480,160,h%12,(h%1)*60,a,sector=(3,mx(3.02,h-12),L_)); sub(c,'5 HOURS LATER',372,730,56,sm(ta,w(37,'half')-.1,w(37,'half')+.2)*end,ol=11)
    if n=='mid': pop(c,'EXHAUSTED',330,440,90,VIO,w(38,'exhausted')-.06,ta,end,ol=17)
    if n=='buzz': pop(c,"BRAIN WON'T SWITCH OFF",W/2,870,92,L_,w(38,"won't")-.06,ta,end,ol=16)
    if n=='trial':
        a=sm(t,.1,.35)*end; card(c,390,214,1140,330,a,30); x0,x1=480,1440; txt(c,'SMALL TRIAL, 23 YOUNG MEN',W/2,272,34,LAB,a,'c',0,'Bold'); y=420; c.set_line_cap(1); c.set_line_width(10); c.set_source_rgba(1,1,1,.28*a); c.move_to(x0,y); c.line_to(x1,y); c.stroke(); f=w(38,'12')-.1; p=sm(ta,f,f+.6); q=sm(ta,w(38,'big')-.1,w(38,'big')+.15); txt(c,'400 mg CAFFEINE',x0-20,360,40,L_,a*q,'l',0); disc(c,x0,y,20,L_,a*q); txt(c,'noon',x0-20,486,36,WHT,a*q,'l',0,'Bold'); c.set_source_rgba(*L_,a); c.set_line_width(10)
        if p>0: c.move_to(x0,y); c.line_to(x0+(x1-x0)*p,y); c.stroke(); moon(c,x1,y,34,YEL,a*p); txt(c,'midnight',x1+20,486,36,WHT,a*p,'r',0,'Bold'); txt(c,'12 HOURS',W/2,486,54,YEL,a*p,'c',0)
        pop(c,'STILL DISRUPTED SLEEP',W/2,870,92,RED,w(38,'disrupted')-.06,ta,end,ol=16)
    if n=='tom': pop(c,'TOMORROW: TIRED',W/2,880,104,VIO,w(39,'tired')-.35,ta,end,ol=17)
    if n=='reach': pop(c,'...AND THE CAN AGAIN',W/2,880,104,L_,B[n]+.1,ta,end,ol=17)
    # ---- the loop
    if n=='loop':
        z=S[41]-.1; pop(c,'5 SEPARATE HABITS?',W/2,520,110,WHT,w(40,'never')-.05,ta,1-sm(ta,w(40,'one')-.15,w(40,'one')),ol=17); one=w(40,'one')-.05
        N_=[w(41,'Short')-.05,w(41,'tired')-.05,w(41,'sit')-.05,w(41,'sugar')-.05,w(41,'caffeine')-.05]; A_=[N_[1]-.25,N_[2]-.25,N_[3]-.25,N_[4]-.25,w(41,'steals')-.05]
        o=1-sm(ta,z,z+.2); ZM=.95+.0095*(ta-B['loop']); loop(c,ta,[one]*5,[one+.05*i for i in range(5)],al=o,names=False,zm=ZM); pop(c,'ONE LOOP',CX,CY+36,104,YEL,one+.05,ta,o,ol=17,mw=390); al=sm(ta,z,z+.2); al and loop(c,ta,N_,A_,al=al,zm=ZM); pop(c,"STEALS",CX,CY-14,64,RED,w(41,'steals')-.05,ta,ol=12); pop(c,"TOMORROW'S SLEEP",CX,CY+50,48,WHT,w(41,"tomorrow")-.05,ta,ol=10,mw=420)
    if n=='years0': pop(c,'ONE DAY: OK',W/2,190,130,GRN,w(42,'One')-.05,ta,end,ol=18); sub(c,'for a healthy heart',W/2,262,52,sm(ta,w(42,'healthy')-.1,w(42,'healthy')+.1)*end,ol=10)
    if n=='years': pop(c,'YEARS OF IT',W/2,230,140,RED,w(42,'years')-.05,ta,end,ol=20); [chip(c,W/2,370+i*118,s,dt(q-.06),RED,1 if i==0 else 0,sz=56) for i,(s,q) in enumerate((('HIGH BLOOD PRESSURE',w(42,'high')),('TYPE 2 DIABETES',w(42,'type')),('HEART DISEASE',w(42,'disease')-.3)))]
    if n=='good': z=w(43,'break')-.02; loop(c,ta,[-9]*5,[-9]*5,brk=z,names=True,zm=.97+.032*(ta-B['good'])); pop(c,'GOOD NEWS',CX,CY+30,86,GRN,w(43,'good')-.05,ta,1-sm(ta,z-.12,z),ol=15,mw=430); pop(c,'BREAK IT',CX,CY+4,82,GRN,z,ta,end,ol=15); pop(c,'ANYWHERE',CX,CY+72,80,WHT,w(43,'anywhere')-.05,ta,end,ol=14)
    # ---- take 2
    if n=='good1':
        pop(c,'7 HOURS',1490,470,150,GRN,w(44,'7')-.06,ta,end,ol=20); q=w(44,'pressure')-.1; a=sm(ta,q,q+.25)*end; v=sm(ta,q+.1,q+1.0); card(c,1180,540,620,220,a,30); txt(c,'BLOOD PRESSURE OVERNIGHT',1490,592,30,LAB,a,'c',0,'Bold'); arrow(c,1290,672,90,110*(1+.08*math.sin(ta*7)),GRN,a,wd=48); txt(c,'DROPPED',1360,700,76,GRN,a,'l',0)
    if n=='good2': pop(c,'WATER FIRST',W/2,250,110,CYA,w(45,'Water')-.06,ta,1-sm(ta,w(45,'plain')-.15,w(45,'plain')),ol=17); pop(c,'PLAIN COFFEE',W/2,250,110,WHT,w(45,'plain')-.06,ta,1-sm(ta,w(45,'Same')-.1,w(45,'Same')+.05),ol=17); pop(c,'SUGAR: 0',W/2,250,130,GRN,w(45,'none')-.06,ta,end,ol=18)
    if n=='good3': pop(c,'WALK',430,350,150,GRN,w(46,'walk')-.06,ta,end,ol=20); pop(c,'5 MINUTES',430,476,122,GRN,w(46,'5')-.06,ta,end,ol=18); pop(c,'EVERY HALF HOUR',430,574,74,WHT,w(46,'every')-.06,ta,end,ol=14)
    if n=='good4': q=w(47,'10')-.06; pop(c,'WATER, NOT SODA',W/2,250,104,CYA,w(47,'Water')-.06,ta,1-sm(ta,q-.12,q),ol=17); pop(c,'−10 TEASPOONS',W/2,250,120,GRN,q,ta,end,ol=18)
    if n=='nocan':
        q=dt(w(48,'No')-.02,.2)
        if q>0: v=back(q); c.save(); c.translate(W/2,520); c.scale(v,v); cross(c,0,0,520,RED); c.restore()
        pop(c,'NO CAN #2',W/2,900,104,WHT,w(48,'second')-.1,ta,end,ol=17)
    if n=='walk': pop(c,'SHORT WALK',430,400,112,GRN,w(48,'walk')-.35,ta,end,ol=17)
    if n=='nap': pop(c,'20-MINUTE NAP',W/2,850,110,GRN,B[n]+.08,ta,end,ol=17)
    if n=='good5':
        a=sm(ta,w(49,'heart')-.15,w(49,'heart')+.1)*(1-sm(ta,w(49,'loop')-.35,w(49,'loop')-.15)); v=sm(ta,w(49,'slows')-.1,w(49,'pressure')); u=sm(ta,w(49,'pressure')-.1,w(49,'falls')+.4); card(c,1220,230,620,430,a,30); ph=beat(t,68-10*v); q=mx(0,1-((ph-.22)%1)/.35); heart(c,1310,350,92*(1+.14*q),RED,a); txt(c,'HEART RATE',1390,320,34,LAB,a,'l',0,'Bold'); arrow(c,1450,388,90,84,GRN,a*v,wd=38); txt(c,'SLOWS',1510,412,64,GRN,a*v,'l',0); txt(c,'BLOOD PRESSURE',1390,520,34,LAB,a,'l',0,'Bold'); arrow(c,1450,588,90,84,GRN,a*u,wd=38); txt(c,'FALLS',1510,612,64,GRN,a*u,'l',0)
        z=w(49,'loop')-.12
        if ta>z-.25: q=sm(ta,z-.25,z); c.set_source_rgba(0,0,0,.45*q); c.rectangle(0,0,W,H); c.fill(); loop(c,ta,[z-.25]*5,[z-.25]*5,brk=w(49,'broken')-.05,al=q,names=False,spin=False); pop(c,'LOOP BROKEN',CX,CY+34,82,GRN,w(49,'broken')-.02,ta,ol=15,mw=440)
    # ---- close
    if n=='pick': five(c,758,ta,[-9]*5,62,230,lit=(.16,.22,.34)); f=ta-B[n]; k=int(mx(0,f)*7)%5 if ta<w(50,'pick')-.05 else 0; X=W/2+(k-2)*230; disc(c,X,758,74,GRN,1,WHT,6); ico(c,k,X,758,82,WHT); pop(c,'JUST PICK ONE',W/2,220,140,GRN,w(50,'pick')-.06,ta,ol=19); pop(c,"DON'T FIX ALL 5 TONIGHT",W/2,210,96,WHT,B[n]+.05,ta,1-sm(ta,w(50,'pick')-.2,w(50,'pick')-.06),ol=16)
    if n=='apnea':
        for s,q,y in(('EXHAUSTED AFTER 7+ HOURS?',w(51,'still')-.06,520),('SNORING LOUDLY?',w(51,'snore')-.06,632)):
            k=dt(q,.22)
            if k>0: v=back(k); c.save(); c.translate(W/2,y); c.scale(v,v); rr(c,-470,-48,940,96,28); c.set_source_rgba(.02,.04,.09,.86*end); c.fill_preserve(); c.set_source_rgba(1,1,1,.25*end); c.set_line_width(3); c.stroke(); tick(c,-412,0,52,YEL,end); txt(c,s,-360,20,56,WHT,end,'l',0,mw=800); c.restore()
        pop(c,'ASK YOUR DOCTOR ABOUT',W/2,800,64,WHT,w(51,'talk')-.05,ta,end,ol=13); pop(c,'SLEEP APNEA',W/2,912,126,YEL,w(51,'apnea')-.40,ta,end,ol=18)
    if n=='cta':
        pop(c,'HOW MANY WERE YOU?',W/2,190,116,WHT,B[n]+.03,ta,ol=17); q=w(52,'Comment')-.05; s_=w(52,'send')-.08; o=1-sm(ta,s_-.1,s_+.08)
        for k in range(6):
            v=dt(q+.10*k,.2)
            if v>0: e=back(v); X=W/2+(k-2.5)*170; hot=1+.10*mx(0,1-abs(((ta-q)*2.2)%6-k)/.6); c.save(); c.translate(X,820); c.scale(e*hot,e*hot); disc(c,0,0,66,lerp3(GRN,RED,k/5),o,WHT,6); txt(c,str(k),0,32,92,WHT,o,'c',0); c.restore()
        pop(c,'COMMENT YOUR NUMBER',W/2,310,84,YEL,q,ta,o,ol=15); pop(c,'SEND THIS TO SOMEONE',W/2,310,84,YEL,s_,ta,ol=15); pop(c,'WHO RUNS ON ENERGY DRINKS',W/2,880,84,L_,w(52,'runs')-.05,ta,ol=15)
    # ---- fixed furniture
    a1=vis(ta,S[4]+.95,B['loop']+.05,.25,.1); hud(c,snap(hr(ta,K)),a1); a2=vis(ta,S[44]+.75,B['pick']+.02,.25,.1); hud(c,snap(hr(ta,K2)),a2,col=GRN)
    tracker(c,BD,ta,mx(a1,a2),GD if ta>B['good'] else ()); header(c,ta)
    s={'extra':'Hypertension 1996','sum':'Hypertension 1996','six':'Hypertension 1996','risk':'Harvard Health','dip':'NHLBI  •  NIH','cubes':'Harvard  •  American Heart Association','ves':'JAMA 2015','mayo':'JAMA 2015','lining':'Thosar 2014, 2015','worse':'JCEM 2010','fat':'J Hepatology 2021','trial':'SLEEP 2025','cut58':'Columbia University 2023','years':'CDC','half':'FDA','drive':'AAA Foundation 2016','clock':'Sleep research, NIOSH'}.get(n)
    if ta>B['bed'] and n[:2]!='rx' and n!='cta': src(c,(f'Source: {s}  •  ' if s else '')+'Illustration, not to scale')
def POST(im,s,tt,t):
    k=s.get('dim',0)
    if k: im=cv2.GaussianBlur(np.ascontiguousarray(im).astype(np.uint8),(0,0),9 if k==1 else 13); hb_=max(0,1-((t*1.15)%1)/.45)**2; im=im.astype(np.float32)*(.74 if k==1 else .50+.22*hb_)
    return im
PUNCH=[(w(7,'cut'),.05,.5,.3,.5),(w(8,'5'),.04,.5,.4,.5),(w(12,'13'),.05,.5,.55,.55),(w(15,'steals'),.07,.8,.5,.5),(w(16,'6'),.05,.5,.5,.5),(w(20,'quiet')-.3,.05,.6,.5,.5),(w(26,'splits'),.05,.6,.5,.45),(w(28,'worse'),.05,.6,.5,.5),(w(33,'seat')-.2,.06,.6,.5,.5),(w(42,'heart',1)-.1,.04,.6,.5,.5)]
FLASH=[(w(7,'cut')-.04,.22,(255,70,40),.40),(B['drive']+E['road1']['ev']['four'],.25,(255,240,210),.30),(B['steal'],.20,(200,255,120),.45),(B['h1'],.10,(255,255,255),.0),(w(43,'break'),.25,(170,255,190),.35),(w(49,'broken')-.05,.25,(170,255,190),.35)]+[(b,.16,(255,90,70),.22) for b in BD]
main(overlay,PUNCH,FLASH,POST)
