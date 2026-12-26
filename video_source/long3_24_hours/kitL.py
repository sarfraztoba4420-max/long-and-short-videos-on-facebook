# widescreen editing kit for the long video: clips from three render folders, retiming, cuts, captions, day clock, habit tracker
import json,sys,os,math,subprocess,glob,numpy as np,cairo,cv2
DAY='/tmp/claude-0/s/403302907423/scratchpad/day/'; ROOT='/tmp/claude-0/s/403302907423/scratchpad/'; os.chdir(DAY); sys.path.insert(0,DAY); sys.path.insert(0,ROOT+'bp'); import flow
cv2.setNumThreads(1); FPS=24; W,H=1920,1080; ALL=json.load(open('timelineL.json')); SH=ALL['shots']; S={int(k):v for k,v in ALL['starts'].items()}; T=ALL['total']; NF=round(T*FPS); I=json.load(open('day/info.json')); B={s['name']:s['t0'] for s in SH}; DU={s['name']:s['dur'] for s in SH}
from words import pick
def w(l,k,j=0): return S[l]+pick(I[l]['words'],k,j)
def we(l,k,j=0): return S[l]+pick(I[l]['words'],k,j,True)
K_=open(ROOT+'wk2/kit.py').read(); exec(K_[K_.index('YEL='):K_.index('# ---- rendered frames')]); exec(K_[K_.index('# ---- type'):K_.index('# ---- captions')]); exec(K_[K_.index('# ---- labels'):K_.index('# ---- output')])
DIR=dict(d=DAY+'f/',w=ROOT+'wk2/f/',b=ROOT+'bp/f/'); _h={}; _m={}; _c={}; _o=[]
def have(src):
    if src not in _h: k,n=src.split(':'); _h[src]=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(DIR[k]+n+'/[0-9]*.png'))
    return _h[src]
def meta(src):
    if src not in _m:
        k,n=src.split(':')
        try: _m[src]=json.load(open(DIR[k]+n+'/meta.json'))
        except Exception: _m[src]=[]
    return _m[src]
def load(src,g):
    q=(src,g)
    if q not in _c:
        k,n=src.split(':'); a=cv2.cvtColor(cv2.imread(DIR[k]+f'{n}/{g:04d}.png'),cv2.COLOR_BGR2RGB)
        if k=='w': a=cv2.rotate(a,cv2.ROTATE_90_COUNTERCLOCKWISE)
        _c[q]=a; _o.append(q)
        if len(_o)>8: _c.pop(_o.pop(0),None)
    return _c[q]
def raw(src,f):      # f = source frame number, may be fractional
    h=have(src)
    if not h: return np.full((576,1024,3),(22,30,44),np.uint8)
    f=min(max(f,h[0]),h[-1]); a=max(x for x in h if x<=f+1e-6); b=min(x for x in h if x>=f-1e-6); u=0 if a==b else (f-a)/(b-a)
    if u<.04: return load(src,a)
    if u>.96: return load(src,b)
    if b-a>6: return load(src,a if u<.5 else b)
    return flow.mid(load(src,a),load(src,b),u)
def srcf(s,tt):      # clip time -> source frame; 'pp' plays back and forth when the clip is longer than its source
    f=(s.get('off',0)+tt*s.get('rate',1))*FPS; h=have(s['src'])
    if h and s.get('loop'): n=h[-1]-h[0]; f=h[0]+(f-h[0])%n if s['loop']=='rep' else h[0]+n-abs((f-h[0])%(2*n)-n)
    return f
def clip(s,tt):
    im=raw(s['src'],srcf(s,tt))
    if s.get('flip'): im=im[:,::-1]
    return np.ascontiguousarray(im)
def at(s,key,tt):      # screen position of a named 3D point, including the clip's own zoom
    s=SH[SI[s]] if isinstance(s,str) else s; m=meta(s['src'])
    if not m or key not in m[0]: return (W/2,H*.45)
    q=min(len(m)-1,max(0,srcf(s,tt))); i=int(q); j=min(len(m)-1,i+1); u=q-i; a,b=m[i][key],m[j][key]; x,y=a[0]*(1-u)+b[0]*u,a[1]*(1-u)+b[1]*u
    if s.get('flip'): x=1-x
    z,cx,cy=zoom(s,tt); return ((.5+(x-cx)*z+(cx-.5))*W if 0 else W/2+(x-cx)*z*W-(.5-cx)*W*1,H/2+(y-cy)*z*H-(.5-cy)*H)
