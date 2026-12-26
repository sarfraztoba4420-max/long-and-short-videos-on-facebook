# v.py <video>[_t] <check.png t1 t2.. | seg k n | full out.png t> : cuts, big words, yellow arrows and captions over the rendered shots. "_t" = tall phone version of a wide video
import sys,os; A_=sys.argv[1]; TALL=A_.endswith('_t'); sys.argv[1]=A_.replace('_t','')
K_=open('/tmp/claude-0/s/403302907423/scratchpad/wk3/kit.py').read().replace("scratchpad/wk3/","scratchpad/wk4/").replace("EVS=ALL['ev']; ","")
LONG=sys.argv[1] in('fat','sugar'); WIDE=LONG and not TALL
if WIDE: K_=K_.replace("W,H=1080,1920","W,H=1920,1080").replace("(576,1024)","(1024,576)").replace("(1024,576,3)","(576,1024,3)")
if TALL: K_=K_.replace("(576,1024)","(1024,576)").replace("(1024,576,3)","(576,1024,3)")
K_=K_.replace("MASK=cv2.merge([(VIG*SHADE).astype(np.float32)]*3)","MASK=1")
exec(K_); OV=ALL['ov'][VID]; IDX={n:i for i,(n,_,_) in enumerate(SH)}; COL=dict(Y=(1,.86,.05),W=WHT,R=(1,.22,.18),B=(.45,.86,1),G=(.40,1,.45),T=(.25,1,.90),V=(.86,.66,1))
TZ=json.load(open('tall.json')) if TALL and os.path.exists('tall.json') else {}; YC=900
if TALL:
    for o in OV:
        if o.get('s')=='MOVE A LITTLE MORE': o['dy']-=170
    raw0=raw; _b={}
    def fill(im):      # above and below the picture: the plain studio blue of its own top and bottom edge; full-frame pictures keep a soft blur of themselves
        a=np.median(im[:6].reshape(-1,3),0); b=np.median(im[-6:].reshape(-1,3),0); blue=lambda c:c[2]>c[0]+60
        if not blue(a) and not blue(b): return cv2.resize(cv2.GaussianBlur(cv2.resize(im,(64,36),interpolation=cv2.INTER_AREA),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC)
        if not blue(a): a=b
        if not blue(b): b=a
        u=np.linspace(0,1,H,dtype=np.float32)[:,None,None]; return np.broadcast_to(a*(1-u)+b*u,(H,W,3)).astype(np.float32)
    def box(n): hp,cx,cy=(TZ.get(n) or [1150,.5,.5]); return hp,cx,cy
    def raw(n,f):      # the wide picture enlarged in the middle, its own soft blue above and below
        im=raw0(n,f); h,w_=im.shape[:2]; hp,cx,cy=box(n); k=hp/h; B0=fill(im)
        M=np.float32([[k,0,W/2-cx*w_*k],[0,k,YC-cy*hp]]); P_=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if n not in _b: y=np.arange(H,dtype=np.float32); y0=YC-cy*hp; y1=y0+hp; x=np.arange(W,dtype=np.float32); x0=W/2-cx*w_*k; x1=x0+w_*k; F_=min(150,hp*.16); a=np.clip((y-y0)/F_,0,1)*np.clip((y1-y)/F_,0,1); ax=np.ones(W,np.float32) if x0<=0 and x1>=W else np.clip((x-x0)/70,0,1)*np.clip((x1-x)/70,0,1); a=a*a*(3-2*a); ax=ax*ax*(3-2*ax); _b[n]=(a[:,None]*ax[None])[...,None].astype(np.float32)
        a=_b[n]; return np.clip(P_*a+B0*(1-a),0,255).astype(np.uint8)
    def at(n,key,t):
        m=META.get(n)
        if not m: return (W/2,YC)
        q=min(len(m)-1,max(0,t*FPS)); i=int(q); j=min(len(m)-1,i+1); u=q-i; a,b=m[i][key],m[j][key]; hp,cx,cy=box(n); return (W/2+(a[0]*(1-u)+b[0]*u-cx)*hp*16/9,YC+(a[1]*(1-u)+b[1]*u-cy)*hp)
DR=json.load(open('drift.json')) if os.path.exists('drift.json') else {}; DU={n:round(d*FPS) for n,_,d in SH}; _raw1,_at1=raw,at      # slow camera push for shots that would otherwise look still
def _z(n,f):
    a,b=DR[n][:2]; d=DU[n]; u=min(1,max(0,f/max(1,d))) if d<=6.5*FPS else .5-.5*math.cos(math.pi*f/FPS/3.6)      # long shots: slowly in and out again
    z=a+(b-a)*u; return z/max(a,b) if TALL else z
def raw(n,f):
    im=_raw1(n,f)
    if n not in DR: return im
    h,w=im.shape[:2]; z=_z(n,f); cy=(YC if TALL else H/2)*h/H
    if len(DR[n])>2 and WIDE:
        im=im.copy(); top=cv2.GaussianBlur(im[3:4],(0,0),40)[0]; im[0]=top; l_=np.median(im[8:h//4,2:6].reshape(-1,3),0); r_=np.median(im[8:h//4,-6:-2].reshape(-1,3),0); im[:,0]=cv2.GaussianBlur(im[:,3:4],(0,0),40)[:,0]; im[:,-1]=cv2.GaussianBlur(im[:,-4:-3],(0,0),40)[:,0]
        return cv2.warpAffine(im,np.float32([[z,0,w/2*(1-z)],[0,z,h*(1-z)]]),(w,h),flags=cv2.INTER_AREA if z<.9 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)      # people a little lower, so the title stays off the faces
    return cv2.warpAffine(im,np.float32([[z,0,w/2*(1-z)],[0,z,cy*(1-z)]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def at(n,key,t):
    key,_,of=key.partition('@'); x,y=_at1(n,key,t)      # 'name@.2': a point .2 of the picture height below the named one
    if of: y+=float(of)*(H if not TALL else box(n)[0])
    if n not in DR: return x,y
    z=_z(n,t*FPS); cy=YC if TALL else H/2; return W/2+(x-W/2)*z,cy+(y-cy)*z
Y0=(165 if WIDE else 330); BZ=132 if WIDE else 136; CY=985 if WIDE else 1500 if TALL else 1470; CS=64 if WIDE else 74
# ---- tidy the list of big words: rows, places, no two on the same spot
bigs=[o for o in OV if o['k']=='big']
for n in range(len(SH)):
    L=[o for o in bigs if o['n']==n]
    if TALL:
        Q_=sorted([o for o in L if o['y'] is not None],key=lambda o:(o['y'],o['x'] or 0))
        for r_,o in enumerate(Q_): o['row']=r_; o['sz']=min(o['sz'] or BZ,92)
        for o in L: o['x']=o['y']=None
        for o in L:
            if any(q['k']=='up' and q['n']==n and q['row']==o['row'] for q in OV): o['x']=-60; o['sz']=78
    for a in L:
        for b in L:
            if b['a']>a['a'] and b['a']<a['b'] and (a['row'],a['x'],a['y'])==(b['row'],b['x'],b['y']): a['b']=b['a']-.02
UPS=[o for o in OV if o['k']=='up']
def place(o):
    sz=o['sz'] or BZ; x=W/2+(o['x'] or 0); y=o['y']*H if o['y'] is not None else Y0+o['row']*(126 if not WIDE else 128); return x,y,sz
def bigw(c,o,t):
    if not o['a']<=t<o['b']: return
    if 'cnt' in o: o=dict(o,s=f"{int(o['cnt']*min(1,(t-o['a'])/o['cd'])):,}")
    x,y,sz=place(o); q=(t-o['a'])/.20; al=min(1,q*3)*(1-sm(t,o['b']-.10,o['b'])); mw=2*min(x,W-x)-(90 if not WIDE else 80); font(c,sz); L=tw(c,o['s'])
    if L>mw: sz*=mw/L; font(c,sz); L=tw(c,o['s'])
    k=(.45+.55*back(q))*(1+.05*math.sin(math.pi*min(1,max(0,(t-o['a']-.2)/.25)))+.010*math.sin((t-o['a'])*5)); c.save(); c.translate(x,y); c.scale(k,k); c.move_to(-L/2,sz*.36)
    c.text_path(o['s']); c.save(); c.translate(0,sz*.07); c.set_source_rgba(0,0,0,.45*al); c.set_line_width(sz*.20); c.set_line_join(1); c.stroke_preserve(); c.restore(); c.set_source_rgba(.01,.02,.05,al); c.set_line_width(sz*.17); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgba(*COL[o['col']],al); c.fill(); c.restore()
def yarrow(c,x0,y0,x1,y1,e,col=(1,.86,.05),lw=13):      # thick bent arrow from a label to the thing it names
    if e<=0: return
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy)
    if L<60: return
    ux,uy=dx/L,dy/L; b=.16*L*(1 if dx>=0 else -1)*(1 if dy>=0 else -1); mx,my=(x0+x1)/2-uy*b,(y0+y1)/2+ux*b; n=26; P=[((1-u)**2*x0+2*u*(1-u)*mx+u*u*x1,(1-u)**2*y0+2*u*(1-u)*my+u*u*y1) for u in [e*i/n for i in range(n+1)]]; (ax,ay),(bx,by)=P[-3],P[-1]; d=math.hypot(bx-ax,by-ay)+1e-6; vx,vy=(bx-ax)/d,(by-ay)/d; h=lw*2.9
    for ww,cc in((lw+11,(.01,.02,.05)),(lw,col)):
        g=(ww-lw)/2; c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*cc,1); c.set_line_width(ww); c.new_path(); [c.line_to(*p) for p in P[:-2]]; c.stroke()
        c.new_path(); c.move_to(bx+vx*h*.55,by+vy*h*.55); c.line_to(bx-vx*h*.55-vy*h*.62,by-vy*h*.55+vx*h*.62); c.line_to(bx-vx*h*.55+vy*h*.62,by-vy*h*.55-vx*h*.62); c.close_path(); c.set_line_width(max(1,2*g+4)); c.stroke_preserve(); c.fill()
def tag(c,o,t,n,tt):
    if not o['a']<=t<o['b']: return
    x,y=at(n,o['key'],tt); s_=1. if not TALL else .62; free=o['dx']==0 and abs(o['dy'])<70; sz=(58 if WIDE else 66) if not TALL else 60; al=1-sm(t,o['b']-.08,o['b']); q=(t-o['a'])/.18; font(c,sz); L=tw(c,o['s'])
    if free and TALL and sum(1 for p in OV if p['k']=='tag' and p['n']==o['n'] and abs(p['dy'])<70 and p['dx']==0)>3: sz=40; font(c,sz); L=tw(c,o['s'])
    lx,ly=x+o['dx']*s_,y+o['dy']*s_+(sz*.6 if free else 0); mg=34 if not WIDE else 50
    if L>W-2*mg: sz*=(W-2*mg)/L; font(c,sz); L=tw(c,o['s'])
    lx=min(W-mg-L/2,max(mg+L/2,lx)); ly=min((900 if WIDE else 1330),max((90 if WIDE else 240),ly))
    if 'pu' not in o:      # a big word at the same time and place: the label moves just under it, for its whole life
        o['pu']=None
        for p in bigs:
            if p['n']==o['n'] and p['a']<o['b'] and p['b']>o['a']:
                m_=max(p['a'],o['a'])+.1; X_,Y_=at(n,o['key'],tt+m_-t); X_=min(W-mg-L/2,max(mg+L/2,X_+o['dx']*s_)); Y_=min((900 if WIDE else 1330),max((90 if WIDE else 240),Y_+o['dy']*s_+(sz*.6 if free else 0))); bx,by,bs=place(p); font(c,bs); bl=min(tw(c,p['s']),2*min(bx,W-bx)-80); font(c,sz)
                if abs(X_-bx)<(L+bl)/2+20 and abs(Y_-by)<bs*.55+sz*.55: o['pu']=max(o['pu'] or 0,by+bs*.6+sz*.85); print('label moved:',o['s'],'under',p['s'],file=sys.stderr)
    if o['pu']: ly=max(ly,o['pu'])
    if not free:
        dy_=1 if y>ly else -1; sx=min(max(x,lx-L*.32),lx+L*.32); y0=ly+dy_*sz*.72; d=math.hypot(x-sx,y-y0)+1e-6; ex,ey=x-(x-sx)/d*30,y-(y-y0)/d*30; c.push_group(); yarrow(c,sx,y0,ex,ey,sm(q,.3,1.5),lw=11 if WIDE else 13); c.pop_group_to_source(); c.paint_with_alpha(al)
    k=.5+.5*back(q); c.save(); c.translate(lx,ly); c.scale(k,k); txt(c,o['s'],0,sz*.36,sz,COL[o['col']],al*min(1,q*3),'c',sz*.24); c.restore()
def overlay(c,n,tt,d,t):
    i=IDX[n]
    for o in OV:
        if o['n']!=i and o['k']!='dark': continue
        k=o['k']
        if k=='big': bigw(c,o,t)
        elif k=='tag': tag(c,o,t,n,tt)
        elif o['a']<=t<o['b']:
            u=t-o['a']
            if k=='arr': x,y=at(n,o['key'],tt); e=back(u/.2); b=22*math.sin(t*7); arrow(c,x+o['dx'],y+o['dy']+(b if abs(o['ang'])==90 else 0),o['ang'],190*e,COL['Y'],1,ol=7)
            elif k=='ring': 
                x,y=at(n,o['key'],tt)
                for j in range(3): p=((u*1.1+j/3)%1); c.arc(x,y,60+190*p,0,7); c.set_source_rgba(1,.25,.15,(1-p)*.9); c.set_line_width(12*(1-p)+2); c.stroke()
            elif k=='up':
                p=[q for q in bigs if q['n']==i and q['row']==o['row']][0]; x,y,sz=place(p); font(c,sz); L=min(tw(c,p['s']),2*min(x,W-x)-80); e=back(u/.22); arrow(c,min(W-60,x+L/2+75),y+10*math.sin(t*8),-90,130*e,COL['R'],1,ol=7)
def POST(im,n,tt,t):
    i=IDX[n]
    for o in OV:
        if o['n']!=i or not o['a']<=t<o['b']: continue
        u=(t-o['a'])/(o['b']-o['a'])
        if o['k']=='dark': v=lerp(o['v0'],o['v1'],sm(u)); r=1.25-.95*v; m=1-v*np.clip((np.sqrt(((xx/W-.5)*1.2)**2+((yy/H-.45)*1.3)**2)*1.7-r+.75)/.6,0,1)*1.0; m*=1-.45*v; im=np.clip(im*m[...,None],0,255).astype(np.uint8)
        elif o['k']=='push': z=o['v0']+(o['v1']-o['v0'])*u; im=warp(im,z,0,o.get('dy',0)*(z-1)) if z>1.0005 else im
        elif o['k']=='blur': s=9*math.sin(math.pi*min(1,u*1.05)); im=cv2.GaussianBlur(im,(0,0),max(.1,s))
        elif o['k']=='shake': a=(1-u)**2*26; im=warp(im,1.04,a*math.sin(t*95),a*math.cos(t*81)) if im.shape[1]==W else im
    return im
FL=[(o['a'],o['b']-o['a'],(255,40,30),.75) for o in OV if o['k']=='flash']
PU=[(o['a'],.045,min(.9,o['b']-o['a']),.5,.5) for o in bigs if o['row']==0]
KIND=['cut','zoom','cut','whipL','cut','zoom','whipU','cut','whipR']; TR={n:KIND[i%9] for i,(n,_,_) in enumerate(SH)}
GR=None
def groups(l,skip=0):      # one to three short words at a time
    g=[];cur=[]
    for x,a,b in I[l]['words'][skip:]:
        cur.append((x.replace('*',''),x.startswith('*'),S[l]+a,S[l]+b)); L=len(' '.join(q[0] for q in cur))
        if x.rstrip('*')[-1] in '.?,' or len(cur)==3 or L>13: g.append(cur);cur=[]
    if cur: g.append(cur)
    return g
def captions(c,t,GR,y=0):
    for q,a,b in GR:
        if a<=t<b:
            sz=CS; font(c,sz); sp=sz*.30; L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1); mw=W-160
            if L>mw: sz*=mw/L; font(c,sz); sp=sz*.3; L=sum(tw(c,x) for x,*_ in q)+sp*(len(q)-1)
            k=.86+.14*back((t-a)/.13); c.save(); c.translate(W/2,CY); c.scale(k,k); x0=-L/2
            for x,hot,wa,wb in q:
                wl=tw(c,x); c.save(); c.translate(x0,0); c.move_to(0,sz*.07); c.text_path(x); c.set_source_rgba(0,0,0,.40); c.set_line_width(sz*.26); c.set_line_join(1); c.stroke(); txt(c,x,0,0,sz,COL['Y'] if hot else WHT,1,'l',sz*.20); font(c,sz); c.restore(); x0+=wl+sp
            c.restore(); return
sys.argv[1]=A_; SEGN=A_
if TALL or WIDE:
    VID0=VID; VID=A_
_m=main
if sys.argv[2] not in('seg','full'):      # check pictures: the size of the sheet follows the shape of the video
    M_=K_[K_.index('def main('):]
    if WIDE: exec(M_.replace('(360,640)','(640,360)').replace('(640*((n+cols-1)//cols),360*cols,3)','(360*((n+cols-1)//cols),640*cols,3)').replace('640*(j//cols):640*(j//cols)+640,360*(j%cols):360*(j%cols)+360','360*(j//cols):360*(j//cols)+360,640*(j%cols):640*(j%cols)+640').replace('min(6,n)','min(3,n)'))
    else: exec(M_)
main(overlay,TR,PU,FL,POST=POST)
