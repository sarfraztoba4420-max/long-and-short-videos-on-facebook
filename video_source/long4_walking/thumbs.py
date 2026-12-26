# the two long-video thumbnails, 1280x720
import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/403302907423/scratchpad/walk/kitW.py').read())
import cairo
def ctx(img):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080); b=np.ndarray((1080,1920,4),np.uint8,s.get_data()); b[:,:,:3]=np.clip(img,0,255).astype(np.uint8); b[:,:,3]=255; s.mark_dirty(); return s,b,cairo.Context(s)
def grade(a,sat=1.18,con=1.10,gain=1.0):
    a=a.astype(np.float32)*gain; g=a.mean(2,keepdims=True); a=g+(a-g)*sat; return (a-118)*con+118
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32)
def glow(a,x,y,r,col,k): d=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))[...,None]; return a+d*np.float32(col)*k
def big(c,s,x,y,sz,col,ol=30,mw=None): txt(c,s,x,y,sz,col,1,'c',ol,'Black',mw) if 0 else pop(c,s,x,y,sz,col,0,9,1,ol=ol,**({'mw':mw} if mw else {}))
def save(b,f): im=cv2.resize(b[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f,im); print(f,os.path.getsize(f)//1024,'KB')
OUT='/home/user/YouTube_Pilot/LongForm/'
# --- 24 hours
a=cv2.imread('../day/thh/tb4/0270.png'); a=grade(a,1.25,1.12,1.06); shade=1-.62*np.clip((xx-980)/620,0,1)[...,None]*(1-.35*np.clip((yy-760)/320,0,1)[...,None]); a=np.clip(a*shade,0,255)
hx,hy=774,655; near=np.exp(-((xx-hx)**2+(yy-hy)**2)/(2*150.**2))[...,None]
B_,G_,R_=a[...,0:1],a[...,1:2],a[...,2:3]; red=np.clip((R_-np.maximum(B_,G_)*.98)/34,0,1); red=cv2.GaussianBlur(red,(0,0),2.2)[...,None]*np.clip(near*1.8,0,1)
heart=np.concatenate([B_*.52,G_*.40,np.clip((R_-120)*1.25+140,0,255)],2); a=a*(1-red)+heart*red
d=np.sqrt((xx-hx)**2+(yy-hy)**2); halo=np.exp(-((d-140)/80.)**2)[...,None]*(1-red); a=a*(1-.10*halo)+np.float32((36,20,235))*.40*halo; a=a+np.exp(-(d/430.)**2)[...,None]*np.float32((40,16,150))*.26*(1-red)
s,b,c=ctx(a)
big(c,'5 NORMAL',1452,190,158,WHT,28); big(c,'HABITS',1452,350,158,WHT,28)
for k in range(5): x=1452+(k-2)*150; disc(c,x,470,63,(.06,.10,.20),1,YEL,7); ico(c,k,x,470,63,WHT,1)
big(c,'1 TIRED',1530,722,176,YEL,32); big(c,'HEART',1530,904,192,(1,.27,.24),34); save(b,OUT+'3_Thumbnail.png')
# --- walk
p=grade(cv2.imread('thh/vP/0072.png'),1.22,1.08,1.02); g=grade(cv2.imread('thh/vG/0008.png'),1.34,1.10,1.12); mk=cv2.GaussianBlur(np.clip((g.max(2)-34)/40,0,1),(0,0),2)[...,None]; d=np.exp(-((xx-1006)**2+(yy-330)**2)/(2*46.**2))[...,None]*mk; g=g*(1-.45*d)+np.float32((40,30,255))*.60*d; X=962
m=np.clip(p,0,255).copy(); m[:,X:]=np.clip(g,0,255)[:,X:]; Z=1.27; M=np.float32([[Z,0,960-Z*X],[0,Z,34-Z*62]]); m=cv2.warpAffine(m,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
l=np.exp(-((xx-960)/3.6)**2)[...,None]; m=m*(1-l)+255*l; m+=np.exp(-((xx-960)/15.)**2)[...,None]*np.float32((255,220,120))*.30
s,b,c=ctx(m); big(c,'30 MIN',378,236,190,YEL,34); big(c,'WALK',378,430,218,WHT,36); big(c,'LOOK',1540,236,196,WHT,34); big(c,'INSIDE',1540,432,200,(.35,.90,1),36); save(b,OUT+'4_Thumbnail.png')
