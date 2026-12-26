# thumbnails of the two long videos, 1280x720
import sys; sys.argv=['v.py','fat','full','x','0']
exec(open('v.py').read().rsplit('\nmain(',1)[0])
def cv(f,z=1.,cx=.5,cy=.5,sat=1.15,con=1.08):
    a=cv2.imread(f); a=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_CUBIC).astype(np.float32); M=np.float32([[z,0,960-cx*1920*z],[0,z,540-cy*1080*z]]); a=cv2.warpAffine(a,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); g=a.mean(2,keepdims=True); a=g+(a-g)*sat; return np.clip((a-118)*con+118,0,255)
def ctx(a): b=np.empty((1080,1920,4),np.uint8); b[...,:3]=a; b[...,3]=255; s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,1920,1080,7680); return s,b,cairo.Context(s)
def T(c,s,x,y,sz,col,mw=None):
    font(c,sz); L=tw(c,s)
    if mw and L>mw: sz*=mw/L; font(c,sz); L=tw(c,s)
    c.move_to(x-L/2,y+sz*.36); c.text_path(s); c.set_line_join(1); c.save(); c.translate(0,sz*.06); c.set_source_rgba(0,0,0,.45); c.set_line_width(sz*.24); c.stroke_preserve(); c.restore(); c.set_source_rgb(.01,.02,.05); c.set_line_width(sz*.19); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
def save(s,b,f): s.flush(); im=cv2.resize(b[...,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f,im); cv2.imwrite(f.replace('.png','.jpg'),im,[1,95]); print(f,os.path.getsize(f)//1024,'KB')
Y=COL['Y']; D_='/home/user/YouTube_Pilot/LongForm/'
s,b,c=ctx(cv('th/fat06/0100.png',1.18,.47,.50)); T(c,"YOU CAN'T PINCH",960,150,190,Y,1800); T(c,'THIS FAT',1530,900,190,COL['R'],700); yarrow(c,1560,770,1270,610,1,lw=30); save(s,b,D_+'7_Thumbnail.png')
s,b,c=ctx(cv('th/sugar13/0080.png',1.12,.50,.56)); T(c,'NO SYMPTOMS?',960,150,200,Y,1800); T(c,'SUGAR',330,900,190,WHT,620); yarrow(c,330,770,760,600,1,lw=30); save(s,b,D_+'8_Thumbnail.png')
