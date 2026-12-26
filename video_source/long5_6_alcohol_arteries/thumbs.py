# thumbnails of the two January long videos, 1280x720:  python3 thumbs.py dry|age <out.png>
import sys; WHICH,OUTP=sys.argv[1],sys.argv[2]; sys.argv=['x']
exec(open('/tmp/claude-0/s/403302907423/scratchpad/walk/kitW.py').read())
import cairo; LG='/tmp/claude-0/s/403302907423/scratchpad/lng/th/'
def ctx(img):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080); b=np.ndarray((1080,1920,4),np.uint8,s.get_data()); b[:,:,:3]=np.clip(img,0,255).astype(np.uint8); b[:,:,3]=255; s.mark_dirty(); return s,b,cairo.Context(s)
def grade(a,sat=1.18,con=1.10,gain=1.0): a=a.astype(np.float32)*gain; g=a.mean(2,keepdims=True); a=g+(a-g)*sat; return (a-118)*con+118
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32)
glow=lambda a,x,y,r,col,k: a+np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))[...,None]*np.float32(col)*k
big=lambda c,s,x,y,sz,col,ol=30,mw=None: pop(c,s,x,y,sz,col,0,9,1,ol=ol,**({'mw':mw} if mw else {}))
def save(b,f): im=cv2.resize(b[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f,im); print(f,os.path.getsize(f)//1024,'KB')
G2=(.20,.92,.50)
if WHICH=='dry':
    def organ(p):
        a=cv2.imread(LG+p); f=a.astype(np.int32); m=((f[...,2]>f[...,0]-6)|(f.min(2)>120)).astype(np.uint8)*255; g=(f[...,1]>f[...,0]+4).astype(np.uint8)*255; m=cv2.morphologyEx(m|g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=max(cs,key=cv2.contourArea); k=np.zeros_like(m); cv2.drawContours(k,[q],-1,255,-1); k=cv2.erode(k,np.ones((3,3),np.uint8)); x,y,w_,h_=cv2.boundingRect(q); return a[y-4:y+h_+4,x-4:x+w_+4],cv2.GaussianBlur(k,(0,0),1.0)[y-4:y+h_+4,x-4:x+w_+4]
    bg=np.zeros((1080,1920,3),np.float32); bg[:]=(46,20,10); L=xx<960; bg[L]=(26,18,40); bg=glow(bg,480,650,430,(40,40,150),.62); bg=glow(bg,1440,650,430,(120,170,20),.62); bg=bg*(1-.25*np.clip((yy-760)/320,0,1))[...,None]
    def put(p,cx,cy,wd,sat,gain,con=1.12):
        global bg
        a,m=organ(p); s=wd/a.shape[1]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255; h_,w_=a.shape[:2]; x0,y0=int(cx-w_/2),int(cy-h_/2); sh=np.zeros((1080,1920),np.float32); sh[y0:y0+h_,x0:x0+w_]=m[...,0]; e=cv2.GaussianBlur(sh,(0,0),26)[...,None]*(1-sh[...,None]); bg=bg*(1-.0*e)+e*np.float32((60,60,235) if cx<960 else (90,255,110))*.62; bg[y0:y0+h_,x0:x0+w_]=bg[y0:y0+h_,x0:x0+w_]*(1-m)+np.clip(grade(a,sat,con,gain),0,255)*m
    put('lw2/0044.png',490,640,840,1.25,1.10); put('lw1/0045.png',1440,640,790,1.02,1.30,1.05)
    l=np.exp(-((xx-960)/3.8)**2)[...,None]*(yy>300)[...,None]; bg=bg*(1-l)+255*l
    s,b,c=ctx(bg); font(c,196); w1=tw(c,'30 DAYS'); 
    big(c,'30 DAYS',500,214,214,YEL,38,mw=860); big(c,'NO ALCOHOL',1420,206,176,WHT,36,mw=900)
    for x,t_,col in((490,'DAY 1',(1,.27,.24)),(1440,'DAY 30',G2)): big(c,t_,x,1020,158,col,34)
    arrow(c,1010,640,0,190,YEL,1) if 0 else None
    c.save(); c.translate(960,640); c.new_path(); c.arc(0,0,92,0,7); c.set_source_rgb(1,.82,.12); c.fill_preserve(); c.set_source_rgb(.03,.04,.08); c.set_line_width(14); c.stroke(); c.set_line_width(24); c.set_line_cap(1); c.set_line_join(1); c.move_to(-44,0); c.line_to(42,0); c.move_to(8,-36); c.line_to(44,0); c.line_to(8,36); c.stroke(); c.restore(); save(b,OUTP)
else:
    P_=[cv2.resize(cv2.imread(LG+f'ag1/{f}.png'),(1920,1080),interpolation=cv2.INTER_CUBIC) for f in('0044','0068','0097')]; W3=640; im=np.zeros((1080,1920,3),np.float32)
    for k,a in enumerate(P_): cx=960; im[:,k*W3:(k+1)*W3]=np.clip(grade(a,1.25,1.12,1.12),0,255)[:,cx-320:cx+320]
    for x in(640,1280): l=np.exp(-((xx-x)/4.2)**2)[...,None]; im=im*(1-l)+255*l
    im=im*(1-.55*np.clip((300-yy)/300,0,1)[...,None])*(1-.35*np.clip((yy-800)/280,0,1)[...,None]); s,b,c=ctx(im); big(c,'FIND YOUR AGE',960,226,218,WHT,40,mw=1780)
    for k,(t_,col) in enumerate((('20',G2),('40',YEL),('60',(1,.27,.24)))): big(c,t_,320+640*k,1010,270,col,44)
    save(b,OUTP)
