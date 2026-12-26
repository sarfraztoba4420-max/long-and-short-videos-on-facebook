# widescreen editing kit for the two January long videos (30 days without alcohol / arteries by age). LV=dry|age picks the video, XF=pv uses the small test pictures
import os,sys; ROOT='/tmp/claude-0/s/403302907423/scratchpad/'; LV=os.environ.get('LV') or ('age' if 'age' in sys.argv[0] else 'dry'); LD=ROOT+f'lng/{LV}/'; _XF=os.environ.get('XF','f'); _K=open(ROOT+'day/kitL.py').read()
def _r(a,b):
    global _K; assert _K.count(a)==1,(a,_K.count(a)); _K=_K.replace(a,b)
_r("'-i','-','-c:v','libx264'","'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:v','libx264'")
_SG=os.environ.get('SEGD','seg'); _r("os.makedirs('seg',exist_ok=True)",f"os.makedirs('{_SG}',exist_ok=True)"); _r("f'seg/{k:02d}.mp4'","f'"+_SG+"/{k:02d}.mp4'"); _r("os.chdir(DAY)","os.chdir(LD)"); _r("timelineL.json","timeline.json"); _r("open('day/info.json')","open('info.json')"); _r("b=ROOT+'bp/f/')","b=ROOT+'bp/f/',x=ROOT+'lng/f/')"); exec(_K)
if _XF!='f':      # tests: a shot that has no real frames yet is shown with its small test pictures
    _have=have
    def have(src):
        k,n=src.split(':')
        if src not in _h:
            _h[src]=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(DIR[k]+n+'/[0-9]*.png'))
            if k=='x' and not _h[src]: _h[src]=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(ROOT+f'lng/pv/{n}/[0-9]*.png')); PV_.add(n)
        return _h[src]
    PV_=set(); _imr=cv2.imread
    def _im2(p,*a): n=os.path.basename(os.path.dirname(p)); return _imr(p.replace('lng/f/','lng/pv/') if n in PV_ else p,*a)
    cv2.imread=_im2
_W=open(ROOT+'walk/kitW.py').read(); exec(_W[_W.index('LAB=(.84'):_W.index('# ---- special pictures')]); exec(_W[_W.index('def person('):_W.index('def shoe(')])
_V=open(ROOT+'walk/v_walk.py').read(); exec(_V[_V.index('def zoomP('):_V.index('# ---- walk clock')]); exec(_V[_V.index('def zcross('):_V.index('def mid(')]); exec(_V[_V.index('def up3('):_V.index('def overlay(')])
TEAL=(.10,.80,.86); W2=W/2
def stamp(c,s,x,y,sz,a,ta,al=1,col=RED,rot=-.10,mw=1100):      # rubber stamp that slams down
    q=(ta-a)/.16
    if q<=0 or al<=0: return
    z=2.4-1.4*sm(q); k=min(1,q*1.6)*al; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); font(c,sz); L=min(mw,tw(c,s)); rr(c,-L/2-46,-sz*.86,L+92,sz*1.30,26); c.set_source_rgba(.98,.96,.92,.95*k); c.fill_preserve(); c.set_source_rgba(*col,k); c.set_line_width(12); c.stroke(); txt(c,s,0,sz*.17,sz,col,k,'c',0,mw=mw); c.restore()
def count(c,x,y,sz,v0,v1,a,b,ta,al=1,col=YEL,fmt_='{:,}',step=1,ol=24,mw=900):      # number that runs from v0 to v1 between a and b
    o=sm(ta,a-.05,a+.12)*al
    if o<=0: return
    v=v0+(v1-v0)*sm(ta,a,b); v=int(round(v/step)*step); k=1+.10*mx(0,1-abs(ta-b-.05)/.16); c.save(); c.translate(x,y); c.scale(k,k); txt(c,fmt_.format(v),0,0,sz,col,o,'c',ol,mw=mw); c.restore()
def people(c,x,y,n,on_,sz,gap,a,ta,al=1,col=GRN,cols=10,rowh=None,step=.05,base=(.45,.50,.58)):      # row of small people, some coloured
    for k in range(n): q=back((ta-a-step*k)/.2) if ta>a+step*k else 0; q>0 and person(c,x+(k%cols)*gap,y+(k//cols)*(rowh or sz*1.15),sz*q,col,al,1 if k in on_ else 0,base)
def subscribe(c,x,y,a,ta,al=1,sz=1.,word=None):      # button that gets clicked, then the bell rings
    word=word or os.environ.get('FOLLOWWORD','SUBSCRIBE'); q=back((ta-a)/.25) if ta>a else 0
    if q<=0 or al<=0: return
    hit=a+.95; d=ta>hit; pr=1-.10*mx(0,1-abs(ta-hit)/.12); c.save(); c.translate(x,y); c.scale(q*pr*sz,q*pr*sz); font(c,64); s='YOU ARE IN' if d else word; L=tw(c,s)+(0 if not d else 74); rr(c,-L/2-56,-62,L+112,124,62); c.set_source_rgba(*(GRN if d else (.93,.08,.10)),al); c.fill_preserve(); c.set_source_rgba(1,1,1,.95*al); c.set_line_width(5); c.stroke(); txt(c,s,37 if d else 0,23,64,(.02,.10,.05) if d else WHT,al,'c',0); d and tick(c,-L/2+20,0,58*back((ta-hit)/.2),(.02,.10,.05),al,.22); c.restore()
    if ta<hit+.5:      # hand pointer
        u=sm(ta,a+.25,hit-.05); hx,hy=x+260*sz*(1-u)+90*sz,y+190*sz*(1-u)+34*sz; c.save(); c.translate(hx,hy); s_=1.0*sz*(1-.14*mx(0,1-abs(ta-hit)/.12)); c.scale(s_,s_); c.new_path(); [c.line_to(px,py) for px,py in((0,0),(0,76),(18,60),(31,90),(46,83),(33,54),(56,54))]; c.close_path(); c.set_line_join(1); k=al*(1-sm(ta,hit+.3,hit+.5)); c.set_source_rgba(1,1,1,k); c.fill_preserve(); c.set_source_rgba(.02,.03,.06,k); c.set_line_width(6); c.stroke(); c.restore()
    if d:
        for k in range(14): u=(ta-hit)/.7; v=2*pi*k/14; r=(150+190*u)*sz; u<1 and (c.new_path(),c.arc(x+1.6*r*math.cos(v),y+r*math.sin(v),9*(1-u)*sz,0,7),c.set_source_rgba(*((YEL,GRN,TEAL,PNK)[k%4]),al*(1-u)),c.fill())
def screen(c,img,pts):      # flat drawing (cairo surface size w,h) warped onto four corners of a 3D screen
    P_=np.float32(pts); w_,h_=img.get_width(),img.get_height(); M=cv2.getPerspectiveTransform(np.float32([(0,0),(w_,0),(w_,h_),(0,h_)]),P_); a=np.ndarray((h_,w_,4),np.uint8,img.get_data()).copy(); x0,y0=np.floor(P_.min(0)).astype(int)-2; x1,y1=np.ceil(P_.max(0)).astype(int)+2; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<4 or y1-y0<4: return
    M=np.float32([[1,0,-x0],[0,1,-y0],[0,0,1]])@M; o=cv2.warpPerspective(a,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if w_>x1-x0 else cv2.INTER_LINEAR); st=cairo.ImageSurface.create_for_data(np.ascontiguousarray(o),cairo.FORMAT_ARGB32,o.shape[1],o.shape[0]); c.set_source_surface(st,x0,y0); c.paint()
def surf(w_,h_): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w_,h_); return s,cairo.Context(s)
