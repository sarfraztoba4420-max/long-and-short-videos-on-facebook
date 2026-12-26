# shared drawing kit for the four Shorts: frames, in-betweens, cuts, captions, cards, icons
import json,sys,os,math,subprocess,glob,numpy as np,cairo,cv2
W2='/tmp/claude-0/s/403302907423/scratchpad/wk3/'; os.chdir(W2); sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/bp'); import flow
cv2.setNumThreads(1); VID=sys.argv[1]; FPS=24; W,H=1080,1920
ALL=json.load(open('timeline.json')); SH=[(s['name'],s['t0'],s['dur']) for s in ALL['shots'] if s['video']==VID]; S=dict(enumerate(ALL['starts'][VID])); EVS=ALL['ev']; T=ALL['total'][VID]; NF=round(T*FPS); I=json.load(open(f'{VID}/info.json')); B={n:t for n,t,_ in SH}; DU={n:d for n,_,d in SH}
def w(l,k,j=0):      # time of the j-th word in line l that contains k
    return S[l]+[a for x,a,b in I[l]['words'] if k.lower() in x.lower()][j]
YEL=(1,.82,.12); WHT=(1,1,1); RED=(1,.27,.22); BLU=(.36,.72,1); GRN=(.35,.95,.50); ORG=(1,.62,.20); LIM=(.72,1,.16); PNK=(1,.45,.72); VIO=(.72,.52,1); CYA=(.40,.92,1); GRY=(.62,.68,.76)
sm=lambda x,a=0,b=1:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def back(u): u=min(1,max(0,u)); return 1+2.2*(u-1)**3+1.2*(u-1)**2
def vis(t,a,b,fi=.18,fo=.18): return sm(t,a,a+fi)*(1-sm(t,b-fo,b))
lerp=lambda a,b,u:a+(b-a)*u
# ---- rendered frames; a frame that was not rendered is built from its two neighbours
have={n:sorted(int(os.path.basename(p)[:4]) for p in glob.glob(f'f/{n}/[0-9]*.png')) for n,_,_ in SH}; HS={n:set(v) for n,v in have.items()}; META={}
for n,_,_ in SH:
    try: META[n]=json.load(open(f'f/{n}/meta.json'))
    except Exception: META[n]=[]
_c={}; _o=[]
def load(n,g):
    k=(n,g)
    if k not in _c:
        _c[k]=cv2.cvtColor(cv2.imread(f'f/{n}/{g:04d}.png'),cv2.COLOR_BGR2RGB); _o.append(k)
        if len(_o)>4: _c.pop(_o.pop(0),None)
    return _c[k]
def raw(n,f):
    h=have[n]
    if not h:      # not rendered yet: nearest small test picture, only for checking the layout
        P_=sorted(glob.glob(f'pv/{n}/[0-9]*.png'),key=lambda p:abs(int(os.path.basename(p)[:4])-f))
        return cv2.resize(cv2.cvtColor(cv2.imread(P_[0]),cv2.COLOR_BGR2RGB),(576,1024)) if P_ else np.full((1024,576,3),(22,30,44),np.uint8)
    if f in HS[n]: return load(n,f)
    a=max([x for x in h if x<=f] or [h[0]]); b=min([x for x in h if x>=f] or [h[-1]])
    if a==b or b-a>6: return load(n,a if f-a<=b-f or a==b else b)
    A=load(n,a); return flow.mid(A,load(n,b),(f-a)/(b-a))
def at(n,key,t):      # screen position of a named 3D point
    m=META.get(n)
    if not m: return (W/2,H*.45)
    q=min(len(m)-1,max(0,t*FPS)); i=int(q); j=min(len(m)-1,i+1); u=q-i; a,b=m[i][key],m[j][key]; return ((a[0]*(1-u)+b[0]*u)*W,(a[1]*(1-u)+b[1]*u)*H)
