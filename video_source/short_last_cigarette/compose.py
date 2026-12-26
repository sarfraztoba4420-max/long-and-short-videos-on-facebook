import json,sys,os,math,subprocess,glob,numpy as np,cairo
from PIL import Image,ImageFilter
TL=json.load(open('timeline.json')); I=json.load(open('info.json')); D=json.load(open('shots.json')); FPS=24; T=TL['total']; NF=round(T*FPS); W,H=1080,1920
B={n:t for n,t,_ in TL['shots']}; S={int(k):v for k,v in TL['starts'].items()}; w=lambda l,k:S[l]+next(a for x,a,b in I[l]['words'] if k in x)
YEL=(1,.82,.12); WHT=(1,1,1); RED=(1,.27,.22); BLU=(.36,.72,1)
sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def back(u): u=min(1,max(0,u)); return 1+2.2*(u-1)**3+1.2*(u-1)**2
# ---------------------------------------------------------------- frames (missing ones fall back to the nearest rendered)
have={n:sorted(int(os.path.basename(p)[:4]) for p in glob.glob(f'f/{n}/*.png')) for n,_,_ in TL['shots']}
LAST=(None,None)
def raw(shot,f):
    global LAST
    h=have[shot]; g=f if f in h else min(h,key=lambda q:abs(q-f)); k=(shot,g)
    if LAST[0]!=k: LAST=(k,Image.open(f'f/{shot}/{g:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS))
    return LAST[1]
def src(i):
    t=i/FPS; n,t0,d=next(s for s in reversed(TL['shots']) if t>=s[1]-1e-6); k=round((t-t0)*FPS); m=round(d*FPS)
    if n=='cigend':      # pull back out of the ember and land exactly on frame 0: the video loops
        u=k/(m-1); return 'cig',int(round((1-(u**.8*(2-u**.8)))*(round(D['cig']*FPS)-1))),n,t-t0,d
    return n,k,n,t-t0,d
def zoom(im,z,blur=0):
    if z>1.001: cw,ch=W/z,H/z; im=im.resize((W,H),Image.BILINEAR,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur>.3 else im
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.42*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.7)-.12,0,1))[...,None].astype(np.float32)
SHADE=(1-.38*np.clip(1-yy/520,0,1)-.30*np.exp(-((yy-1260)/170)**2)*0-.45*np.clip((yy-1500)/420,0,1))[...,None].astype(np.float32)
# ---------------------------------------------------------------- 3D -> screen, same cameras as scene.py
def proj(P,pos,tgt):
    P,pos,tgt=(np.array(v,float) for v in(P,pos,tgt)); f=tgt-pos; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); q=P-pos; z=q@f; k=50/36*H/z; return W/2+k*(q@r),H/2-k*(q@u)
def camof(n,t,d):
    u=t/d
    if n=='now': e=sm(t,0,1.1); z0=9.5-5*e-.9*u; return (1.6-1.2*u,-4.5-9*e+1.2*u,z0+1.2),(0,0,z0)
    if n=='day1': return (-1.6+2.6*u,-12.2-1.4*u,4.6-1.2*u),(0,0,3.6-1.0*u)
    if n=='plaque': e=sm(t,.1,1.5); z0=2.6-7.6*e; dd=12.8-4.0*sm(t,1.3,d); return (1.8*(1-e)-1.0*sm(t,2,d),-dd,z0+.9),(.75*e,0,z0)
    if n=='risk':
        an,dd,z=2+46*u,11.5+7*sm(u,.3,1),.7; tg=(.55*(1-sm(u,.3,.9)),0,.35-.9*sm(u,.3,1)); r=math.radians(an); return (dd*math.sin(r)+tg[0],-dd*math.cos(r),z),tg
    if n=='cig':
        an=math.radians(-60); tip=np.array([3.2*math.cos(an),0,-3.2*math.sin(an)]); e=sm(t,0,d)*.18+.82*sm(t,D['dive'],d)**1.5
        a=np.array([.2,-14.6,1.0]); b=tip+np.array([.55,-.62,.30]); pos=a+(b-a)*e; tg=np.array([-.35,0,-.75]); tg=tg+(tip-tg)*min(1,e*2.2); return pos,tg
