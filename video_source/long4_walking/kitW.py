# widescreen editing kit for the walking video: the kit of the first long video, pointed at this video's folders, plus its special pictures
import os; ROOT='/tmp/claude-0/s/403302907423/scratchpad/'; _K=open(ROOT+'day/kitL.py').read()
def _r(a,b):
    global _K; assert _K.count(a)==1,(a,_K.count(a)); _K=_K.replace(a,b)
_r("'-i','-','-c:v','libx264'","'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:v','libx264'")      # true HD colours
_r("os.chdir(DAY)","os.chdir(ROOT+'walk/')"); _r("timelineL.json","timelineW.json"); _r("open('day/info.json')","open('walk/info.json')"); _r("b=ROOT+'bp/f/')","b=ROOT+'bp/f/',x=ROOT+'walk/'+os.environ.get('XF','f')+'/')"); _r("open(DIR[k]+n+'/meta.json')","open((ROOT+'walk/f/' if k=='x' else DIR[k])+n+'/meta.json')"); exec(_K)
LAB=(.84,.89,.96); mx=max; pi=math.pi
def lerp3(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def vis(t,a,b,i=.25,o=.2): return sm(t,a,a+i)*(1-sm(t,b-o,b))
def sub(c,s,x,y,sz,a,col=WHT,al='c',ol=8,mw=None): txt(c,s,x,y,sz,col,a,al,ol,'Bold',mw)
def on(c,s,x,y,sz,col,a,b,ta,**k): pop(c,s,x,y,sz,col,a,ta,1-sm(ta,b-.18,b),**k)      # big word: pops in at a, gone at b
# ---- special pictures: the scan line that turns the street into the glass body, and the split screen of three short walks
_clip=clip; WP=w(1,'switch')-.05; WL=1.15; T3=w(31,'three')-.05
def scan(t): return -.04+1.08*sm((t-WP)/WL)
def clip(s,tt):
    n=s['name']; t=s['t0']+tt
    if n=='tri':
        out=np.full((576,1024,3),235,np.uint8); ww=338
        for k in range(3):
            a=raw(f'x:tr{k+1}',tt*FPS); 
            if a.shape[1]!=384: a=cv2.resize(a,(384,576))
            z=1.0+.05*sm(t,T3+.42*k,T3+.42*k+.25); a=cv2.resize(a,None,fx=z,fy=z); y0=(a.shape[0]-576)//2; x0=(a.shape[1]-ww)//2; l=.34+.66*sm(t,T3+.42*k-.02,T3+.42*k+.16); out[:,k*(ww+5):k*(ww+5)+ww]=np.clip(a[y0:y0+576,x0:x0+ww]*l,0,255)
        return out
    im=_clip(s,tt)
    if n=='gl1' and t<WP+WL+.05: y=int(np.clip(scan(t),0,1)*im.shape[0]); a=raw('x:pk2',(t-B['pk2'])*FPS); im=im.copy(); im[y:]=a[y:]
    return im
def post(out,s,tt,t):
    if s.get('dim'): out=np.asarray(out,np.float32)*(1-.66*sm(tt,0,.35)*(1-sm(tt,s['dur']-.30,s['dur'])))
    return out
# ---- the minute ring: 0 to 30
def ring(c,x,y,r,m,a,col=YEL,z=1,lab='MIN',big=0):
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(z,z)
    if big>0: rr(c,-r*.12,-r*1.50,r*.24,r*.30,r*.05); c.set_source_rgba(1,1,1,.92*a*big); c.fill(); rr(c,-r*.22,-r*1.62,r*.44,r*.16,r*.06); c.fill()
    c.new_path(); c.arc(0,0,r*1.20,0,7); c.set_source_rgba(.02,.04,.09,.86*a); c.fill_preserve(); c.set_source_rgba(1,1,1,(.22+.6*big)*a); c.set_line_width(mx(2.5,r*.035)); c.stroke(); c.set_line_cap(1); c.new_path(); c.arc(0,0,r,0,7); c.set_line_width(r*.15); c.set_source_rgba(1,1,1,.16*a); c.stroke(); p=min(1,mx(0,m/30))
    if big>0:
        for k in range(30): q=2*pi*k/30; l=.86 if k%5 else .80; c.move_to(r*l*math.sin(q),-r*l*math.cos(q)); c.line_to(r*.90*math.sin(q),-r*.90*math.cos(q)); c.set_line_width(r*(.016 if k%5 else .030)); c.set_source_rgba(1,1,1,.7*a*big); c.stroke()
    if p>0: c.new_path(); c.arc(0,0,r,-pi/2,-pi/2+2*pi*p); c.set_line_width(r*.15); c.set_source_rgba(*col,a); c.stroke()
    q=2*pi*p; c.new_path(); c.arc(r*math.sin(q),-r*math.cos(q),r*.12,0,7); c.set_source_rgba(1,1,1,a); c.fill(); txt(c,str(int(m+.02)),0,r*.24,r*.92,WHT,a); txt(c,lab,0,r*.58,r*.27,col,a,'c',0,'Bold'); c.restore()
def person(c,x,y,s,col,a,fill=1.0,base=(.45,.50,.58)):      # s = height, fill = part coloured, from the feet up
    def shape(): c.new_path(); c.arc(x,y-s*.37,s*.125,0,7); c.close_path(); rrp(x-s*.17,y-s*.21,s*.34,s*.36,s*.10); rrp(x-s*.15,y+s*.02,s*.135,s*.46,s*.06); rrp(x+s*.015,y+s*.02,s*.135,s*.46,s*.06)
    def rrp(X,Y,A,B_,r): c.new_sub_path(); c.arc(X+A-r,Y+r,r,-pi/2,0); c.arc(X+A-r,Y+B_-r,r,0,pi/2); c.arc(X+r,Y+B_-r,r,pi/2,pi); c.arc(X+r,Y+r,r,pi,1.5*pi); c.close_path()
    shape(); c.set_source_rgba(0,0,0,.55*a); c.set_line_width(s*.05); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgba(*base,a); c.fill()
    if fill>0: c.save(); c.rectangle(x-s,y+s*.5-s*fill,2*s,s*fill+2); c.clip(); shape(); c.set_source_rgba(*col,a); c.fill(); c.restore()
def shoe(c,x,y,s,col=WHT,a=1):      # running shoe, s = length
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-.50,-.02); c.curve_to(-.52,-.20,-.48,-.30,-.40,-.32); c.curve_to(-.34,-.24,-.24,-.24,-.18,-.32); c.curve_to(-.04,-.18,.10,-.10,.28,-.07); c.curve_to(.44,-.04,.50,.02,.50,.10); c.line_to(-.50,.10); c.close_path(); c.set_source_rgba(*col,a); c.fill(); c.new_path(); c.rectangle(-.51,.12,1.02,.075); c.set_source_rgba(*YEL,a); c.fill(); c.set_line_cap(1); c.set_line_width(.028); c.set_source_rgba(.05,.08,.14,a)
    for k in range(3): c.move_to(-.13+.10*k,-.245+.055*k); c.line_to(-.07+.10*k,-.150+.045*k); c.stroke()
    c.restore()
