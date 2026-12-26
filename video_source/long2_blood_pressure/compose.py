# python3 compose.py seg k n | still out.png shot:t [shot:t ...]
import json,sys,os,math,glob,subprocess,numpy as np,cairo,cv2
from flow import mid
from script import S as SCR
cv2.setNumThreads(1)
TL=json.load(open('timeline.json')); I=json.load(open('vo/info.json')); st=TL['starts']; FPS=24; T=TL['total']; NF=round(T*FPS); W,H=1920,1080; EV=TL['ev']
SH=TL['shots']; B={s['name']:s['start'] for s in SH}; DU={s['name']:s['dur'] for s in SH}; SHOWN={a:d for a,_,_,d in SCR}; SEC={a:b for a,b,_,_ in SCR}
w=lambda l,k,n=0:st[l]+[a for x,a,b in I[l]['words'] if k.lower() in x.lower()][n]
end=lambda l:st[l]+I[l]['dur']
YEL=(1,.82,.12); WHT=(1,1,1); RED=(1,.25,.21); BLU=(.36,.72,1); GRN=(.28,.92,.50); ORG=(1,.56,.14); INK=(.02,.045,.09); GRY=(.62,.70,.80)
sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def back(u): u=min(1,max(0,u)); return 1+2.2*(u-1)**3+1.2*(u-1)**2
_x=np.linspace(0,1,241); _w=np.where(_x<.16,np.sin(np.clip(_x/.16,0,1)*np.pi/2)**1.6,0)+np.where(_x>=.16,np.exp(-(np.maximum(_x-.16,0)/.30)**1.25),0)-.13*np.exp(-((_x-.40)/.035)**2)+.10*np.exp(-((_x-.47)/.06)**2); _w=(_w-_w[-1])/(_w.max()-_w[-1])
wave=lambda p:float(np.interp(p%1,_x,_w))
# ---------------------------------------------------------------- picture: rendered frames plus optical-flow in-betweens
FD=os.environ.get('FD','f'); have={}; meta={}; DR={}
for s in SH:
    n=s['name']; q='pulse' if n=='gauge' else n; nn=lambda d:sorted(int(os.path.basename(p)[:4]) for p in glob.glob(f'{d}/{q}/*.png')); full=len(nn('f'))>=.97*len(range(0,round(s['dur']*FPS),s['step'])) or n=='gauge'; DR[n]=f'f/{q}' if full else f'{FD}/{q}'; have[n]=nn(DR[n].split('/')[0]); p=f'f/{q}/meta.json'; meta[n]=json.load(open(p)) if os.path.exists(p) else []
C={}
def rd(n,f):
    if (n,f) not in C:
        if len(C)>4: C.pop(next(iter(C)))
        C[n,f]=cv2.cvtColor(cv2.imread(f'{DR[n]}/{f:04d}.png'),cv2.COLOR_BGR2RGB)
    return C[n,f]
def pic(n,k):
    h=have[n]
    if not h: return np.full((540,960,3),(24,34,48),np.uint8)
    if n=='gauge': m=h[-1]; q=k%(2*m); k=q if q<=m else 2*m-q
    k=min(k,h[-1]); i=np.searchsorted(h,k,side='right')-1; i=max(0,i); a=h[i]
    if a==k or i+1>=len(h) or h[i+1]-a>8 or DR[n][0]!='f': return rd(n,a)
    b=h[i+1]; return mid(rd(n,a),rd(n,b),(k-a)/(b-a))
def shot(t): return next(s for s in reversed(SH) if t>=s['start']-1e-6)
def mt(n,k,key): m=meta[n]; q=m[min(k,len(m)-1)].get(key) if m else None; return (q[0]*W,q[1]*H) if q and q[2]>0 else None
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.55*np.clip(((xx/W-.5)**2*1.25+(yy/H-.5)**2*1.35)-.16,0,1)-.34*np.clip((yy-840)/240,0,1)**1.3)[...,None].astype(np.float32)
# ---------------------------------------------------------------- text helpers
def font(c,s,wt='Black'): c.select_font_face(f'Inter Display {wt}' if wt in('Black','ExtraBold') else 'Inter',0,1); c.set_font_size(s)
def tw(c,s): return c.text_extents(s).x_advance
def txt(c,s,x,y,sz,col=WHT,al=1,anchor='c',ol=0,wt='Black'):
    if al<=0: return 0
    font(c,sz,wt); L=tw(c,s); x-= L/2 if anchor=='c' else L if anchor=='r' else 0
    c.move_to(x,y); c.text_path(s)
    if ol: c.set_source_rgba(0,0,0,.9*al); c.set_line_width(ol); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col,al); c.fill(); return L