# ---------------------------------------------------------------- text helpers
def font(c,s,wt='Black'): c.select_font_face(f'Inter Display {wt}' if wt in('Black','ExtraBold') else 'Inter',0,1); c.set_font_size(s)
def tw(c,s): return c.text_extents(s).x_advance
def txt(c,s,x,y,sz,col=WHT,al=1,anchor='c',ol=0,wt='Black'):
    font(c,sz,wt); L=tw(c,s); x-= L/2 if anchor=='c' else L if anchor=='r' else 0
    c.move_to(x,y); c.text_path(s)
    if ol: c.set_source_rgba(0,0,0,.92*al); c.set_line_width(ol); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col,al); c.fill(); return L
def rr(c,x,y,ww,h,r): c.new_path(); c.arc(x+ww-r,y+r,r,-math.pi/2,0); c.arc(x+ww-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
# captions: groups of 2-4 words, the spoken word pops
def groups(l):
    g=[];cur=[]
    for k,(x,a,b) in enumerate(I[l]['words']):
        cur.append((x.replace('*',''),x.startswith('*'),S[l]+a,S[l]+b)); L=len(' '.join(q[0] for q in cur))
        if x.rstrip('*')[-1] in '.?,' or len(cur)==3 or L>15: g.append(cur);cur=[]
    if cur: g.append(cur)
    if len(g)>1 and len(g[-1])==1 and len(g[-2])<3 and g[-2][-1][0][-1] not in '.?,': g[-2]+=g.pop()
    return g
GR=[]
for l in S:
    if l==0: continue
    g=groups(l); nxt=S.get(l+1,T)
    for k,q in enumerate(g): GR.append((q,q[0][2]-.04,(g[k+1][0][2]-.04) if k+1<len(g) else min(nxt-.04,q[-1][3]+.45)))
def captions(c,t):
    for q,a,b in GR:
        if a<=t<b:
            sz=92; font(c,sz); sp=32; L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            if L>900: sz*=900/L; font(c,sz); L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            k=.82+.18*back((t-a)/.16); c.save(); c.translate(W/2,1290); c.scale(k,k); x0=-L/2
            for x,hot,wa,wb in q:
                font(c,sz); wl=tw(c,x); on=t>=wa-.03; z=1+.06*max(0,1-abs(t-wa-.05)/.14) if on else 1
                c.save(); c.translate(x0+wl/2,0); c.scale(z,z); txt(c,x,0,0,sz,YEL if hot and on else WHT,1 if on else .55,'c',15); c.restore(); x0+=wl+sp
            c.restore(); return
# the clock
ST=[('now',B['now']+.25,'RIGHT NOW',0),('min',w(4,'Minutes'),'MINUTES',1),('24',w(5,'24')-.05,'24 HOURS',2),('days',w(6,'days')-.3,'A FEW DAYS',3),('yr',w(10,'1')-.05,'1–2 YEARS',4),('15',w(11,'15')-.05,'15 YEARS',5)]
def years(t): return 2*sm(t,w(10,'risk')-.2,w(10,'sharply')+.3)+13*sm(t,w(11,'15')-.05,w(11,'close')+.3)      # shared by the clock and the curve
def nic(t): return 1-sm(t,.9,D['day1']-1.2)
def hours(t): return min(24,-2*math.log2(max(nic(t),2**-12)))      # nicotine halves about every 2 hours
def clock(c,t):
    if t<ST[0][1] or t>B['cigend']+.25: return
    a=sm(t,ST[0][1],ST[0][1]+.25)*(1-sm(t,B['cigend'],B['cigend']+.25)); k=max(j for j in range(6) if t>=ST[j][1]); q=t-ST[k][1]; lab=ST[k][2]
    if k==2: h=hours(t-B['day1']); lab=f'{max(1,int(h))} HOUR'+('S' if h>=2 else '')
    if k==5: lab=f'{max(2,int(years(t)+.01))} YEARS'
    txt(c,'STILL SMOKING' if k==0 else 'TIME SINCE LAST CIGARETTE',W/2,206,30,(.80,.86,.95),a,'c',7,'Bold')
    z=1+.16*max(0,1-q/.22); c.save(); c.translate(W/2,312); c.scale(z,z); txt(c,lab,0,0,104,RED if k==0 else WHT,a,'c',14); c.restore()
    x0,x1,y=190,890,362; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(10); c.set_source_rgba(1,1,1,.25*a); c.move_to(x0,y); c.line_to(x1,y); c.stroke()
    nx=ST[k+1][1] if k<5 else B['cigend']; pg=(k+ (sm(t,ST[k][1],nx)*.72 if k<5 else 0))/5; px=x0+(x1-x0)*pg
    c.set_source_rgba(*YEL,a); c.move_to(x0,y); c.line_to(px,y); c.stroke()
    for j in range(6):
        c.arc(x0+(x1-x0)*j/5,y,11,0,7); c.set_source_rgba(*(YEL if j<=k else (.45,.5,.58)),a); c.fill()
    c.arc(px,y,19+3*math.sin(t*7),0,7); c.set_source_rgba(*YEL,.35*a); c.fill(); c.arc(px,y,13,0,7); c.set_source_rgba(1,1,1,a); c.fill()
def pointer(c,x,y,lx,ly,s,a,col=WHT,dot=None):
    if a<=0: return
    e=sm(a); font(c,42,'Bold'); L=tw(c,s)+(44 if dot else 0); bx=lx-L/2-24
    ex=min(max(x,bx+20),bx+L+28); ey=ly+22 if y>ly else ly-54
    c.set_line_width(5); c.set_source_rgba(0,0,0,.5*e); c.move_to(ex,ey+2); c.line_to(ex+(x-ex)*e,ey+(y-ey)*e+2); c.stroke(); c.set_source_rgba(1,1,1,.95*e); c.move_to(ex,ey); c.line_to(ex+(x-ex)*e,ey+(y-ey)*e); c.stroke()
    c.arc(x,y,11*e,0,7); c.set_source_rgba(1,1,1,e); c.fill(); rr(c,bx,ly-54,L+48,76,20); c.set_source_rgba(.02,.04,.09,.82*e); c.fill(); tx=lx-L/2
    if dot: c.arc(tx+13,ly-16,14,0,7); c.set_source_rgba(*dot,e); c.fill_preserve(); c.set_source_rgba(1,1,1,.8*e); c.set_line_width(2.5); c.stroke(); tx+=44
    txt(c,s,tx,ly,42,col,e,'l',0,'Bold')
def chip(c,x,y,s,a,dot):
    if a<=0: return
    e=back(a) ; al=sm(a,0,.5); font(c,40,'Bold'); L=tw(c,s)+92; c.save(); c.translate(x,y); c.scale(max(.01,e),max(.01,e)); rr(c,-L/2,-38,L,74,37); c.set_source_rgba(.02,.04,.09,.84*al); c.fill()
    c.arc(-L/2+38,0,15,0,7); c.set_source_rgba(*dot,al); c.fill_preserve(); c.set_source_rgba(1,1,1,.85*al); c.set_line_width(2.5); c.stroke(); txt(c,s,-L/2+66,14,40,WHT,al,'l',0,'Bold'); c.restore()
def bphase(t): q=min(t,3.4); return 1.6*q+(1.15-1.6)*q*q/6.8+max(0,t-3.4)*1.15
def ecg(p): p%=1; g=lambda m,s,h:h*math.exp(-((p-m)/s)**2); return g(.09,.03,.14)+g(.195,.010,-.16)+g(.22,.013,1)+g(.247,.011,-.28)+g(.50,.05,.26)   # P, QRS, T; squeeze follows the QRS
def overlay(c,n,t,d,t_abs):
    dt=lambda a,ln=.3:(t_abs-a)/ln
    if n in('cig','cigend'):
        if n=='cig':
            f=1-sm(t,1.62,1.95)
            for s,y,sz,col,at in(('THIS IS YOUR',470,74,WHT,-1),('LAST',640,190,YEL,w(0,'last')-.05),('CIGARETTE',760,100,WHT,w(0,'cigarette')-.05)):
                q=dt(at,.18) if at>=0 else 1
                if q>0: k=1.25-.25*back(q); c.save(); c.translate(70,y); c.scale(k,k); txt(c,s,0,0,sz,col,min(1,q*2)*f,'l',16); c.restore()
    if n=='now':
        a=dt(w(2,'nicotine')); b=dt(w(3,'carbon')); out=1-sm(t,d-.3,d)
        chip(c,300,1430,'Nicotine',min(1,a)*out if a>0 else 0,(.85,.92,.1)); chip(c,700,1430,'Carbon monoxide',min(1,b)*out if b>0 else 0,(.22,.22,.25))
        q=sm(t_abs,w(2,'squeezing')-.1,w(2,'squeezing')+.5)*(1-sm(t_abs,S[3]-.1,S[3]+.2))   # arrows squeeze with the wall
        if q>0:
            pos,tg=camof('now',t,d)
            for sd in(-1,1):
                x,y=proj((sd*2.75,0,tg[2]-.2),pos,tg); s=26*math.sin(t*6); x+=sd*(18+s*.4); c.save(); c.translate(min(1010,max(70,x)),y); c.scale(-sd*1.0,1); c.move_to(58,0); c.line_to(0,-46); c.line_to(0,-18); c.line_to(-46,-18); c.line_to(-46,18); c.line_to(0,18); c.line_to(0,46); c.close_path(); c.set_source_rgba(*YEL,q); c.fill_preserve(); c.set_source_rgba(0,0,0,.7*q); c.set_line_width(5); c.stroke(); c.restore()
    if n=='beat':
        a=sm(t,.1,.5); y0=1470; c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path()
        for k in range(361):
            tt=t-2.2*(1-k/360); x=110+k*2.15; y=y0-ecg(bphase(tt) if tt>=0 else 1.6*tt)*120; (c.move_to if k==0 else c.line_to)(x,y)
        c.set_source_rgba(0,0,0,.55*a); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgba(*RED,a); c.set_line_width(7); c.stroke(); c.arc(110+360*2.15,y0-ecg(bphase(t))*120,13,0,7); c.set_source_rgba(1,1,1,a); c.fill()
        e=dt(w(4,'drops'),.35)
        if e>0: k=back(e); c.save(); c.translate(955,1450+10*math.sin(t*6)); c.scale(k,k); c.move_to(0,58); c.line_to(-46,0); c.line_to(-18,0); c.line_to(-18,-56); c.line_to(18,-56); c.line_to(18,0); c.line_to(46,0); c.close_path(); c.set_source_rgba(.35,.95,.5,1); c.fill_preserve(); c.set_source_rgba(0,0,0,.7); c.set_line_width(5); c.stroke(); c.restore()
    if n=='day1':
        lv=nic(t); a=sm(t,.1,.4); x0,x1,y=200,880,1432; txt(c,'NICOTINE IN BLOOD',x0,y-22,32,WHT,a,'l',8,'Bold'); rr(c,x0,y,x1-x0,34,17); c.set_source_rgba(.02,.04,.09,.8*a); c.fill()
        if lv>.03: rr(c,x0,y,max(34,(x1-x0)*lv),34,17); c.set_source_rgba(.85,.92,.1,a); c.fill()
        txt(c,'ZERO' if hours(t)>=24 else '',x1,y-20,44,(.35,.95,.5),a,'r',9)
    if n=='seats':
        a=dt(w(6,'Carbon')); b=dt(w(6,'Oxygen')); chip(c,330,1430,'Carbon monoxide',min(1,a)*(1-sm(t,D['off']+1.9,D['off']+2.3)) if a>0 else 0,(.22,.22,.25)); chip(c,770 if b<0 else 540,1430,'Oxygen',min(1,b) if b>0 else 0,BLU)
    if n=='plaque':
        pos,tg=camof('plaque',t,d); x,y=proj((1.35,0,-5.0),pos,tg); a=dt(w(8,'plaque')-.1); pointer(c,min(x,930),y,760,y-330,'Plaque',min(1,a)*(1-sm(t_abs,S[9]-.2,S[9])) if a>0 else 0,YEL)
    if n=='risk':
        pos,tg=camof('risk',t,d); x,y=proj((1.39,-1.73,-.01),pos,tg); a=dt(S[10]+.9); out=1-sm(t_abs,S[10]+3.4,S[10]+3.7)
        pointer(c,x,y,700,520,'Coronary artery',min(1,a)*out if a>0 else 0)
        # risk curve: sharp early fall, half the added risk by 3-6 years, close to baseline by 15
        a=sm(t_abs,S[10]+1.0,S[10]+1.4)*(1-sm(t,d-.25,d)); x0,x1,yb,yt=170,900,1548,1396
        if a>0:
            R=lambda y:math.exp(-y/4.5)*.93+.07; yr=years(t_abs)
            rr(c,x0-50,yt-76,x1-x0+100,yb-yt+122,28); c.set_source_rgba(.02,.04,.09,.80*a); c.fill(); txt(c,'EXTRA HEART DISEASE RISK',x0+0,yt-26,30,WHT,a,'l',0,'Bold')
            c.set_dash([14,12]); c.set_line_width(4); c.set_source_rgba(.35,.95,.5,.9*a); c.move_to(x0,yb); c.line_to(x1,yb); c.stroke(); c.set_dash([]); txt(c,'nonsmoker level',x0,yb+34,27,(.35,.95,.5),a,'l',0,'Bold'); [txt(c,q,x0+(x1-x0)*v/15,yb+34,27,WHT,a*(.95 if yr>=v-.02 else .4),an_,0,'Bold') for q,v,an_ in (('15 yrs',15,'r'),)]
            c.new_path(); K=60
            for k in range(K+1): yq=yr*k/K; c.line_to(x0+(x1-x0)*yq/15,yb-(yb-yt)*R(yq))
            c.set_line_width(9); c.set_source_rgba(*YEL,a); c.stroke(); c.arc(x0+(x1-x0)*yr/15,yb-(yb-yt)*R(yr),13,0,7); c.set_source_rgba(1,1,1,a); c.fill()
    if B['now']+.4<t_abs<B['cigend'] : txt(c,'Source: CDC   •   Illustration, not to scale',W/2,1632,25,(.82,.86,.92),.8,'c',5,'Bold')
# smoke that rises from the ember
def smoke(im,n,t,f):
    pos,tg=camof('cig',f/24,D['cig']); an=math.radians(-60); x,y=proj((3.45*math.cos(an),0,-3.45*math.sin(an)),pos,tg); k=14.6/np.linalg.norm(np.array(pos)-np.array(tg)); al=max(0,1-sm(f/24,1.9,2.9))
    if al<=0: return im
    sw,sh=W//4,H//4; sf=cairo.ImageSurface(cairo.FORMAT_A8,sw,sh); c=cairo.Context(sf); c.scale(.25,.25); c.set_line_cap(1); ph=f/24
    for s in range(5):
        px,py=x,y; 
        for j in range(1,46):
            u=j/45; ny=y-u*900; nx=x+(math.sin(u*7-ph*2.6+s*.7)*60*u+math.sin(u*15-ph*4.1+s*1.9)*26*u-40*u)*k
            c.set_line_width((4+46*u)*(.5+.25*s)); c.set_source_rgba(1,1,1,.17*(1-u)**1.1*al*min(1,u*8)); c.move_to(px,py); c.line_to(nx,ny); c.stroke(); px,py=nx,ny
    a=np.frombuffer(sf.get_data(),np.uint8).reshape(sh,sf.get_stride())[:,:sw]; m=Image.fromarray(a.copy()).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC)
    return Image.composite(Image.new('RGB',(W,H),(205,215,232)),im,m)