def zoom(s,tt): z0,z1=s.get('z',(1.0,1.0)); u=min(1,max(0,tt/max(.01,s['dur']))); return z0+(z1-z0)*u,s.get('cx',.5),s.get('cy',.5)
SI={s['name']:i for i,s in enumerate(SH)}
def shot(t):
    a=0
    for i,s in enumerate(SH):
        if t>=s['t0']-1e-6: a=i
    return a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.30*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.5)-.14,0,1)); SHADE=(1-.26*np.clip(1-yy/230,0,1)-.46*np.clip((yy-800)/280,0,1)); MASK=cv2.merge([(VIG*SHADE).astype(np.float32)]*3); XF=5
def warp(im,z,dx=0,dy=0,cx=.5,cy=.5): k=W/im.shape[1]*z; M=np.float32([[k,0,W/2-k*im.shape[1]*cx+dx-(W/2-W*cx)],[0,k,H/2-k*im.shape[0]*cy+dy-(H/2-H*cy)]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def cutfx(im,kind,q,side,z,cx,cy):
    if kind in('whipL','whipR'): s=(1 if kind=='whipL' else -1)*side; im=warp(im,z*1.06,dx=s*q*q*760,cx=cx,cy=cy); return cv2.blur(im,(int(1+380*q),1),borderType=cv2.BORDER_REFLECT_101)
    if kind=='whipU': im=warp(im,z*1.06,dy=side*q*q*420,cx=cx,cy=cy); return cv2.blur(im,(1,int(1+240*q)),borderType=cv2.BORDER_REFLECT_101)
    if kind=='cut': return warp(im,z,cx=cx,cy=cy)
    b=(.55 if side<0 else .45)*q*q; acc=np.zeros((H,W,3),np.float32)
    for i in range(5): acc+=warp(im,z*(1+b*(1-.45*i/5)),cx=cx,cy=cy)
    return np.clip(acc/5,0,255).astype(np.uint8)
def picture(i,PUNCH,FLASH,POST=None):
    t=i/FPS; q=shot(t); s=SH[q]; m=max(1,round(s['dur']*FPS)); k=min(m-1,round((t-s['t0'])*FPS)); tt=t-s['t0']; im=clip(s,tt); z,cx,cy=zoom(s,tt)
    for a,amt,hold,px,py in PUNCH:
        if a-.02<=t<a+hold+.5: e=sm(t,a-.02,a+.13)*(1-sm(t,a+hold,a+hold+.45)); z*=1+amt*e; cx,cy=lerp(cx,px,e),lerp(cy,py,e)
    left=m-k; nx=SH[q+1] if q+1<len(SH) else None; out=None; X=min(XF,m//2)
    if nx and left<=X and nx.get('tr','zoom')!='none': out=cutfx(im,nx.get('tr','zoom'),(1-(left-1)/X)*.95,-1,z,cx,cy)
    elif k<X and i>=X and s.get('tr','zoom')!='none': out=cutfx(im,s.get('tr','zoom'),(1-k/X)*.95,1,z,cx,cy)
    if out is None: out=warp(im,z,cx=cx,cy=cy)
    if s.get('grade'): g=s['grade']; out=np.clip(out.astype(np.float32)*np.float32(g[:3])+(g[3] if len(g)>3 else 0),0,255)
    if POST: out=POST(out,s,tt,t)
    a=cv2.multiply(np.ascontiguousarray(out).astype(np.float32),MASK)
    for ta,ln,col,amt in FLASH:
        if ta<=t<ta+ln: f=amt*(1-(t-ta)/ln)**1.5; a=a*(1-f)+np.array(col,np.float32)*f
    return np.clip(a,0,255).astype(np.uint8),s,tt
# captions: up to six words, the spoken word lights up
def groups(l):
    g=[];cur=[]
    for x,a,b in I[l]['words']:
        cur.append((x.replace('*',''),x.startswith('*'),S[l]+a,S[l]+b)); L=len(' '.join(q[0] for q in cur)); e=x.rstrip('*')[-1]
        if e in '.?!' or (e==',' and len(cur)>=3) or len(cur)==6 or L>30: g.append(cur);cur=[]
    if cur: g.append(cur)
    k=1
    while k<len(g):
        if len(g[k])==1 and g[k-1][-1][0][-1] not in '.?!' and len(' '.join(q[0] for q in g[k-1]))<34: g[k-1]+=g.pop(k)
        else: k+=1
    return g
GR=[]
for l in S:
    g=groups(l); nxt=S.get(l+1,T)
    for k,q in enumerate(g): GR.append((q,q[0][2]-.04,(g[k+1][0][2]-.04) if k+1<len(g) else min(nxt-.04,q[-1][3]+.50)))
def captions(c,t,y=1000):
    for q,a,b in GR:
        if a<=t<b:
            sz=60; font(c,sz); sp=19; L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1); k=.90+.10*back((t-a)/.16); c.save(); c.translate(W/2,y); c.scale(k,k); x0=-L/2
            for x,hot,wa,wb in q:
                font(c,sz); wl=tw(c,x); on=t>=wa-.03; z=1+.05*max(0,1-abs(t-wa-.05)/.14) if on else 1; c.save(); c.translate(x0+wl/2,0); c.scale(z,z); txt(c,x,0,0,sz,YEL if hot and on else WHT,1 if on else .55,'c',11); c.restore(); x0+=wl+sp
            c.restore(); return
# ---- icons for the five habits, drawn in a circle of radius r
def bolt(c,x,y,s,col=WHT,a=1): c.new_path(); [c.line_to(x+s*p,y+s*q) for p,q in((.12,-.62),(-.38,.10),(-.04,.10),(-.14,.62),(.40,-.14),(.06,-.14))]; c.close_path(); c.set_source_rgba(*col,a); c.fill()
def chair(c,x,y,s,col=WHT,a=1): c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(x-s*.34,y-s*.56); c.line_to(x-s*.26,y+s*.08); c.line_to(x+s*.32,y+s*.08); c.move_to(x-s*.24,y+s*.10); c.line_to(x-s*.32,y+s*.56); c.move_to(x+s*.28,y+s*.10); c.line_to(x+s*.34,y+s*.56); c.set_line_width(s*.17); c.set_source_rgba(*col,a); c.stroke()
def cup(c,x,y,s,col=WHT,a=1): c.set_line_join(1); c.set_line_cap(1); c.new_path(); c.move_to(x-s*.36,y-s*.26); c.line_to(x+s*.36,y-s*.26); c.line_to(x+s*.24,y+s*.58); c.line_to(x-s*.24,y+s*.58); c.close_path(); c.set_source_rgba(*col,a); c.fill(); c.new_path(); c.move_to(x+s*.02,y-s*.30); c.line_to(x+s*.12,y-s*.64); c.line_to(x+s*.34,y-s*.70); c.set_line_width(s*.12); c.stroke()
def clk(c,x,y,s,col=WHT,a=1): c.new_path(); c.arc(x,y,s*.54,0,7); c.set_line_width(s*.14); c.set_source_rgba(*col,a); c.stroke(); c.set_line_cap(1); c.move_to(x,y-s*.30); c.line_to(x,y); c.line_to(x+s*.22,y+s*.12); c.stroke()
def ico(c,k,x,y,s,col=WHT,a=1): (lambda *q:moon(c,x+s*.06,y,s*.52,col,a),bolt,chair,cup,clk)[k](*((c,x,y,s,col,a) if k else ()))
def disc(c,x,y,r,col,a=1,ring=None,lw=5): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(*(ring or WHT),a*(1 if ring else .25)); c.set_line_width(lw); c.stroke()
NAMES=['SHORT SLEEP','ENERGY DRINKS','SITTING STILL','SUGARY DRINKS','LATE CAFFEINE']
def fmt(h):      # 6.5 -> 6:30 AM
    h=h%24; m=int(round((h%1)*60)); H_=int(h); H_,m=(H_+1,0) if m==60 else (H_,m); ap='AM' if H_%24<12 else 'PM'; return f'{(H_-1)%12+1}:{m:02d}',ap
def hud(c,h,a,spin=0,col=YEL):      # day clock, top left
    if a<=0: return
    card(c,48,40,372,138,a,26); s,ap=fmt(h); font(c,76,'Black'); L=tw(c,s); z=1+.10*spin; c.save(); c.translate(76+L/2,96); c.scale(z,z); txt(c,s,0,16,76,WHT,a,'c'); c.restore(); txt(c,ap,92+L,112,38,col,a,'l'); x0,x1=80,388; y=150; p=min(1,max(0,(h-6)/18)); c.set_line_cap(1); c.set_line_width(8); c.set_source_rgba(1,1,1,.22*a); c.move_to(x0,y); c.line_to(x1,y); c.stroke(); c.set_source_rgba(*col,a); c.move_to(x0,y); c.line_to(x0+(x1-x0)*p,y); c.stroke(); c.arc(x0+(x1-x0)*p,y,10,0,7); c.set_source_rgba(1,1,1,a); c.fill()
def tracker(c,on,t,a,good=()):      # five habit icons, top right; on = list of times each one lit up
    if a<=0: return
    card(c,1392,40,480,110,a,26)
    for k in range(5):
        x=1446+k*93; y=95; q=t-on[k] if k<len(on) else -1; g=t-good[k] if k<len(good) else -1; e=back(q/.22) if q>0 else 0; r=36*(1+.35*max(0,1-abs(q-.10)/.18) if q>0 else 1); disc(c,x,y,r,GRN if g>0 else RED if q>0 else (.10,.13,.20),a)
        if g>0: tick(c,x,y,40*back(g/.2),(.02,.10,.05),a,.24)
        else: ico(c,k,x,y,40,WHT,a if q>0 else .42*a)
def badge(c,k,t0,t,out=None,y=560,x=W/2):      # "HABIT 1" stamp in the middle
    q=(t-t0)/.22; a=1 if out is None else 1-sm(t,out-.15,out)
    if q<=0 or a<=0: return
    u=max(0,t-t0); e=back(q)*(1+.036*u); c.save(); c.translate(x,y); c.scale(max(.01,e),max(.01,e)); [(lambda f:(c.new_path(),c.arc(-305,0,84+105*f,0,7),c.set_source_rgba(*RED,.55*a*(1-f)**1.5),c.set_line_width(10),c.stroke()))(f_) for f_ in ([((u-.25)*1.15)%1] if u>.25 else [])]; rr(c,-430,-125,860,250,44); c.set_source_rgba(.03,.04,.09,.90*a); c.fill_preserve(); c.set_source_rgba(*RED,a); c.set_line_width(7); c.stroke(); c.save(); rr(c,-430,-125,860,250,44); c.clip(); xs=-700+((u-.35)/.75)*1500; [(c.new_path(),c.move_to(xs+d_,-130),c.line_to(xs+d_+90,-130),c.line_to(xs+d_-10,130),c.line_to(xs+d_-100,130),c.close_path(),c.set_source_rgba(1,1,1,.10*a),c.fill()) for d_ in (0,40,130)] if 0<u-.35<.75 else None; c.restore(); pk=max(0,1-(((u*1.15)%1)/.35))**2; c.save(); c.translate(-305,0); c.scale(1+.11*pk,1+.11*pk); disc(c,0,0,84,RED,a,WHT,6); ico(c,k,0,0,96,WHT,a); c.restore(); txt(c,f'HABIT {k+1} OF 5',-190,-34,46,RED,a,'l'); txt(c,NAMES[k],-190,54,74,WHT,a,'l',0,mw=580); c.restore()
def progress(c,t): c.rectangle(0,H-8,W*t/T,8); c.set_source_rgba(*YEL,1); c.fill()
def src(c,s,a=.8): txt(c,s,36,H-26,22,(.84,.88,.94),a,'l',4,'Bold',mw=900)
def main(overlay,PUNCH=(),FLASH=(),POST=None,capy=None):
    capy=capy or {}
    def frame(i):
        a,s,tt=picture(i,PUNCH,FLASH,POST); b=np.empty((H,W,4),np.uint8); b[...,0],b[...,1],b[...,2],b[...,3]=a[...,2],a[...,1],a[...,0],255; sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,W,H,W*4); c=cairo.Context(sf); ta=i/FPS; overlay(c,s['name'],tt,s['dur'],ta); captions(c,ta,capy.get(s['name'],1000)); progress(c,ta); sf.flush(); return b
    if sys.argv[1]=='seg':
        k,n=int(sys.argv[2]),int(sys.argv[3]); a,b=NF*k//n,NF*(k+1)//n; os.makedirs('seg',exist_ok=True); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','18','-threads','2','-pix_fmt','yuv420p',f'seg/{k:02d}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
    elif sys.argv[1]=='full': cv2.imwrite(sys.argv[2],frame(min(NF-1,round(float(sys.argv[3])*FPS)))[...,:3])
    else:
        o=[cv2.resize(frame(min(NF-1,round(float(s)*FPS)))[...,:3],(640,360),interpolation=cv2.INTER_AREA) for s in sys.argv[2:]]; n=len(o); cols=min(3,n); g=np.zeros((360*((n+cols-1)//cols),640*cols,3),np.uint8)
        for j,q in enumerate(o): g[360*(j//cols):360*(j//cols)+360,640*(j%cols):640*(j%cols)+640]=q
        cv2.imwrite(sys.argv[1],g)