def shot(t): return next(s for s in reversed(SH) if t>=s[1]-1e-6)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.34*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.7)-.12,0,1)); SHADE=(1-.34*np.clip(1-yy/520,0,1)-.42*np.clip((yy-1500)/420,0,1)); MASK=cv2.merge([(VIG*SHADE).astype(np.float32)]*3)
XF=5
def warp(im,z,dx=0,dy=0,cx=.5,cy=.5): k=W/im.shape[1]*z; M=np.float32([[k,0,W/2-k*im.shape[1]*cx+dx-(W/2-W*cx)],[0,k,H/2-k*im.shape[0]*cy+dy-(H/2-H*cy)]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def cutfx(im,kind,q,side,z,cx,cy):      # q 0..1 strength; side -1 leaving, +1 arriving
    if kind=='whipL' or kind=='whipR':
        s=(1 if kind=='whipL' else -1)*side; im=warp(im,z*1.06,dx=s*q*q*520,cx=cx,cy=cy); L=int(1+300*q); return cv2.blur(im,(L,1),borderType=cv2.BORDER_REFLECT_101)
    if kind=='whipU': im=warp(im,z*1.06,dy=side*q*q*620,cx=cx,cy=cy); L=int(1+320*q); return cv2.blur(im,(1,L),borderType=cv2.BORDER_REFLECT_101)
    if kind=='cut': return warp(im,z,cx=cx,cy=cy)
    b=(.55 if side<0 else .45)*q*q; n=5; acc=np.zeros((H,W,3),np.float32)
    for i in range(n): acc+=warp(im,z*(1+b*(1-.45*i/n)),cx=cx,cy=cy)
    return np.clip(acc/n,0,255).astype(np.uint8)
def picture(i,TR,PUNCH,FLASH,POST=None):
    t=i/FPS; n,t0,d=shot(t); m=round(d*FPS); k=min(m-1,round((t-t0)*FPS)); tt=t-t0; im=raw(n,k); z=1.0;cx=cy=.5
    for a,amt,hold,px,py in PUNCH:
        if a-.02<=t<a+hold+.5: e=sm(t,a-.02,a+.13)*(1-sm(t,a+hold,a+hold+.45)); z*=1+amt*e; cx,cy=lerp(.5,px,e),lerp(.5,py,e)
    left=(m-k); ix=[q[0] for q in SH].index(n); nxt=SH[ix+1][0] if ix+1<len(SH) else None; out=None
    if nxt and left<=XF: q=1-(left-1)/XF; out=cutfx(im,TR.get(nxt,'zoom'),q*.95,-1,z,cx,cy)
    elif k<XF and i>=XF: q=1-k/XF; out=cutfx(im,TR.get(n,'zoom'),q*.95,1,z,cx,cy)
    if out is None: out=warp(im,z,cx=cx,cy=cy)
    if POST: out=POST(out,n,tt,t)
    a=cv2.multiply(out.astype(np.float32),MASK)
    for ta,ln,col,amt in FLASH:
        if ta<=t<ta+ln: f=amt*(1-(t-ta)/ln)**1.5; a=a*(1-f)+np.array(col,np.float32)*f
    return np.clip(a,0,255).astype(np.uint8),n,tt,d
# ---- type
def font(c,s,wt='Black'): c.select_font_face(f'Inter Display {wt}' if wt in('Black','ExtraBold') else 'Inter',0,1); c.set_font_size(s)
def tw(c,s): return c.text_extents(s).x_advance
def txt(c,s,x,y,sz,col=WHT,al=1,anchor='c',ol=0,wt='Black',mw=None):
    font(c,sz,wt); L=tw(c,s)
    if mw and L>mw: sz*=mw/L; font(c,sz,wt); L=tw(c,s)
    x-=L/2 if anchor=='c' else L if anchor=='r' else 0
    if al<=.003: return L
    c.move_to(x,y); c.text_path(s)
    if ol: c.set_source_rgba(0,0,0,.92*al); c.set_line_width(ol); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col,al); c.fill(); return L
def pop(c,s,x,y,sz,col,a,ta,al=1,anchor='c',ol=14,wt='Black',mw=None,dur=.18,beat=None):      # text that pops in at time a
    q=(ta-a)/dur
    if q<=0 or al<=0: return
    k=.55+.45*back(q)+(.10*max(0,1-abs(ta-beat-.06)/.14) if beat else 0); c.save(); c.translate(x,y-sz*.36); c.scale(k,k); txt(c,s,0,sz*.36,sz,col,min(1,q*2)*al,anchor,ol,wt,mw); c.restore()
def rr(c,x,y,ww,h,r): r=min(r,ww/2,h/2); c.new_path(); c.arc(x+ww-r,y+r,r,-math.pi/2,0); c.arc(x+ww-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def card(c,x,y,ww,h,a,r=30,col=(.02,.04,.09),al=.80,edge=.16): rr(c,x,y,ww,h,r); c.set_source_rgba(*col,al*a); c.fill_preserve(); c.set_source_rgba(1,1,1,edge*a); c.set_line_width(2.5); c.stroke()
# ---- captions: groups of 2-3 words, the spoken word pops
def groups(l,skip=0):
    g=[];cur=[]
    for x,a,b in I[l]['words'][skip:]:
        cur.append((x.replace('*',''),x.startswith('*'),S[l]+a,S[l]+b)); L=len(' '.join(q[0] for q in cur))
        if x.rstrip('*')[-1] in '.?,' or len(cur)==3 or L>15: g.append(cur);cur=[]
    if cur: g.append(cur)
    if len(g)>1 and len(g[-1])==1 and len(g[-2])<3 and g[-2][-1][0][-1] not in '.?,': g[-2]+=g.pop()
    return g
def capgroups(skip0,hide=()):
    G=[]
    for l in S:
        if l in hide: continue
        g=groups(l,skip0 if l==0 else 0); nxt=S.get(l+1,T)
        for k,q in enumerate(g): G.append((q,q[0][2]-.04,(g[k+1][0][2]-.04) if k+1<len(g) else min(nxt-.04,q[-1][3]+.45)))
    return G
def captions(c,t,GR,y=1290):
    for q,a,b in GR:
        if a<=t<b:
            sz=92; font(c,sz); sp=32; L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            if L>900: sz*=900/L; font(c,sz); L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            k=.82+.18*back((t-a)/.16); c.save(); c.translate(W/2,y); c.scale(k,k); x0=-L/2
            for x,hot,wa,wb in q:
                font(c,sz); wl=tw(c,x); on=t>=wa-.03; z=1+.06*max(0,1-abs(t-wa-.05)/.14) if on else 1; c.save(); c.translate(x0+wl/2,0); c.scale(z,z); txt(c,x,0,0,sz,YEL if hot and on else WHT,1 if on else .55,'c',15); c.restore(); x0+=wl+sp
            c.restore(); return
# ---- labels
def pointer(c,x,y,lx,ly,s,a,col=WHT,dot=None,sz=42):
    if a<=0: return
    e=sm(a); font(c,sz,'Bold'); L=tw(c,s)+(44 if dot else 0); lx=min(W-40-L/2-24,max(40+L/2+24,lx)); bx=lx-L/2-24; ex=min(max(x,bx+20),bx+L+28); ey=ly+22 if y>ly else ly-54
    c.set_line_cap(1); c.set_line_width(6); c.set_source_rgba(0,0,0,.5*e); c.move_to(ex,ey+2); c.line_to(ex+(x-ex)*e,ey+(y-ey)*e+2); c.stroke(); c.set_line_width(5); c.set_source_rgba(1,1,1,.95*e); c.move_to(ex,ey); c.line_to(ex+(x-ex)*e,ey+(y-ey)*e); c.stroke()
    c.arc(x,y,11*e,0,7); c.set_source_rgba(1,1,1,e); c.fill(); rr(c,bx,ly-54,L+48,76,20); c.set_source_rgba(.02,.04,.09,.84*e); c.fill_preserve(); c.set_source_rgba(1,1,1,.22*e); c.set_line_width(2.5); c.stroke(); tx=lx-L/2
    if dot: c.arc(tx+13,ly-16,14,0,7); c.set_source_rgba(*dot,e); c.fill_preserve(); c.set_source_rgba(1,1,1,.8*e); c.set_line_width(2.5); c.stroke(); tx+=44
    txt(c,s,tx,ly,sz,col,e,'l',0,'Bold')
def chip(c,x,y,s,a,dot=None,arrow_=0,col=WHT,sz=42,bg=(.02,.04,.09),al=1):
    if a<=0 or al<=0: return
    e=back(a); q=sm(a,0,.5)*al; font(c,sz,'Bold'); ex=(44 if dot else 0)+(46 if arrow_ else 0); L=tw(c,s)+ex+52; c.save(); c.translate(x,y); c.scale(max(.01,e),max(.01,e)); rr(c,-L/2,-sz*.95,L,sz*1.9,sz*.95); c.set_source_rgba(*bg,.86*q); c.fill_preserve(); c.set_source_rgba(1,1,1,.22*q); c.set_line_width(2.5); c.stroke(); tx=-L/2+26
    if dot: c.arc(tx+14,0,15,0,7); c.set_source_rgba(*dot,q); c.fill_preserve(); c.set_source_rgba(1,1,1,.85*q); c.set_line_width(2.5); c.stroke(); tx+=44
    tx+=txt(c,s,tx,sz*.35,sz,col,q,'l',0,'Bold')
    if arrow_: arrow(c,tx+30,0,-90 if arrow_>0 else 90,sz*1.05,RED if arrow_>0 else BLU,q)
    c.restore()
def arrow(c,x,y,ang,ln,col,a=1,wd=None,ol=6):      # solid arrow, centre x,y, pointing along ang degrees (0 = right, 90 = down)
    wd=wd or ln*.42; c.save(); c.translate(x,y); c.rotate(math.radians(ang)); h=ln/2; c.new_path(); c.move_to(h,0); c.line_to(h-wd*1.0,-wd); c.line_to(h-wd*1.0,-wd*.42); c.line_to(-h,-wd*.42); c.line_to(-h,wd*.42); c.line_to(h-wd*1.0,wd*.42); c.line_to(h-wd*1.0,wd); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0,0,0,.75*a); c.set_line_width(ol*2); c.stroke_preserve(); c.set_source_rgba(*col,a); c.fill(); c.restore()
# ---- icons
def heart(c,x,y,s,col=RED,a=1,ol=8):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(0,.42); c.curve_to(-.62,-.02,-.52,-.50,-.22,-.50); c.curve_to(-.08,-.50,0,-.38,0,-.28); c.curve_to(0,-.38,.08,-.50,.22,-.50); c.curve_to(.52,-.50,.62,-.02,0,.42); c.close_path(); c.restore(); c.set_source_rgba(0,0,0,.8*a); c.set_line_width(ol*2); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgba(*col,a); c.fill()
def moon(c,x,y,r,col=YEL,a=1): c.new_path(); c.arc(x,y,r,math.radians(49.4),math.radians(310.6)); c.arc_negative(x+r*.62,y,r*.76,math.radians(272.3),math.radians(87.7)); c.close_path(); c.set_source_rgba(*col,a); c.fill()
def tick(c,x,y,s,col=GRN,a=1,lw=.2): c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(x-s*.45,y+s*.02); c.line_to(x-s*.10,y+s*.36); c.line_to(x+s*.48,y-s*.36); c.set_line_width(s*lw); c.set_source_rgba(*col,a); c.stroke()
def cross(c,x,y,s,col=RED,a=1): c.set_line_cap(1); c.new_path(); c.move_to(x-s*.36,y-s*.36); c.line_to(x+s*.36,y+s*.36); c.move_to(x+s*.36,y-s*.36); c.line_to(x-s*.36,y+s*.36); c.set_line_width(s*.2); c.set_source_rgba(*col,a); c.stroke()
def plane(c,x,y,s,a=1,rot=-12,col=WHT):      # side view of an airliner
    c.save(); c.translate(x,y); c.rotate(math.radians(rot)); c.scale(s,s); c.set_source_rgba(*col,a); c.new_path(); c.move_to(.5,0); c.curve_to(.46,-.07,.36,-.09,.26,-.09); c.line_to(-.40,-.09); c.line_to(-.52,-.27); c.line_to(-.42,-.27); c.line_to(-.24,-.09); c.line_to(-.5,.03); c.curve_to(-.40,.09,-.2,.09,.26,.09); c.curve_to(.38,.09,.48,.06,.5,0); c.close_path(); c.fill(); c.new_path(); c.move_to(.12,.02); c.line_to(-.18,.34); c.line_to(-.29,.34); c.line_to(-.10,.02); c.close_path(); c.fill(); c.restore()
def dial(c,x,y,r,hour,minute,a=1,rim=WHT,sector=None):      # clock face
    c.arc(x,y,r,0,7); c.set_source_rgba(.03,.05,.11,.88*a); c.fill()
    if sector: c.move_to(x,y); c.arc(x,y,r*.92,math.radians(sector[0]*30-90),math.radians(sector[1]*30-90)); c.close_path(); c.set_source_rgba(*sector[2],.45*a); c.fill()
    c.arc(x,y,r,0,7); c.set_source_rgba(*rim,a); c.set_line_width(r*.075); c.stroke()
    for k in range(12): q=math.radians(k*30); c.move_to(x+r*.80*math.sin(q),y-r*.80*math.cos(q)); c.line_to(x+r*.90*math.sin(q),y-r*.90*math.cos(q)); c.set_line_width(r*(.07 if k%3==0 else .035)); c.set_source_rgba(1,1,1,.9*a); c.stroke()
    for v,l,lw in(((hour+minute/60)/12,.50,.10),(minute/60,.72,.065)): q=2*math.pi*v; c.set_line_cap(1); c.move_to(x,y); c.line_to(x+r*l*math.sin(q),y-r*l*math.cos(q)); c.set_line_width(r*lw); c.set_source_rgba(1,1,1,a); c.stroke()
    c.arc(x,y,r*.08,0,7); c.set_source_rgba(*YEL,a); c.fill()
def bubble(c,x,y,ww,h,a,col=WHT): rr(c,x,y,ww,h,34); c.set_source_rgba(*col,a); c.fill(); c.new_path(); c.move_to(x+70,y+h-2); c.line_to(x+62,y+h+44); c.line_to(x+130,y+h-2); c.close_path(); c.fill()
def cube(c,x,y,s,col,a=1):      # sugar cube icon
    q=s*.26; c.set_line_join(1); 
    for P,k in(([(x,y),(x+s,y),(x+s,y+s),(x,y+s)],1.0),([(x,y),(x+q,y-q),(x+s+q,y-q),(x+s,y)],1.12),([(x+s,y),(x+s+q,y-q),(x+s+q,y+s-q),(x+s,y+s)],.72)): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgba(*(min(1,v*k) for v in col),a); c.fill_preserve(); c.set_source_rgba(0,0,0,.35*a); c.set_line_width(2); c.stroke()
def ecgw(p): p%=1; g=lambda m,s,h:h*math.exp(-((p-m)/s)**2); return g(.09,.03,.14)+g(.195,.010,-.16)+g(.22,.013,1)+g(.247,.011,-.28)+g(.50,.05,.26)
def ecg(c,x0,x1,y,amp,phase,t,span=2.2,col=RED,a=1,lw=7):      # phase(t) = beats so far
    c.set_line_join(1); c.new_path(); n=300
    for k in range(n+1): q=t-span*(1-k/n); x=x0+(x1-x0)*k/n; yy_=y-ecgw(phase(q))*amp; c.line_to(x,yy_)
    c.set_source_rgba(0,0,0,.55*a); c.set_line_width(lw*2.2); c.stroke_preserve(); c.set_source_rgba(*col,a); c.set_line_width(lw); c.stroke(); c.arc(x1,y-ecgw(phase(t))*amp,lw*1.8,0,7); c.set_source_rgba(1,1,1,a); c.fill()
def curve(c,f,x0,x1,y0,y1,p,col,a=1,lw=9,fill=0,dash=None,n=90,dot=True):      # f(0..1)->0..1 drawn up to progress p
    if a<=0 or p<=0: return
    c.set_line_join(1); c.set_line_cap(1); m=max(2,int(n*p)); P=[(x0+(x1-x0)*p*k/m,y1-(y1-y0)*f(p*k/m)) for k in range(m+1)]
    if fill: c.new_path(); c.move_to(P[0][0],y1); [c.line_to(*q) for q in P]; c.line_to(P[-1][0],y1); c.close_path(); g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,*col,fill*a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.fill()
    c.new_path(); [c.line_to(*q) for q in P]
    if dash: c.set_dash(dash)
    c.set_line_width(lw); c.set_source_rgba(*col,a); c.stroke(); c.set_dash([])
    if dot: c.arc(*P[-1],lw*1.5,0,7); c.set_source_rgba(1,1,1,a); c.fill()
def bar(c,x,y,ww,h,p,col,a=1,bg=.16): rr(c,x,y,ww,h,h/2); c.set_source_rgba(1,1,1,bg*a); c.fill(); q=max(h,ww*min(1,p)) if p>0 else 0; q and (rr(c,x,y,q,h,h/2),c.set_source_rgba(*col,a),c.fill())
def source(c,s,a=.8,y=1632): txt(c,s,W/2,y,25,(.84,.88,.94),a,'c',5,'Bold',mw=960)
# ---- output
def main(overlay,TR={},PUNCH=(),FLASH=(),skip0=0,capy=None,POST=None,hide=()):
    GR=capgroups(skip0,hide); capy=capy or {}
    def frame(i):
        a,n,tt,d=picture(i,TR,PUNCH,FLASH,POST); b=np.empty((H,W,4),np.uint8); b[...,0],b[...,1],b[...,2],b[...,3]=a[...,2],a[...,1],a[...,0],255
        sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,W,H,W*4); c=cairo.Context(sf); ta=i/FPS; overlay(c,n,tt,d,ta); captions(c,ta,GR,capy.get(n,1290)); sf.flush(); return b
    if sys.argv[2]=='seg':
        k,n=int(sys.argv[3]),int(sys.argv[4]); a,b=NF*k//n,NF*(k+1)//n; os.makedirs('seg',exist_ok=True)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-pix_fmt','yuv420p',f'seg/{VID}{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
    elif sys.argv[2]=='full': cv2.imwrite(sys.argv[3],frame(min(NF-1,round(float(sys.argv[4])*FPS)))[...,:3])
    else:
        o=[cv2.resize(frame(min(NF-1,round(float(s)*FPS)))[...,:3],(360,640),interpolation=cv2.INTER_AREA) for s in sys.argv[3:]]; n=len(o); cols=min(6,n); g=np.zeros((640*((n+cols-1)//cols),360*cols,3),np.uint8)
        for j,q in enumerate(o): g[640*(j//cols):640*(j//cols)+640,360*(j%cols):360*(j%cols)+360]=q
        cv2.imwrite(sys.argv[2],g)
