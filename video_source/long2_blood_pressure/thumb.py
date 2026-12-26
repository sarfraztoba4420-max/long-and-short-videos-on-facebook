import cairo,cv2,json,numpy as np,compose as K
A=cv2.cvtColor(cv2.imread('prevTT/th1/0010.png'),cv2.COLOR_BGR2RGB); A=cv2.resize(A,(1920,1080),interpolation=cv2.INTER_CUBIC); K.meta['th']=json.load(open('f/th1/meta.json')); k=10
X=K.mapscreen(A.astype(np.float32),'th',k,K.screen(148,94,72,(1,.16,.13),1.0)); X=X/255; L=X.mean(2,keepdims=True); X=np.clip(L+(X-L)*1.28,0,1); X=np.clip((X-.5)*1.16+.54,0,1)*255
yy,xx=np.mgrid[0:1080,0:1920]/np.array([1080,1920])[:,None,None]; X*=(1-.5*np.clip((xx-.46)*2.0,0,1)*np.clip(1-yy*1.25,0,1)-.35*np.clip((yy-.78)*3,0,1))[...,None]
# lift the person off the background with a soft glow of light
s=np.zeros((1080,1920,4),np.uint8); s[...,:3]=np.clip(X,0,255).astype(np.uint8)[...,::-1]; cs=cairo.ImageSurface.create_for_data(s,cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(cs)
q=lambda n:K.mt('th',k,n)
def arr(a,b,col,ww=30):
    import math; an=math.atan2(b[1]-a[1],b[0]-a[0]); K.arrow(c,*a,math.hypot(b[0]-a[0],b[1]-a[1]),an,col,1,ww)
cu=q('cuff'); c.save(); c.set_line_width(17); c.set_source_rgba(0,0,0,.6); c.translate(cu[0],cu[1]); c.scale(1,1.05); c.arc(3,5,158,0,7); c.restore(); c.stroke(); c.save(); c.translate(cu[0],cu[1]); c.scale(1,1.05); c.arc(0,0,158,0,7); c.restore(); c.set_line_width(15); c.set_source_rgba(1,.14,.10,1); c.stroke()
R=1886
def wt(t,y,sz,col,ow=46,oc=(1,1,1)):
    K.font(c,sz); L=K.tw(c,t); c.move_to(R-L,y); c.text_path(t); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0,0,0,1); c.set_line_width(ow); c.stroke_preserve(); c.set_source_rgba(*oc,1); c.set_line_width(ow*.55); c.stroke_preserve(); c.set_source_rgba(*col,1); c.fill()
wt('148/94',248,262,(.93,.08,.06)); K.txt(c,"IT'S WRONG",R,452,182,(1,.84,.10),1,'r',34)
arr((1400,560),(cu[0]+196,cu[1]-10),(1,.14,.10),34)
cs.flush(); O=s[...,:3].copy(); cv2.imwrite('thumb.png',O); cv2.imwrite('thumb_s.png',cv2.resize(O,(336,189),interpolation=cv2.INTER_AREA))