def rr(c,x,y,ww,h,r): c.new_path(); c.arc(x+ww-r,y+r,r,-math.pi/2,0); c.arc(x+ww-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def panel(c,x,y,ww,h,a=1,r=26,col=INK,o=.80,bar=None):
    rr(c,x,y,ww,h,r); c.set_source_rgba(*col,o*a); c.fill()
    if bar: c.save(); rr(c,x,y,ww,h,r); c.clip(); c.rectangle(x,y,12,h); c.set_source_rgba(*bar,a); c.fill(); c.restore()
class at:       # scale-in around a point
    def __init__(s,c,x,y,k): s.c,s.a=c,(x,y,max(k,.001))
    def __enter__(s): s.c.save(); s.c.translate(s.a[0],s.a[1]); s.c.scale(s.a[2],s.a[2])
    def __exit__(s,*a): s.c.restore()
def big(c,s,x,y,sz,col,t,t0,t1=1e9,anchor='c',ol=16,d=.22):    # headline that springs in on its word and leaves quickly
    if t<t0 or t>t1: return
    a=min(1,(t-t0)/.10)*(1-sm(t,t1-.18,t1)); k=.72+.28*back((t-t0)/d)
    with at(c,x,y,k): txt(c,s,0,0,sz,col,a,anchor,ol)
def tick(c,x,y,r,a=1,ok=True):
    c.arc(x,y,r,0,7); c.set_source_rgba(*(GRN if ok else RED),a); c.fill(); c.set_line_width(r*.26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(1,1,1,a)
    if ok: c.move_to(x-r*.42,y+r*.02); c.line_to(x-r*.10,y+r*.36); c.line_to(x+r*.46,y-r*.32)
    else: c.move_to(x-r*.32,y-r*.32); c.line_to(x+r*.32,y+r*.32); c.move_to(x+r*.32,y-r*.32); c.line_to(x-r*.32,y+r*.32)
    c.stroke()
def tag(c,p,lx,ly,s,t,t0,t1=1e9,col=WHT,dot=None,sz=42):      # label with a line to the exact structure
    if p is None or t<t0 or t>t1: return
    a=(1-sm(t,t1-.2,t1)); e=sm(t,t0,t0+.28); x,y=p; x=min(W-20,max(20,x)); y=min(H-20,max(20,y)); font(c,sz,'Bold'); L=tw(c,s); bw=L+52; bh=sz*1.72; bx,by=lx-bw/2,ly-bh/2; ex=min(max(x,bx+18),bx+bw-18); ey=by+bh if y>ly+bh/2 else by if y<ly-bh/2 else ly
    if by<=y<=by+bh: ex=bx+bw if x>lx else bx
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for q,o,ww in((INK,.55,10),(dot or WHT,.98,4.5)): c.set_line_width(ww); c.set_source_rgba(*q,o*a); c.move_to(ex,ey); c.line_to(ex+(x-ex)*e,ey+(y-ey)*e); c.stroke()
    if e>.9: r=9+5*max(0,math.sin(t*5)); c.arc(x,y,r+6,0,7); c.set_source_rgba(*(dot or WHT),.30*a); c.fill(); c.arc(x,y,8,0,7); c.set_source_rgba(1,1,1,a); c.fill()
    k=.8+.2*back((t-t0)/.22)
    with at(c,lx,ly,k): rr(c,-bw/2,-bh/2,bw,bh,18); c.set_source_rgba(*INK,.88*a); c.fill_preserve(); c.set_source_rgba(*(dot or WHT),.9*a); c.set_line_width(3); c.stroke(); txt(c,s,0,sz*.35,sz,col,a,'c',0,'Bold')
def ring(c,p,r,t,col=RED,a=1,k=1.0):
    if p is None: return
    for q in range(2): u=((t*1.1+q*.5)%1); c.arc(p[0],p[1],r*(1+.55*u),0,7); c.set_source_rgba(*col,.55*(1-u)*a); c.set_line_width(7); c.stroke()
    c.arc(p[0],p[1],r,0,7); c.set_source_rgba(*col,a); c.set_line_width(9); c.stroke()
def arrow(c,x,y,L,ang,col,a=1,ww=26):
    c.save(); c.translate(x,y); c.rotate(ang); c.move_to(0,-ww/2); c.line_to(L-ww*1.3,-ww/2); c.line_to(L-ww*1.3,-ww*1.15); c.line_to(L,0); c.line_to(L-ww*1.3,ww*1.15); c.line_to(L-ww*1.3,ww/2); c.line_to(0,ww/2); c.close_path(); c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(0,0,0,.55*a); c.set_line_width(4); c.stroke(); c.restore()
# ---------------------------------------------------------------- the monitor's own screen, drawn flat then mapped onto its four corners
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g','?':'abge',' ':''}
def seg7(c,s,x,y,h,col,a=1):
    g=h*.5; th=h*.105
    for ch in s:
        for k in 'abcdefg':
            on=k in SEG.get(ch,''); q=dict(a=(0,0,g,0),b=(g,0,g,h/2),c=(g,h/2,g,h),d=(0,h,g,h),e=(0,h/2,0,h),f=(0,0,0,h/2),g=(0,h/2,g,h/2))[k]; dx,dy=(q[2]-q[0]),(q[3]-q[1]); L=math.hypot(dx,dy); ux,uy=dx/L*th*.62,dy/L*th*.62; c.set_line_width(th); c.set_line_cap(cairo.LINE_CAP_BUTT); c.move_to(x+q[0]+ux-.10*(q[1]-h/2)*0,y+q[1]+uy); c.line_to(x+q[2]-ux,y+q[3]-uy); c.set_source_rgba(*col,a*(1 if on else .055)); c.stroke()
        x+=g+h*.24
    return x
def screen(sy,di,pu,col,t,msg=None):
    sw,sh_=520,540; s=cairo.ImageSurface(cairo.FORMAT_RGB24,sw,sh_); c=cairo.Context(s); c.set_source_rgb(.010,.018,.030); c.paint(); c.set_source_rgba(*col,.05); c.rectangle(0,0,sw,sh_); c.fill()
    for lab,v,y,h in(('SYS',sy,46,172),('DIA',di,268,150)):
        txt(c,lab,22,y+44,40,GRY,1,'l',0,'Bold'); txt(c,'mmHg',22,y+76,24,GRY,.8,'l',0,'Bold'); v=str(v); wd=len(v)*(h*.5+h*.24)-h*.24; seg7(c,v,sw-34-wd,y,h,col)
    b=max(0,1-((t*1.2)%1)*2.4); c.save(); c.translate(56,478); q=1+.18*b; c.scale(q,q); c.move_to(0,20); c.curve_to(-44,-8,-22,-34,0,-12); c.curve_to(22,-34,44,-8,0,20); c.set_source_rgba(1,.3,.3,1); c.fill(); c.restore(); txt(c,msg or f'{pu}',110,494,44,WHT,.92,'l',0,'Bold'); c.set_source_rgba(1,1,1,.12); c.set_line_width(3); c.move_to(22,246); c.line_to(sw-22,246); c.move_to(22,436); c.line_to(sw-22,436); c.stroke()
    return np.ndarray((sh_,sw,4),np.uint8,s.get_data())[...,2::-1].copy()
def mapscreen(A,n,k,tex,z=1):
    m=meta[n]
    if not m: return A
    q=m[min(k,len(m)-1)]; P=np.float32([[q[f's{j}'][0]*W,q[f's{j}'][1]*H] for j in range(4)])
    if min(q[f's{j}'][2] for j in range(4))<=0.02: return A
    e1,e2=P[1]-P[0],P[3]-P[0]; ar=e1[0]*e2[1]-e1[1]*e2[0]
    if ar<260: return A
    h,w_=tex.shape[:2]; sc=max(1,(w_*h/ar)**.5); 
    if sc>1.4: tex=cv2.resize(tex,(max(8,int(w_/sc*1.3)),max(8,int(h/sc*1.3))),interpolation=cv2.INTER_AREA); h,w_=tex.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w_,0],[w_,h],[0,h]]),P); X=cv2.warpPerspective(tex,M,(W,H),flags=cv2.INTER_LINEAR).astype(np.float32); al=cv2.warpPerspective(np.full((h,w_),1,np.float32),M,(W,H))[...,None]
    r=max(3,min(40,ar**.5*.05)); g=cv2.GaussianBlur(X,(0,0),r) if ar>4000 else 0; return np.clip(A*(1-al*.82)+X*1.05+g*.55,0,255)
# reading shown at any moment
def reading(n,t):
    a='';
    if n=='h1':
        q,z=w('h1','148')-.05,w('h1','94')-.05
        if t<q: v=62+82*sm(t,0,q)**.8+3*math.sin(t*23); return (round(v),'--',WHT if v<120 else YEL if v<130 else ORG if v<140 else RED)
        return (148,94 if t>=z else round(60+34*sm(t,q+.2,z)),RED)
    if n=='h8': return ('---' if (t*2.2)%1<.25 else '???','--' if (t*2.2)%1<.25 else '??',RED)
    if n=='c6': k=math.sin(t*3.1)+.6*math.sin(t*5.3); return (round(148+4*k),round(94+2.5*k),RED)
    if n in('f0','f1','f2','f3','f4','f5','f6','f7','f8'): v=fixnum(t); return (round(v[0]),round(v[1]),RED if v[0]>139.5 else ORG)
    if n=='f9':
        q=w('f9','New')-.1
        if t<q: return (148,94,RED) if t<w('f9','Same')+.35 else (int(60+((t*140)%90)),'--',WHT)
        k=sm(t,q,w('f9','84')); return (round(148-14*sm(t,q,w('f9','134')+.2)),round(94-10*sm(t,q,w('f9','84')+.2)),ORG)
    if n=='l1': k=sm(t,w('l1','number')-.1,w('l1','move')+.45); return (round(134-16*k),round(84-8*k),GRN if k>.72 else ORG)
    if n=='l10': e_=sm(t,B['l10']+.1,B['l10']+1.25); s_=round(134-16*e_); return (s_,round(84-8*e_),GRN if s_<120 else YEL if s_<130 else ORG)
    if n in('e1','e3','e4','e5'): return (184,122,RED if (t*1.6)%1<.8 or n!='e1' else (.5,.08,.06))
    if n in('n1','n7','z1','z2','z3'): return (134,84,ORG)
    return (148,94,RED)
FX=[('f1','Bare',3),('f2','level',2),('f3','Uncross',2),('f4','Sit',2),('f5','chatting',2),('f6','go',3)]; FT=[w(a,b)+(.35 if a!='f2' else .1) for a,b,_ in FX]
def fixnum(t): s=148-sum(d*sm(t,q,q+.5) for q,(_,_,d) in zip(FT,FX)); return s,94-10*(148-s)/14
# ---------------------------------------------------------------- captions: short phrases, spoken word pops
def groups(l):
    ws=I[l]['words']; g=[];cur=[]
    for k,(x,a,b) in enumerate(ws):
        cur.append((x.replace('*',''),x.startswith('*'),st[l]+a,st[l]+b)); L=len(' '.join(q[0] for q in cur))
        if x.rstrip('*"')[-1] in '.?!' or (x.rstrip('*')[-1]==',' and L>12) or len(cur)==6 or L>30: g.append(cur);cur=[]
    if cur: g.append(cur)
    o=[]
    for q in g:
        if o and len(q)<=2 and o[-1][-1][0][-1] not in '.?!' and len(' '.join(z[0] for z in o[-1]+q))<=44: o[-1]=o[-1]+q
        else: o.append(q)
    g=o
    return g
GR=[]; ids=[a for a,*_ in SCR]
for j,l in enumerate(ids):
    g=groups(l); nx=st[ids[j+1]] if j+1<len(ids) else T
    for k,q in enumerate(g): GR.append((q,q[0][2]-.05,(g[k+1][0][2]-.05) if k+1<len(g) else min(nx-.05,q[-1][3]+.40)))
