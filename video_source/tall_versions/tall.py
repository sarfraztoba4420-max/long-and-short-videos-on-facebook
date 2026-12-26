# tall phone version of a finished wide video: title on top, the picture (its small captions cut off), big captions below
#   python3 -I tall.py N seg k m | python3 -I tall.py N out.png t1 t2 ...
import sys,json,os,math,subprocess,numpy as np,cairo,cv2
S='/tmp/claude-0/s/403302907423/scratchpad/'; F='/home/user/YouTube_Pilot/LongForm/'; os.chdir(S+'tt'); cv2.setNumThreads(1); N=int(sys.argv[1]); W,H,FPS=1080,1920,24
K_=open(S+'wk2/kit.py').read(); exec(K_[K_.index('YEL='):K_.index('# ---- rendered frames')]); exec(K_[K_.index('# ---- type'):K_.index('# ---- captions')])
C={1:dict(src='1_Heart_Attack_FINAL_1080p.mp4',T=416.20,a='HEART ATTACK',b='WHAT HAPPENS, WHAT TO DO',crop=864),
   2:dict(src='2_High_Blood_Pressure_3D_1080p.mp4',T=310.791,a='IS YOUR BLOOD PRESSURE',b='READING WRONG?',crop=930),
   3:dict(src='3_24_Hours_Inside_Your_Body_1080p.mp4',T=329.375,a='24 HOURS',b='INSIDE YOUR BODY',crop=930),
   4:dict(src='4_Walk_30_Minutes_A_Day_1080p.mp4',T=244.541,a='WALK 30 MINUTES A DAY',b='WATCH WHAT IT DOES INSIDE',crop=930),
   5:dict(src=S+'lng/dry/tall_src.mp4',T=json.load(open(S+'lng/dry/timeline.json'))['total'],a='30 DAYS NO ALCOHOL',b='DAY BY DAY, INSIDE YOU',crop=930),
   6:dict(src=S+'lng/age/tall_src.mp4',T=json.load(open(S+'lng/age/timeline.json'))['total'],a='YOUR ARTERIES',b='FIND YOUR AGE',crop=930)}[N]
T=C['T']; NF=round(T*FPS); CR=C['crop']; PH=round(CR*W/1920); Y0=520
HOT=set('911 heart attack minutes minute aspirin clot plaque chest pressure pain artery blocked oxygen muscle stent balloon cpr aed women arrest smoking sleep'.split())
def words():
    if N==1: return [(x,x.lower().strip('.,?!:;"') in HOT,a,b) for x,a,b in json.load(open('w1.json')) if a<T-.2]
    if N==2: t=json.load(open(S+'bp/timeline.json')); I=json.load(open(S+'bp/vo/info.json')); st=t['starts']; o=sorted(st,key=lambda k:st[k]); return [(x.replace('*',''),x.startswith('*'),st[l]+a,st[l]+b) for l in o for x,a,b in I[l]['words']]
    if N>4: v={5:'dry',6:'age'}[N]; t=json.load(open(S+f'lng/{v}/timeline.json')); I=json.load(open(S+f'lng/{v}/info.json')); st={int(k):x for k,x in t['starts'].items()}; return [(x.replace('*',''),x.startswith('*'),st[l]+a,st[l]+b) for l in sorted(st) for x,a,b in I[l]['words']]
    t=json.load(open(S+('day/timelineL.json' if N==3 else 'walk/timelineW.json'))); I=json.load(open(S+('day/day/info.json' if N==3 else 'walk/walk/info.json'))); st={int(k):v for k,v in t['starts'].items()}; return [(x.replace('*',''),x.startswith('*'),st[l]+a,st[l]+b) for l in sorted(st) for x,a,b in I[l]['words']]
WD=words(); assert all(WD[i][2]<=WD[i+1][2]+.02 for i in range(len(WD)-1)),'order'
def groups(ws):
    g=[];cur=[]
    for k,q in enumerate(ws):
        if cur and q[2]-cur[-1][3]>.45: g.append(cur);cur=[]
        cur.append(q); L=len(' '.join(x[0] for x in cur))
        if q[0].rstrip('"')[-1] in '.?!,:' or len(cur)==3 or L>15: g.append(cur);cur=[]
    if cur: g.append(cur)
    k=1
    while k<len(g):
        if len(g[k])==1 and len(g[k-1])<3 and g[k-1][-1][0].rstrip('"')[-1] not in '.?!,:' and len(' '.join(x[0] for x in g[k-1]+g[k]))<=17 and g[k][0][2]-g[k-1][-1][3]<.3: g[k-1]+=g.pop(k)
        else: k+=1
    return g