def note(c,x,y,s,col=WHT,a=1): c.new_path(); c.save(); c.translate(x-s*.20,y+s*.30); c.rotate(-.35); c.scale(1.3,1); c.arc(0,0,s*.15,0,7); c.restore(); c.save(); c.translate(x+s*.26,y+s*.20); c.rotate(-.35); c.scale(1.3,1); c.new_sub_path(); c.arc(0,0,s*.15,0,7); c.restore(); c.set_source_rgba(*col,a); c.fill(); c.set_line_width(s*.07); c.move_to(x-s*.03,y+s*.27); c.line_to(x-s*.03,y-s*.36); c.line_to(x+s*.43,y-s*.46); c.line_to(x+s*.43,y+s*.17); c.stroke()
def key(c,x,y,s,col=YEL,a=1): c.new_path(); c.set_line_width(s*.13); c.set_line_cap(0); c.arc(x-s*.30,y,s*.20,0,7); c.set_source_rgba(*col,a); c.stroke(); c.move_to(x-s*.10,y); c.line_to(x+s*.50,y); c.move_to(x+s*.42,y); c.line_to(x+s*.42,y+s*.20); c.move_to(x+s*.24,y); c.line_to(x+s*.24,y+s*.16); c.stroke()
def nomol(c,x,y,s,a=1): [(c.new_path(),c.arc(x+dx*s,y,s*r,0,7),c.set_source_rgba(*q,a),c.fill_preserve(),c.set_source_rgba(1,1,1,.85*a),c.set_line_width(s*.05),c.stroke(),txt(c,l,x+dx*s,y+s*.16,s*.46,WHT,a)) for dx,r,q,l in((-.30,.36,(.36,.60,1),'N'),(.30,.36,(1,.36,.28),'O'))]
def zed(c,x,y,s,a=1): [txt(c,'z',x+q*s,y+p*s,z*s,WHT,a,'c',8) for q,p,z in((-.42,.40,.60),(.02,.08,.80),(.50,-.30,1.05))]