def captions(c,t):
    for q,a,b in GR:
        if a<=t<b:
            sz=66; font(c,sz); sp=19; L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            if L>1500: sz*=1500/L; font(c,sz); L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            k=.90+.10*back((t-a)/.15)
            with at(c,W/2,1006,k):
                x0=-L/2
                for x,hot,wa,wb in q:
                    font(c,sz); wl=tw(c,x); on=t>=wa-.03; z=1+.07*max(0,1-abs(t-wa-.05)/.14) if on else 1
                    with at(c,x0+wl/2,0,z): txt(c,x,0,0,sz,YEL if hot and on else WHT,1 if on else .58,'c',11)
                    x0+=wl+sp
            return
# ---------------------------------------------------------------- icons
def noicon(c,x,y,r,kind,a):
    c.arc(x,y,r,0,7); c.set_source_rgba(.95,.97,1,a); c.fill(); c.save(); c.translate(x,y); c.scale(r/100,r/100); c.set_source_rgba(.10,.13,.20,a); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind=='cup': rr(c,-42,-18,66,62,14); c.fill(); c.arc(28,8,17,-1.3,1.3); c.stroke(); [(c.move_to(q,-32),c.curve_to(q-9,-42,q+9,-50,q,-62),c.stroke()) for q in(-24,-2)]
    if kind=='cig': c.rectangle(-56,6,72,20); c.fill(); c.set_source_rgba(.95,.45,.10,a); c.rectangle(20,6,16,20); c.fill(); c.set_source_rgba(.45,.5,.58,a); c.set_line_width(8); c.move_to(42,-2); c.curve_to(58,-18,30,-30,46,-52); c.stroke()
    if kind=='gym': c.set_line_width(12); c.move_to(-34,0); c.line_to(34,0); c.stroke(); [(rr(c,q-8,-30,16,60,6),c.fill()) for q in(-36,36)]; [(rr(c,q-6,-20,12,40,5),c.fill()) for q in(-54,54)]
    c.restore(); c.set_source_rgba(*RED,a); c.set_line_width(r*.13); c.arc(x,y,r*.96,0,7); c.stroke(); c.move_to(x-r*.66,y-r*.66); c.line_to(x+r*.66,y+r*.66); c.stroke()
def clockface(c,x,y,r,f,s,col,a=1,sub=''):
    c.arc(x,y,r,0,7); c.set_source_rgba(*INK,.82*a); c.fill(); c.set_line_width(r*.13); c.arc(x,y,r*.88,0,7); c.set_source_rgba(1,1,1,.18*a); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if f>0: c.arc(x,y,r*.88,-math.pi/2,-math.pi/2+2*math.pi*f); c.set_source_rgba(*col,a); c.stroke()
    txt(c,s,x,y+(r*.20 if not sub else r*.12),r*.62,WHT,a); 
    if sub: txt(c,sub,x,y+r*.44,r*.22,GRY,a,'c',0,'Bold')
NAMES=['Cuff over a sleeve','Arm hanging down','Legs crossed','No back support','Talking','Full bladder']; PTS=['+5 to 50','about +6','+2 to 8','about +6','about +10','about +10']; FIXD=['Bare skin','Arm at heart level','Feet flat','Back supported','Quiet, no phone','Empty bladder']
def dots(c,x,y,n,t,a=1,r=17,gap=52):
    for j in range(6):
        q=t-FT[j]; X=x+j*gap
        if q>0: 
            with at(c,X,y,.6+.4*back(q/.3)): tick(c,0,0,r+2,a)
        else: c.arc(X,y,r,0,7); c.set_source_rgba(*(RED if j==n else (.32,.38,.46)),a); c.fill(); txt(c,'?' if j==5 and t<st['f6'] else str(j+1),X,y+r*.38,r*1.1,WHT,a,'c',0,'Bold')
def hud(c,t,a=1):       # running reading during the fixing game
    v=fixnum(t); x,y=1500,44; panel(c,x,y,376,214,a); txt(c,'EXAMPLE READING',x+188,y+42,25,GRY,a,'c',0,'Bold'); d=max([max(0,1-(t-q)/.95) if t>=q else 0 for q in FT]); col=RED if v[0]>139.5 else ORG
    with at(c,x+188,y+128,1+.13*d): txt(c,f'{round(v[0])}/{round(v[1])}',0,0,88,col if d<.12 else GRN,a)
    dots(c,x+58,y+176,next((j for j in range(6) if t<FT[j]),6),t,a)