G=groups(WD); GR=[(q,q[0][2]-.04,min(G[k+1][0][2]-.04 if k+1<len(G) else T,q[-1][3]+.55)) for k,q in enumerate(G)]
def captions(c,t,y):
    for q,a,b in GR:
        if a<=t<b:
            sz=92; sp=30; font(c,sz); L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            if L>880: sz*=880/L; sp*=880/L; font(c,sz); L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            k=.84+.16*back((t-a)/.16); c.save(); c.translate(W/2-14,y); c.scale(k,k); x0=-L/2
            for x,hot,wa,wb in q:
                font(c,sz); wl=tw(c,x); on=t>=wa-.03; z=1+.06*max(0,1-abs(t-wa-.05)/.14) if on else 1; c.save(); c.translate(x0+wl/2,0); c.scale(z,z); txt(c,x,0,0,sz,YEL if hot and on else WHT,1 if on else .55,'c',15); c.restore(); x0+=wl+sp
            c.restore(); return
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); D=.44-.10*np.clip((yy-1500)/420,0,1)-.08*np.clip(1-yy/300,0,1); D=cv2.merge([D.astype(np.float32)]*3)
def frame(im,i):
    t=i/FPS; h=CR; cw=round(h*9/16); x0=(1920-cw)//2; z=1+.05*math.sin(t*.35); s=cv2.resize(im[:h,x0:x0+cw],(90,160),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),5.5); bg=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)*D+np.float32([12,7,4])
    pic=cv2.resize(im[:CR],(W,PH),interpolation=cv2.INTER_AREA); 
    for k,a in ((0,.55),(1,.50),(2,.44),(3,.38),(4,.32),(5,.27),(6,.22),(7,.17),(8,.13),(9,.09),(10,.06),(11,.03)): bg[Y0-1-k]*=1-a; bg[Y0+PH+k]*=1-a      # soft shadow above and below the picture
    bg[Y0:Y0+PH]=pic; b=np.empty((H,W,4),np.uint8); b[...,:3]=np.clip(bg,0,255); b[...,3]=255; sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,W,H,W*4); c=cairo.Context(sf)
    a_,b_=C['a'],C['b']; font(c,92); la=tw(c,a_); sa=min(100,92*930/la); font(c,92); lb=tw(c,b_); sb=min(84,92*900/lb); yb=Y0-52; ya=yb-sb*1.10
    e=back(t/.35) if t<.35 and t>0 else 1; c.save(); c.translate(W/2,(ya+yb)/2); c.scale(.9+.1*e,.9+.1*e); c.translate(-W/2,-(ya+yb)/2); txt(c,a_,W/2,ya,sa,WHT,1,'c',16); txt(c,b_,W/2,yb,sb,YEL,1,'c',16); c.restore()
    c.rectangle(0,Y0+PH-3,W,7); c.set_source_rgba(1,1,1,.20); c.fill(); c.rectangle(0,Y0+PH-3,W*t/T,7); c.set_source_rgba(*YEL,1); c.fill()
    if N==2 and t>COV: e=back((t-COV)/.3); c.save(); c.translate(390*.5625,Y0+470*.5625); c.scale(e,e); rr(c,-134,-38,268,76,38); c.set_source_rgba(.92,.10,.10,1); c.fill(); txt(c,'FOLLOW',0,14,40); c.restore()
    captions(c,t,Y0+PH+185); txt(c,'Illustration, not to scale. Education only, not medical advice.',W/2-14,Y0+PH+330,27,(.86,.90,.95),.85,'c',5,'Bold'); sf.flush(); return b
if N==2: t=json.load(open(S+'bp/timeline.json')); I2=json.load(open(S+'bp/vo/info.json')); COV=t['starts']['z3']+I2['z3']['dur']-.1-.5
def src(t0): return subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,t0-.001):.4f}','-i',os.path.join(F,C['src']),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=10**7)
def rd(p): b=p.stdout.read(1920*1080*3); return np.frombuffer(b,np.uint8).reshape(1080,1920,3) if len(b)==1920*1080*3 else None
if sys.argv[2]=='seg':
    k,m=int(sys.argv[3]),int(sys.argv[4]); a,b=NF*k//m,NF*(k+1)//m; p=src(a/FPS); os.makedirs('seg',exist_ok=True)
    o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:v','libx264','-preset','medium','-crf','19','-maxrate','4M','-bufsize','8M','-threads','1',f'seg/{N}_{k:02d}.mp4'],stdin=subprocess.PIPE); last=None
    for i in range(a,b): im=rd(p); im=last if im is None else im; last=im; o.stdin.write(frame(im,i).tobytes())
    o.stdin.close(); assert o.wait()==0; p.kill()
else:
    L=[]
    for s in sys.argv[3:]: i=min(NF-1,round(float(s)*FPS)); p=src(i/FPS); L.append(cv2.resize(frame(rd(p),i)[...,:3],(405,720),interpolation=cv2.INTER_AREA)); p.kill()
    cv2.imwrite(sys.argv[2],np.hstack(L))