XF=5
def picture(i):
    n,f,nm,t,d=src(i); im=raw(n,f)
    if n=='cig': im=smoke(im,n,t,f)
    left=d-t
    if left<XF/FPS: q=1-left*FPS/XF; im=zoom(im,1+.55*q*q,9*q) if nm!='cigend' else im
    if t<XF/FPS and i>0: q=1-t*FPS/XF; im=zoom(im,1+.45*q*q,10*q)
    a=np.asarray(im,np.float32)
    if nm=='cigend': q=min(1,i/ (NF-1)); fx=sm(t,d*.55,d); v=1-(1-VIG*SHADE)*(1-fx); a=a*v
    elif nm=='cig': fx=sm(t,.0,.6)*0; a=a*1.0
    else: a=a*VIG*SHADE
    fl=0      # flash through the ember into the artery, and on the answer
    if nm=='now': fl=max(0,1-t/.22)
    if nm=='cig': fl=max(fl,sm(t,d-.22,d)*.8)
    if fl: a=a*(1-fl)+np.array([255,120,40],np.float32)*fl
    if nm=='risk' and t<.25: a=a+90*(1-t/.25)
    return np.clip(a,0,255).astype(np.uint8),nm,t,d
def frame(i):
    a,nm,t,d=picture(i); b=np.empty((H,W,4),np.uint8); b[...,0],b[...,1],b[...,2],b[...,3]=a[...,2],a[...,1],a[...,0],255
    sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,W,H,W*4); c=cairo.Context(sf); ta=i/FPS; overlay(c,nm,t,d,ta); clock(c,ta); captions(c,ta); sf.flush(); return b
if __name__=='__main__':
    if sys.argv[1]=='seg':      # seg k n -> one part of the video, so parts can run at the same time
        k,n=int(sys.argv[2]),int(sys.argv[3]); a,b=NF*k//n,NF*(k+1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',f'seg{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
    else:
        out=[Image.fromarray(frame(min(NF-1,round(float(s)*FPS)))[...,[2,1,0]]).resize((432,768)) for s in sys.argv[2:]]
        n=len(out); cols=min(5,n); g=Image.new('RGB',(432*cols,768*((n+cols-1)//cols)))
        for j,o in enumerate(out): g.paste(o,(432*(j%cols),768*(j//cols)))
        g.save(sys.argv[1])