def overlay(c,n,t,k,u):       # t absolute, k frame in shot, u seconds in shot
    m=lambda q:mt(n,k,q); d=DU[n]
    if n=='h1':
        big(c,'148/94',1390,360,210,RED,t,w('h1','94')-.05,1e9)
        if t>w('h1','94')+.25: a=sm(t,w('h1','94')+.25,w('h1','94')+.45); txt(c,'HIGH?',1390,470,72,WHT,a,'c',12)
    if n=='h2':
        [big(c,z_,300,y_,112,YEL,t,w('h2',"don't")-.05,st['h3']-.05) for z_,y_ in(("DON'T",190),('TRUST IT',305))]
        if t>st['h3']+.35:
            q=w('h3','five')-.05; big(c,'5 MISTAKES',390,200,102,RED,t,q); 
            for j in range(5):
                z=q+.25+j*.13
                if t>z:
                    with at(c,150+j*120,290,back((t-z)/.25)): c.arc(0,0,44,0,7); c.set_source_rgba(*RED,1); c.fill(); txt(c,'?',0,21,60)
            q=w('h3','up')-.25
            if t>q: arrow(c,1640,560,300*back((t-q)/.35)+1,-math.pi/2,RED,1,60); txt(c,'148/94',1640,660,84,WHT,1,'c',12)
    if n=='h4':
        q=w('h4','seconds')+.25; f=(t-q)/3.0
        [big(c,z_,365,y_,z2_,YEL,t,st['h4']+.1) for z_,y_,z2_ in(('FIND THE',160,76),('5 MISTAKES',268,94))]
        if 0<=f<1.02: r=max(0,3-(t-q)); s=str(max(1,math.ceil(r))); z=1+.10*max(0,1-((3-r)%1)/.18); 
        if 0<=f<1.02:
            with at(c,1660,250,z): clockface(c,0,0,170,max(0,1-f),s,YEL if r>1 else RED)
    if n=='h5':
        p=m('pelvis'); p=(p[0]-10,p[1]-140) if p else p; a=sm(u,.5,.9)
        if p and a>0: ring(c,p,96+30*sm(u,.8,2.5),t,RED,a); txt(c,'?',p[0],p[1]+48+12*sm(u,.8,2.5),130+40*sm(u,.8,2.5),WHT,a,'c',14)
        big(c,'MISTAKE #6',1480,170,104,RED,t,w('h5','sixth')-.05); big(c,"YOU CAN'T SEE IT",1480,262,62,WHT,t,w('h5',"can't")-.05)
    if n=='h6':
        q=w('h6','all')-.1; big(c,"LET'S FIX ALL 6",1330,170,100,GRN,t,w('h6','fix')-.05)
        for j in range(6):
            z=q+j*.11
            if t>z:
                with at(c,1020+j*124,270,back((t-z)/.25)): c.arc(0,0,42,0,7); c.set_source_rgba(*RED,1); c.fill(); txt(c,'?' if j==5 else str(j+1),0,19,54)
    if n=='crowd':
        q=w('h7','nearly')-.05; big(c,'48%',960,140,164,RED,t,q,w('h7','and it')-.1 if False else 1e9); a=sm(t,q+.35,q+.65); txt(c,'of U.S. adults have high blood pressure',960,196,44,WHT,a,'c',9,'Bold')
        q=w('h7','no')-.05; 
        if t>q: big(c,'NO WARNING SIGNS',960,880-20,92,YEL,t,q)
        txt(c,'Source: CDC',W-40,60,27,(.85,.88,.93),a*.9,'r',5,'Bold')
    if n=='h8':
        q=w('h8','call')-.05; [big(c,z_,1620,y_,88,WHT,t,st['h8']+.35,q) for z_,y_ in(('STAY FOR',560),('THIS ONE',655))]; [big(c,z_,1640,y_,190,RED,t,q) for z_,y_ in(('CALL',600),('911',780))]
    if n=='slab1':
        q=m('biceps'); tag(c,(q[0]+85,q[1]+20) if q else None,1500,150,'Biceps',t,B[n]+.25,B[n]+1.75); tag(c,m('bone'),1610,560,'Arm bone (humerus)',t,B[n]+.45,B[n]+1.75); tag(c,m('artery'),1380,250,'Brachial artery',t,w('w2','brachial')-.15,1e9,YEL,RED,50)
    if n=='pulse':
        x0,x1,y0,y1=120,1800,52,300; a=sm(u,.1,.5); panel(c,x0-50,y0-22,x1-x0+100,y1-y0+44,a,o=.78); txt(c,'PRESSURE INSIDE THE ARTERY',x0-16,y0+22,27,GRY,a,'l',0,'Bold'); Y=lambda v:y1-22-v*(y1-y0-74); c.set_line_join(cairo.LINE_JOIN_ROUND)
        sy=w('w3','top')-.3; dy=w('w4','bottom')-.3
        for q,v,s,col,dx in((sy,1,'TOP NUMBER  =  SYSTOLIC',RED,0),(dy,0,'BOTTOM NUMBER  =  DIASTOLIC',BLU,0)):
            e=sm(t,q,q+.35)
            if e>0: c.set_dash([16,12]); c.set_line_width(4); c.set_source_rgba(*col,e*a); c.move_to(x0,Y(v)); c.line_to(x0+(x1-x0)*e,Y(v)); c.stroke(); c.set_dash([])
        c.new_path(); K=420; X=x0+(x1-x0)*.80
        for j in range(K+1): tt=u-4.6*(1-j/K); c.line_to(x0+(X-x0)*j/K,Y(wave(tt*1.15-.18)))
        c.set_line_width(9); c.set_source_rgba(*YEL,a); c.stroke(); v=wave(u*1.15-.18); c.arc(X,Y(v),15,0,7); c.set_source_rgba(1,1,1,a); c.fill()
        big(c,'SYSTOLIC',960,470,150,RED,t,w('w3','Systolic')-.05,st['w4']-.05); big(c,'TOP NUMBER',960,560,62,WHT,t,w('w3','top')-.05,st['w4']-.05); big(c,'DIASTOLIC',960,700,150,BLU,t,w('w4','Diastolic')-.05); big(c,'BOTTOM NUMBER',960,786,62,WHT,t,w('w4','bottom')-.05)
        if t<w('w2','wall')+2.2: q=m('bot'); tag(c,(q[0],q[1]-95) if q else None,1500,560,'Artery wall stretches',t,w('w2','wall')-.1,w('w3','peak')-.1)
    if n=='slab2':
        q=w('c1','inside',0)-.1; a=m('artery'); big(c,'?',a[0] if a else 700,(a[1] if a else 500)+70,200,YEL,t,q,st['c2']-.1) if a else None; big(c,'CUFF OUTSIDE',1420,150,76,BLU,t,w('c1','outside')-.1,st['c2']-.1); big(c,'PRESSURE INSIDE?',1420,240,76,YEL,t,q,st['c2']-.1); big(c,'WATCH THIS',960,170,120,YEL,t,st['c2']-.02)
    if n in('slab3','shut'):
        g=.55+.45*sm(t,B['slab3'],B['slab3']+EV['slab3']['shut']); L_=t>=st['c3']-.02; gauge2(c,t,170-52*sm(t,st['c3']+.1,B['burst']+DU['burst']) if L_ else 170*g,'CUFF LETS GO' if L_ else 'CUFF SQUEEZES',1700,250)
        if n=='slab3': tag(c,m('artery'),1180,170,'Artery pinched shut',t,w('c2','pinched')-.05,1e9,YEL,RED,48)
        else: 
            big(c,'NO BLOOD GETS THROUGH',800,150,86,RED,t,w('c2','No',0)-.02,st['c3']-.05); big(c,'SLOWLY LETS GO',800,150,86,GRN,t,st['c3']-.02)
    if n=='burst':
        gauge2(c,t,170-52*sm(t,st['c3']+.1,B['burst']+d),'CUFF LETS GO',1700,250); big(c,'BLOOD BURSTS THROUGH',800,150,92,YEL,t,w('c4','bursts')-.1,w('c4','throb')-.3); big(c,'THE ARTERY THROBS',800,150,92,RED,t,w('c4','throb')-.25)
        q=EV['burst']['at']-.15; p=m('mid')
        if u>q and p: v=wave(u*1.15-.18); [arrow(c,p[0]-360+j*300,p[1],150+60*v,0,YEL,.25+.6*v,34) for j in range(3)] if u<q+2.6 else None
    if n=='osc':
        a=m('artery')
        if a:
            for j in range(3): r=((u*1.15+j/3)%1); c.arc(a[0],a[1],60+320*r,0,7); c.set_source_rgba(*YEL,.55*(1-r)); c.set_line_width(8); c.stroke()
        x0,x1,y0=1010,1840,330; e=sm(u,.1,.5); panel(c,x0-40,70,x1-x0+80,460,e); txt(c,'WHAT THE MONITOR FEELS',x0-8,122,30,GRY,e,'l',0,'Bold'); f=sm(u,.2,3.2); c.new_path(); K=700
        for j in range(int(K*f)+1): z=j/K; env=math.exp(-((z-.46)/.21)**2); c.line_to(x0+(x1-x0)*z,y0-env*130*(wave(z*17)-.35)*1.5)
        c.set_line_width(5); c.set_source_rgba(*YEL,e); c.stroke(); q=w('c5','two')-.15
        for z,s,col in((.28,'TOP',RED),(.66,'BOTTOM',BLU)):
            if t>q: e2=sm(t,q,q+.25); c.set_line_width(6); c.set_source_rgba(*col,e2); X=x0+(x1-x0)*z; c.move_to(X,190); c.line_to(X,190+250*e2); c.stroke(); txt(c,s,X,494,40,col,e2,'c',0,'Bold')
    if n=='c6':
        big(c,'WRONG SQUEEZE',1400,150,84,RED,t,w('c6','squeeze')-.1); big(c,'TENSE BODY',1400,245,84,RED,t,w('c6','tenses')-.1); big(c,'= WRONG NUMBER',1400,350,92,YEL,t,w('c6','answer')-.35)
    if n[0]=='f' and n[1:].isdigit():
        if n not in('f9','f7'): hud(c,t,sm(t,B['f0'],B['f0']+.35))
        j=int(n[1:])-1
        if n=='f0': [big(c,z_,400,y_,150,GRN,t,w('f0','fix')-.05) for z_,y_ in(("LET'S",210),('FIX IT',365))]
        if 0<=j<6:
            a=sm(u,.05,.25); fx=FT[j]; ok=t>fx; x,y=52,44; c.save(); (c.translate(872,44),c.scale(.82,.82),c.translate(-x,-y)) if n=='f2' else None; font(c,56); ww=230+max(tw(c,NAMES[j]),tw(c,FIXD[j])); panel(c,x,y,ww,214,a,bar=GRN if ok else RED)
            with at(c,x+100,y+107,1+.2*max(0,1-abs(t-fx-.12)/.25)): (tick(c,0,0,56,a) if ok else (c.arc(0,0,56,0,7),c.set_source_rgba(*RED,a),c.fill(),txt(c,str(j+1),0,26,74,WHT,a)))
            txt(c,'FIXED' if ok else f'MISTAKE {j+1}',x+186,y+58,34,GRN if ok else RED,a,'l',0,'Bold'); txt(c,FIXD[j] if ok else NAMES[j],x+186,y+118,56,WHT,a,'l')
            q=[w('f1','5',0),w('f2','6',0),w('f3','2',0),w('f4','6',0),w('f5','10',0),w('f6','10',0)][j]-.1
            if t>q: e=back((t-q)/.25); c.save(); c.translate(x+186,y+182); c.scale(max(.01,e),max(.01,e)); txt(c,PTS[j]+' points',0,0,50,YEL if not ok else GRY,a,'l'); c.restore()
            c.restore()
        if n=='f1' and FT[0]>t: tag(c,m('cuff'),1240,330,'Shirt under the cuff',t,w('f1','sleeve')-.1,FT[0]-.05,WHT,RED)
        if n=='f1' and t>FT[0]: p=m('cuff'); 
        if n=='f2':
            q=B[n]+EV['f2']['level']-.15; p,h=m('cuff'),m('heart')
            if t>q and p and h:
                e=sm(t,q,q+.5); yv=(p[1]+h[1])/2; c.set_dash([22,14]); c.set_line_width(7); c.set_source_rgba(*YEL,1); x0=min(h[0],p[0])-150; x1=max(h[0],p[0])+170; c.move_to(x0,yv); c.line_to(x0+(x1-x0)*e,yv); c.stroke(); c.set_dash([]); v=1+.16*wave(t*1.15)
                c.save(); c.translate(h[0],h[1]); c.scale(1.7*v,1.7*v); c.move_to(0,20); c.curve_to(-44,-8,-22,-34,0,-12); c.curve_to(22,-34,44,-8,0,20); c.set_source_rgba(1,.2,.2,1); c.fill_preserve(); c.set_source_rgba(1,1,1,.9); c.set_line_width(2.5); c.stroke(); c.restore(); txt(c,'HEART LEVEL',x0-20,yv+14,44,YEL,e,'r',9)
            if t<FT[1]-1.9: tag(c,m('elbow'),1240,905,'Hanging down',t,w('f2','hanging')-.1,FT[1]-2.2,WHT,RED)
            txt(c,'Johns Hopkins trial, JAMA Internal Medicine 2024',40,H-34,26,(.86,.9,.95),sm(t,w('f2','Johns'),w('f2','Johns')+.3)*(1-sm(t,FT[1]-1.6,FT[1]-1.3)),'l',5,'Bold')
        if n=='f3':
            p=m('kneeL')
            if t<FT[2]-.2: ring(c,p,120,t,RED,sm(u,.3,.6))
            else: [ (tick(c,q[0],q[1]-120,40,sm(t,FT[2]+.35,FT[2]+.6)) if q else None) for q in(m('footL'),m('footR'))]
        if n=='f4':
            a_,b_=m('back'),m('chairback')
            if a_ and b_ and t<FT[3]-.2 and abs(a_[0]-b_[0])>30: e=sm(u,.4,.7); c.set_line_width(8); c.set_source_rgba(*RED,e); yv=a_[1]; c.move_to(a_[0],yv); c.line_to(b_[0],yv); c.stroke(); txt(c,'GAP',(a_[0]+b_[0])/2,yv-26,54,RED,e,'c',11)
        if n=='f5' and t<FT[4]-.1:
            p=m('mouth')
            if p: [ (c.arc(p[0]+28,p[1],50+j_*44+10*math.sin(t*14),-.55,.55),c.set_source_rgba(*RED,(.9-.2*j_)*sm(u,.2,.5)),c.set_line_width(11),c.stroke()) for j_ in range(3)]
        if n=='f6': 
            q=B[n]+EV['f6']['xray']+.45; tag(c,m('pelvis'),1240,420,'Full bladder',t,q,FT[5]-.05,WHT,ORG,50); q=m('pelvis'); tag(c,(q[0]-28,q[1]+78) if q else None,1240,420,'Empty: go first',t,FT[5]+.05,1e9,WHT,GRN,50)
        if n=='f7':
            q=w('f7','add')-.2; big(c,'5 + 6 + 2 + 6 + 10 + 10',1390,170,68,WHT,t,st['f7']+.05,w('f7','But')-.05)
            if q<t<w('f7','But')-.05: e=sm(t,q,q+.25); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*RED,1); c.move_to(960,146); c.line_to(960+860*e,146); c.stroke()
            big(c,'GOOD READING',1400,140,84,GRN,t,w('f7','good')-.1); big(c,'FALSE ALARM',1400,390,120,RED,t,w('f7','false')-.1); q=w('f7','into')-.1
            if t>q: arrow(c,1400,172,112*back((t-q)/.25)+1,math.pi/2,WHT,1,34)
        if n=='f8':
            for j_,(kd,wd) in enumerate((('cup','coffee'),('cig','cigar'),('gym','exercise'))):
                q=w('f8',wd)-.1
                if t>q:
                    with at(c,160+j_*220,190,back((t-q)/.25)): noicon(c,0,0,92,kd,1)
            big(c,'30 MIN BEFORE',380,360,66,WHT,t,w('f8','30')-.05); q=w('f8','Sit')-.05
            if t>q: 
                with at(c,190,520,back((t-q)/.25)): clockface(c,0,0,96,sm(t,q,q+1.3),'5',YEL,1,'MIN')
                txt(c,'Sit still',310,540,64,WHT,sm(t,q,q+.2),'l',11)
            q=w('f8','two')-.05
            if t>q:
                for j_ in range(2):
                    z=q+j_*.75
                    if t>z:
                        with at(c,190+j_*300,755,back((t-z)/.25)): rr(c,-120,-62,240,124,22); c.set_source_rgba(*INK,.88); c.fill_preserve(); c.set_source_rgba(*GRN,1); c.set_line_width(4); c.stroke(); txt(c,f'READING {j_+1}',0,-20,28,GRY,1,'c',0,'Bold'); txt(c,('136/85','132/83')[j_],0,36,54,WHT)
                txt(c,'1 min apart',636,772,46,YEL,sm(t,w('f8','minute',1)-.1,w('f8','minute',1)+.15),'l',11)
        if n=='f9':
            q=w('f9','134')-.1; big(c,'148/94',370,240,130,GRY,t,B[n]+.3); 
            if t>B[n]+.3 and t>w('f9','New')-.15: e=sm(t,w('f9','New')-.15,w('f9','New')+.1); c.set_line_width(14); c.set_source_rgba(*RED,1); c.move_to(160,196); c.line_to(160+420*e,196); c.stroke()
            big(c,'134/84',370,420,150,ORG,t,q); big(c,'SAME PERSON',370,120,56,WHT,t,st['f9']-.02)
    if n=='n1': big(c,'IS THIS NORMAL?',960,170,120,YEL,t,w('n1','normal')-.15)
    if n=='gauge': gauge(c,t)
    if n=='n7':
        big(c,'STAGE 1',380,220,140,ORG,t,w('n7','stage')-.05,w('n7','not')-.1); big(c,'134/84',380,325,86,WHT,t,w('n7','stage')+.1,w('n7','not')-.1); [big(c,z_,370,y_,100,WHT,t,w('n7','not')-.05,w('n7','But')-.1) for z_,y_ in(('NOT A',150),('DIAGNOSIS',250))]; q=w('n7','several')-.1
        if q<t<w('n7','But')-.05:
            for j_ in range(4):
                z=q+j_*.16
                if t>z: 
                    with at(c,262+(j_%2)*216,350+(j_//2)*118,back((t-z)/.25)): rr(c,-92,-50,184,100,18); c.set_source_rgba(*INK,.88); c.fill_preserve(); c.set_source_rgba(*GRN,1); c.set_line_width(4); c.stroke(); txt(c,('134/84','131/82','136/85','133/83')[j_],0,16,44)
        [big(c,z_,370,y_,116,RED,t,w('n7',"don't")-.05) for z_,y_ in(("DON'T",190),('IGNORE IT',310))]
    if n=='body':
        big(c,'YEARS OF',300,420,64,WHT,t,w('d1','years')-.1); big(c,'HIGH PRESSURE',300,500,64,RED,t,w('d1','high')-.1); 
        for q,p,x,y,s in((.45,'artery',1290,420,'Arteries'),(.95,'heart',1370,560,'Heart'),(1.5,'brain',640,130+100,'Brain'),(2.1,'kidneyR',560,800,'Kidneys'),(2.7,'eye',1330,240,'Eyes')): tag(c,m(p),x,y,s,t,B[n]+q,1e9,WHT,RED,44)
    if n=='thick':
        g=EV['thick']; tag(c,m('media'),430,170,'Muscle wall',t,B[n]+.35,B[n]+g['grow']-.05); big(c,'THICKER',640,170,110,RED,t,w('d2','thicker')-.05); big(c,'STIFFER',1210,170,110,RED,t,w('d2','stiffer')-.05); q=w('d2','space')-.1; a_,b_=m('lt2'),m('lb2')
        if t>q and a_ and b_: e=sm(t,q,q+.3); x=a_[0]; c.set_line_width(8); c.set_source_rgba(*YEL,e); c.move_to(x,a_[1]+10); c.line_to(x,b_[1]-10); c.stroke(); [(c.move_to(x-22,yy_+s_*30),c.line_to(x,yy_+s_*6),c.line_to(x+22,yy_+s_*30),c.stroke()) for yy_,s_ in((a_[1],1),(b_[1],-1))]; txt(c,'LESS SPACE',x-40,(a_[1]+b_[1])/2+22,64,YEL,e,'r',13)
    if n=='heart':
        g=EV['heart']; big(c,'PUSHES HARDER',560,160,96,YEL,t,w('d3','push')-.1,w('d3','main')-.2); tag(c,m('wall'),1500,190,'Main pumping wall (left ventricle)',t,B[n]+g['cut']+.55,B[n]+g['grow']+.1,WHT,YEL,40); big(c,'GROWS THICK',560,160,110,RED,t,w('d3','thick')-.1,w('d3','over')-.05); big(c,'CAN WEAKEN',560,160,110,RED,t,w('d3','weaken')-.1)
    if n=='brain':
        tag(c,m('put'),1000,110,'Small, deep arteries',t,B[n]+1.45,w('d4','clog')-.1,WHT,RED,46); tag(c,m('clog'),330,180,'CLOGS',t,w('d4','clog')-.05,1e9,WHT,GRY,64); tag(c,m('burst'),1590,180,'BURSTS',t,w('d4','burst')-.05,1e9,WHT,RED,64); big(c,'STROKE',960,850,170,RED,t,w('d4','stroke')-.08)
    if n=='kidney': tag(c,m('cortex'),1500,190,'Kidney',t,B[n]+.2,1e9,WHT,RED,50)
    if n=='glom': tag(c,m('tuft'),1500,190,'One tiny filter',t,B[n]+.1,1e9,WHT,YEL,50); big(c,'SCARRING',420,200,104,RED,t,B[n]+.75)
    if n=='fundus': tag(c,m('art'),420,150,'Arteries narrow',t,B[n]+.5,1e9,WHT,YEL,44); tag(c,m('bleed'),560,800,'Tiny bleeds',t,B[n]+1.5,1e9,WHT,RED,44); big(c,'NO WARNING YET',1400,160,86,YEL,t,w('d6','before')-.05)
    if n=='body2': big(c,'NO PAIN',430,200,110,WHT,t,w('d7','hurts')-.15); big(c,'THE SILENT KILLER',960,860,150,RED,t,w('d7','silent')-.08)
    if n=='l1': big(c,'YOU CAN MOVE IT',1430,135,92,GRN,t,w('l1','move')-.1)
    if n=='salt': big(c,'SALT',430,260,190,WHT,t,w('l2','salt')-.05)
    if n=='fluid':
        g=EV['fluid']; v=sm(u,g['more'],g['press']+.6); key(c,[('Salt',(.96,.94,.86)),('Extra water',BLU)],t,B[n]+.2); big(c,'HOLDS EXTRA WATER',700,150,92,BLU,t,w('l2','extra')-.1,w('l2','more',0)-.05); big(c,'MORE FLUID',560,150,100,BLU,t,w('l2','More fluid') if False else w('l2','fluid')-.35,w('l2','means')-.1); big(c,'= MORE PRESSURE',700,150,104,RED,t,w('l2','means')-.05); gauge2(c,t,118+34*v,'PRESSURE',1700,250)
    if n=='sodium':
        big(c,'2,300 mg',480,220,150,YEL,t,w('l3','2,300')-.05,w('l3','Ideally')-.1); big(c,'sodium a day, at most',480,300,54,WHT,t,w('l3','sodium')-.1,w('l3','Ideally')-.1,ol=10); big(c,'about 1 teaspoon of salt',480,380,54,GRN,t,w('l3','sodium')+.45,w('l3','Ideally')-.1,ol=10)
        big(c,'1,500 mg',480,220,150,GRN,t,w('l3','1,500')-.35); big(c,'IDEAL',480,300,64,WHT,t,w('l3','Ideally')-.05); big(c,'about 2/3 teaspoon of salt',480,380,54,YEL,t,w('l3','1,500')+.15,ol=10)
    if n=='trap':
        big(c,"IT'S NOT THIS",390,220,92,WHT,t,w('l4',"isn't")-.1,w('l4',"It's")-.1); q=w('l4',"isn't")
        p=m('shaker')
        big(c,'70%+ OF YOUR SODIUM',960,130,100,RED,t,w('l4','already')-.05); big(c,'is already inside these foods',960,200,50,WHT,t,w('l4','inside')-.05,ol=10); txt(c,'Source: FDA',W-40,60,27,(.85,.88,.93),sm(t,w('l4','inside'),w('l4','inside')+.3),'r',5,'Bold')
    if n=='veg':
        L=[('vegetables','VEGETABLES',GRN),('fruit','FRUIT',RED),('beans','BEANS',ORG),('nuts','NUTS',YEL),('whole','WHOLE GRAINS',WHT)]; j=max([i for i,q in enumerate(L) if t>=w('l5',q[0])-.1] or [-1])
        big(c,'FILL UP ON',960,120,64,WHT,t,st['l5']+.05); 
        if j>=0: big(c,L[j][1],960,240,130,L[j][2],t,w('l5',L[j][0])-.1)
    if n=='walk':
        big(c,'150 MIN A WEEK',1440,150,100,YEL,t,w('l6','150')-.05); q=w('l6','22')-.1
        for j_,dy in enumerate('MTWTFSS'):
            z=w('l6','week')+j_*.09
            if t>z:
                with at(c,1092+j_*116,262,back((t-z)/.25)): c.arc(0,0,48,0,7); c.set_source_rgba(*(GRN if t>q+j_*.10 else INK),.95 if t>q+j_*.10 else .8); c.fill(); txt(c,'22' if t>q+j_*.10 else dy,0,17,46)
        big(c,'= 22 MIN A DAY',1440,410,92,GRN,t,q)
    if n=='trio':
        a_,b_,c_=(B[n]+EV['trio'][q] for q in 'abc')
        if t<b_-.1: big(c,'LOSE JUST 5%',470,220,112,GRN,t,w('l7','just')-.1); big(c,'200 lb = only 10 lb',470,310,58,WHT,t,w('l7','5%')+.15,ol=10)
        elif t<c_-.1: big(c,'ALCOHOL',430,200,120,RED,t,w('l7','Alcohol')-.05); q=w('l7','up')-.2; arrow(c,430,560,250*back((t-q)/.3)+1,-math.pi/2,RED,1,56) if t>q else None; big(c,'LESS IS BETTER',1440,200,84,YEL,t,w('l7','less')-.05); big(c,'NONE IS BEST',1440,300,84,GRN,t,w('l7','none')-.05)
        else: big(c,'PROTECT YOUR SLEEP',620,170,96,BLU,t,w('l7','protect')-.05)
    if n=='pills': big(c,'NEEDING MEDICINE',470,190,84,WHT,t,w('l8','medicine')-.4); big(c,'IS NOT FAILURE',470,295,96,GRN,t,w('l8','not a') if False else w('l8','failure')-.35)
    if n=='relax': big(c,'RELAXES THE WALL',960,170,100,GRN,t,w('l9','relax')-.05); a_,b_=m('lt2'),m('lb2')
    if n=='kidney2': p,q=m('pelvis'),m('ureter'); tag(c,(p[0]+(q[0]-p[0])*.6,p[1]+(q[1]-p[1])*.6) if p and q else None,470,790,'Extra salt and water leave',t,B[n]+.7,1e9,WHT,BLU,44); big(c,'KIDNEYS LET GO',500,170,92,BLU,t,w('l9','kidneys')-.05)
    if n=='l10':
        big(c,'NORMAL',400,260,120,GRN,t,w('l10','normal')-.1,B[n]+2.95); big(c,'ON MEDICINE',400,362,70,WHT,t,w('l10','medicine')-.1,B[n]+2.95)
        big(c,"IT'S WORKING",1440,130,104,GRN,t,w('l10','working')-.15,w('l10','So')-.1); big(c,'NOT CURED',1440,232,92,ORG,t,w('l10','cured')-.3,w('l10','So')-.1); [big(c,z_,1440,y_,96,RED,t,w('l10',"don't")-.05) for z_,y_ in(("DON'T STOP IT",125),('ON YOUR OWN',225))]
    if n=='e1':
        big(c,'THE EMERGENCY READING',960,120,76,WHT,t,st['e1']+.1,st['e2']); q=st['e2']
        big(c,'OVER 180',390,250,116,RED,t,w('e2','180')-.35); big(c,'top number',390,310,46,WHT,t,w('e2','180')-.1,ol=9); big(c,'OR',390,420,80,YEL,t,w('e2','or')-.05); big(c,'OVER 120',390,560,116,RED,t,w('e2','120')-.35); big(c,'bottom number',390,620,46,WHT,t,w('e2','120')-.1,ol=9)
    if n=='e3':
        q=st['e3']; f=sm(t,q+.35,B[n]+d); s=max(0,60-int(60*f)); clockface(c,360,330,210,1-f,f'0:{s:02d}' if s<60 else '1:00',YEL,sm(u,0,.2),'WAIT'); big(c,'CHECK AGAIN',360,650,80,WHT,t,w('e3','check')-.05)
    if n=='e4':
        SY=[('Chest pain','chest','chest'),('Shortness of breath','shortness','lungR'),('Back pain','back','back'),('Numbness or weakness','numbness','forearmR'),('Change in vision','change','eyes'),('Trouble speaking','trouble','mouth')]; Q=w('e4','call')-.1; a=1-sm(t,Q-.05,Q+.1)
        big(c,'STILL THAT HIGH + ANY OF THESE',1420,90,46,YEL,t,w('e4','still'),Q,ol=9); cur=None
        for j_,(s,wd,p) in enumerate(SY):
            z=w('e4',wd)-.1
            if t>z:
                e=back((t-z)/.25)
                with at(c,1420,170+j_*96,e): rr(c,-330,-38,660,78,20); c.set_source_rgba(*(RED if t<z+1.1 else INK),.88*a); c.fill(); tick(c,-286,1,24,a,False); txt(c,s,-246,17,46,WHT,a,'l',0,'Bold')
                cur=p
        if cur and a>0: 
            _p=m(cur); _p=(_p[0],_p[1]+dict(eyes=43,mouth=30).get(cur,0)); ring(c,_p,dict(chest=84,lungR=70,back=90,forearmR=66,eyes=62,mouth=42)[cur],t,RED,a); ring(c,m('lungL'),70,t,RED,a) if cur=='lungR' else None
        if t>Q: f=.5+.5*math.sin(t*16); c.rectangle(0,0,W,H); c.set_source_rgba(.75,.02,.02,.20+.14*f); c.fill(); big(c,'CALL 911',960,520,330,WHT,t,Q,ol=30)
    if n=='e5':
        big(c,"DON'T WAIT",1400,220,130,RED,t,st['e5']-.02,st['e6']-.05); big(c,'NO SYMPTOMS?',1430,170,80,WHT,t,st['e6']); big(c,'CONTACT YOUR DOCTOR',1430,272,72,GRN,t,w('e6','Contact')-.05); big(c,'RIGHT AWAY',1430,355,70,GRN,t,w('e6','right')-.05); big(c,'NO EXTRA PILLS',1430,480,80,ORG,t,w('e6','extra')-.1)
    if n=='z1':
        big(c,"TONIGHT'S CHALLENGE",1430,120,70,YEL,t,w('z1','challenge')-.1)
        for j_,(s,wd) in enumerate((('Back supported','Back'),('Feet flat','Feet'),('Arm on a table','Arm'),('5 quiet minutes','5'),('Then check','Then'))):
            z=w('z1',wd)-.05
            if t>z:
                with at(c,1400,225+j_*104,back((t-z)/.25)): rr(c,-290,-42,580,86,22); c.set_source_rgba(*INK,.88); c.fill(); tick(c,-240,1,28); txt(c,s,-196,19,50,WHT,1,'l',0,'Bold')
    if n=='z2':
        big(c,'HOW MANY WERE YOU MAKING?',480,110,52,YEL,t,st['z2']+.1)
        for j_,s in enumerate(NAMES):
            z=st['z2']+.25+j_*.20
            if t>z:
                with at(c,390,212+j_*94,back((t-z)/.25)): rr(c,-330,-38,660,78,20); c.set_source_rgba(*INK,.88); c.fill(); c.arc(-286,1,25,0,7); c.set_source_rgba(*RED,1); c.fill(); txt(c,str(j_+1),-286,13,32,WHT,1,'c',0,'Bold'); txt(c,s,-246,17,44,WHT,1,'l',0,'Bold')
        q=w('z2','comments')-.1
        if t>q:
            with at(c,1560,300,back((t-q)/.3)): rr(c,-210,-110,420,200,36); c.set_source_rgba(1,1,1,.96); c.fill(); c.move_to(-90,86); c.line_to(-130,160); c.line_to(-20,86); c.close_path(); c.fill(); txt(c,'Comment',0,-26,54,INK); txt(c,'0 to 6',0,54,66,RED)
    if n=='z3':
        big(c,'SEND THIS TO',390,190,78,WHT,t,st['z3']-.02); big(c,'"I FEEL FINE"',390,310,92,YEL,t,w('z3','feel')-.35); q=end('z3')-.1
        if t>q-.5:
            with at(c,390,470,back((t-q+.5)/.3)): rr(c,-220,-56,440,112,56); c.set_source_rgba(.92,.10,.10,1); c.fill(); txt(c,'SUBSCRIBE',0,20,58)
            txt(c,'Education only, not medical advice',350,590,30,WHT,sm(t,q-.3,q),'c',6,'Bold')
def footer(c,n):
    if n in('slab1','slab2','slab3','shut','pulse','burst','osc','thick','heart','brain','kidney','glom','eye','fundus','body','body2','fluid','relax','kidney2'):
        s='Illustration, not to scale'+('. Movement exaggerated' if n in('pulse','burst','osc') else ''); txt(c,s,36,H-24,23,(.84,.88,.93),.75,'l',4,'Bold')
        if n in('body','heart','brain','kidney','kidney2','eye','body2'): txt(c,'3D anatomy: HuBMAP Human Reference Atlas (CC BY 4.0), modified',W-36,H-24,21,(.84,.88,.93),.75,'r',4,'Bold')
def key(c,L,t,t0):
    y=330
    for s,col in L: a=sm(t,t0,t0+.3); font(c,38,'Bold'); ww=tw(c,s)+92; panel(c,60,y-40,ww,66,a,20); c.arc(96,y-7,14,0,7); c.set_source_rgba(*col,a); c.fill(); txt(c,s,124,y+7,38,WHT,a,'l',0,'Bold'); y+=82
def gauge2(c,t,v,s,x,y,r=150):       # round pressure dial in mmHg
    c.arc(x,y,r+22,0,7); c.set_source_rgba(*INK,.86); c.fill(); A=lambda q:math.pi*.75+math.pi*1.5*q/200; c.set_line_width(16)
    for a,b,col in((0,120,GRN),(120,140,YEL),(140,200,RED)): c.arc(x,y,r-6,A(a),A(b)); c.set_source_rgba(*col,.9); c.stroke()
    v+=1.2*math.sin(t*17); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1,1,1,1); c.move_to(x,y); c.line_to(x+(r-34)*math.cos(A(v)),y+(r-34)*math.sin(A(v))); c.stroke(); c.arc(x,y,13,0,7); c.fill(); txt(c,s,x,y+r-6,26,WHT,1,'c',6,'Bold'); 
ZN=[('NORMAL',GRN,'n2',(0,120),(0,80),'below 120','and','below 80'),('ELEVATED',YEL,'n3',(120,130),(0,80),'120 to 129','and','below 80'),('STAGE 1',ORG,'n4',(130,140),(80,90),'130 to 139','or','80 to 89'),('STAGE 2',RED,'n5',(140,180),(90,120),'140 or higher','or','90 or higher')]
def gauge(c,t):
    c.rectangle(0,0,W,H); c.set_source_rgba(.012,.03,.06,.62); c.fill(); j=max([i for i,z in enumerate(ZN) if t>=st[z[2]]-.1] or [0]); last=t>=st['n6']-.05
    X=lambda v,lo,hi:330+(v-lo)/(hi-lo)*1440; S_=(90,180); D_=(50,120)
    for lab,sub,(lo,hi),y,kk in(('TOP','systolic',S_,560,3),('BOTTOM','diastolic',D_,770,4)):
        txt(c,lab,300,y+34,52,WHT,1,'r'); txt(c,sub,300,y+72,30,GRY,1,'r',0,'Bold')
        for i,z in enumerate(ZN):
            a,b=max(lo,z[kk][0]),min(hi,z[kk][1])
            if kk==4 and i==1: continue
            on=(i==j) or (kk==4 and i==0 and j==1); al=1 if (last or on) else (.42 if i<j else .15); e=sm(t,st[z[2]]-.1,st[z[2]]+.35) if i<=j else 1
            h=74+(14 if on and not last else 0)*max(0,math.sin(t*5))*.6; c.rectangle(X(a,lo,hi)+3,y-(h-74)/2,(X(b,lo,hi)-X(a,lo,hi)-6)*(e if i==j else 1),h); c.set_source_rgba(*z[1],al); c.fill()
        for v in((120,130,140) if kk==3 else (80,90)): txt(c,str(v),X(v,lo,hi),y+122,40,WHT,.95,'c',6,'Bold')
    if not last:
        z=ZN[j]; q=st[z[2]]-.1; big(c,z[0],960,220,190,z[1],t,q); 
        ks=dict(n2=('120','80'),n3=('120','under'),n4=('130','80'),n5=('140','90'))[z[2]]; big(c,z[5],610,350,76,WHT,t,w(z[2],ks[0])-.1); big(c,z[6].upper(),960,348,60,z[1],t,w(z[2],ks[1])-.45); big(c,z[7],1310,350,76,WHT,t,w(z[2],ks[1])-.1)
        lo=[(100,72),(124,74),(134,84),(152,97)]; tv=lo[j]; pv=lo[max(0,j-1)]; k=sm(t,q+.1,q+.9); a,b=pv[0]+(tv[0]-pv[0])*k,pv[1]+(tv[1]-pv[1])*k; pins=[(a,S_,560),(b,D_,770)]
    else:
        k=sm(t,st['n6']+.1,st['n6']+.9); a,b=152+(126-152)*k,97+(86-97)*k; pins=[(a,S_,560),(b,D_,770)]; big(c,'126 / 86',960,190,150,WHT,t,st['n6']+.1); big(c,'elevated',760,280,56,YEL,t,w('n6','disagree')-.3,ol=10); big(c,'stage 1',1130,280,56,ORG,t,w('n6','disagree')-.1,ol=10); q=w('n6','higher')-.05; big(c,'HIGHER ONE COUNTS: STAGE 1',960,420,96,ORG,t,q)
        if t>q: y=770; c.set_line_width(9); c.set_source_rgba(1,1,1,.6+.4*math.sin(t*9)); c.rectangle(X(80,*D_)-2,y-8,X(90,*D_)-X(80,*D_)+4,90); c.stroke()
    for v,(lo,hi),y in pins: x=X(v,lo,hi); bob=5*math.sin(t*4); c.move_to(x,y+4+bob*0); c.line_to(x-26,y-38+bob); c.line_to(x+26,y-38+bob); c.close_path(); c.set_source_rgba(1,1,1,1); c.fill_preserve(); c.set_source_rgba(0,0,0,.6); c.set_line_width(4); c.stroke()
    txt(c,'2025 AHA/ACC guideline',W-40,H-24,24,(.84,.88,.93),.85,'r',4,'Bold')
# ---------------------------------------------------------------- punch-in zooms on key words so nothing ever sits still
PZ=[(w('h2',"don't"),.07),(w('h3','five'),.06),(w('h8','call'),.08),(w('w3','Systolic'),.05),(w('w4','Diastolic'),.05),(w('c2','pinched'),.06),(w('c4','bursts'),.07),(w('d2','thicker'),.05),(w('d3','thick'),.06),(w('d3','weaken'),.05),(w('d4','clog'),.06),(w('d4','burst'),.07),(w('d4','stroke'),.05),(w('d7','silent'),.08),(w('f7','false'),.07),(w('f9','134'),.06),(w('n7',"don't"),.06),(w('l2','pressure'),.06),(w('l4','trap'),.07),(w('l7','up'),.05),(w('l10',"don't"),.06),(w('e2','180'),.07),(w('e2','120'),.07),(w('e4','call'),.10),(w('e5','wait'),.06),(w('z2','six'),.05),(w('z3','feel'),.06)]+[(q+.05,.06) for q in FT]
CUT=sorted([s['start'] for s in SH[1:]]+[B['f2']+6.75]); SECT=[B[n] for n in('w1','f0','n1','body','l1','e1','z1')]
def cam2(t):
    z=1+sum(a*math.exp(-((t-q)/.42))*min(1,(t-q)/.05) for q,a in PZ if 0<=t-q<2.2); b=0
    for q in CUT:
        d=t-q; s=q in SECT; r=.17 if s else .10
        if 0<=d<r: x=1-d/r; z+=(.20 if s else .07)*x*x; b=max(b,(26 if s else 9)*x*x)
        if -.10<d<0: x=1+d/.10; z+=(.16 if s else .03)*x*x; b=max(b,(22 if s else 4)*x*x)
    d=t-B['l10']; z+=.09*min(max(d,0)/2.7,1)*(1-sm(d,2.7,3.7))
    return z,b
def frame(i):
    t=i/FPS; s=shot(t); n=s['name']; k=round((t-s['start'])*FPS); im=pic(n,k); z,b=cam2(t); A=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(A,(0,0),1.6); A=np.clip(A.astype(np.float32)*1.45-g.astype(np.float32)*.45,0,255)
    if n=='gauge': A=cv2.GaussianBlur(A,(0,0),9)
    if s['kind']=='P': r=reading(n,t); A=mapscreen(A,n,k,screen(r[0],r[1],72 if n!='e1' else 96,r[2],t))
    A=np.clip(A*VIG,0,255).astype(np.uint8); surf=np.zeros((H,W,4),np.uint8); surf[...,:3]=A[...,::-1]; cs=cairo.ImageSurface.create_for_data(surf,cairo.FORMAT_RGB24,W,H); c=cairo.Context(cs)
    if n not in('f6',) or True: overlay(c,n,t,k,t-s['start'])
    cs.flush(); A=surf[...,2::-1]
    if z>1.001: ww,h=W/z,H/z; M=np.float32([[z,0,W/2*(1-z)],[0,z,H*.47*(1-z)]]); A=cv2.warpAffine(A,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if b>.6: A=cv2.GaussianBlur(A,(0,0),b*.5)
    surf=np.zeros((H,W,4),np.uint8); surf[...,:3]=A[...,::-1]; cs=cairo.ImageSurface.create_for_data(surf,cairo.FORMAT_RGB24,W,H); c=cairo.Context(cs); footer(c,n); captions(c,t); a=t/T; c.rectangle(0,H-7,W*a,7); c.set_source_rgba(*YEL,.9); c.fill(); cs.flush(); return surf
if __name__=='__main__':
    if sys.argv[1]=='still':
        L=sys.argv[3:]; N=len(L); cw=800; ch=450; cols=3 if N>4 else 2; g=np.zeros((ch*math.ceil(N/cols),cw*cols,3),np.uint8)
        for j,q in enumerate(L): n,u=q.split(':'); g[j//cols*ch:(j//cols+1)*ch,j%cols*cw:(j%cols+1)*cw]=cv2.resize(frame(round((B[n]+float(u))*FPS))[...,:3],(cw,ch),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2],g)
    if sys.argv[1]=='seg':
        k,n=int(sys.argv[2]),int(sys.argv[3]); a,b=NF*k//n,NF*(k+1)//n; a,b=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (a,b); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-threads','1','-pix_fmt','yuv420p',(f'seg/t{k:02d}.mp4' if len(sys.argv)>5 else f'seg/{k:02d}.mp4')],stdin=subprocess.PIPE)
        for i in range(a,b): ff.stdin.write(frame(i).tobytes())
        ff.stdin.close(); ff.wait(); print('seg',k,a,b)
