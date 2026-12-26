# endings that make people want to follow: ticket, medal, padlock, follow button, moving window into the next video
from kit import *
GOLD=(1,.78,.22); PUR=(.10,.06,.20)
def clip(name,tt):      # moving picture of any shot (RGB), also from another Short
    if name not in have: have[name]=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(f'f/{name}/[0-9]*.png')); HS[name]=set(have[name])
    return raw(name,max(0,min((have[name] or [0])[-1],round(tt*FPS))))
def window(c,im,cx,cy,ww,hh,a=1,r=44,edge=WHT,lw=9,dim=0.,zoom=1.):      # picture inside a rounded frame, cropped to fit
    if a<=0: return
    h,w_=im.shape[:2]; b=np.empty((h,w_,4),np.uint8); b[...,0],b[...,1],b[...,2],b[...,3]=im[...,2],im[...,1],im[...,0],255; sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,w_,h,w_*4)
    x,y=cx-ww/2,cy-hh/2
    for k in range(5): rr(c,x-6-k*7,y-6-k*7+10,ww+12+k*14,hh+12+k*14,r+k*7); c.set_source_rgba(0,0,0,.13*a); c.fill()
    c.save(); rr(c,x,y,ww,hh,r); c.clip(); s=max(ww/w_,hh/h)*zoom; c.translate(cx,cy); c.scale(s,s); c.set_source_surface(sf,-w_/2,-h/2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(a)
    if dim: c.identity_matrix(); c.set_source_rgba(.02,.03,.08,dim*a); c.paint()
    c.restore()
    if lw>0: rr(c,x,y,ww,hh,r); c.set_source_rgba(*edge,a); c.set_line_width(lw); c.stroke()
def grow(p,cx,cy,ww,hh):      # small window -> whole picture
    e=sm(p); return lerp(cx,W/2,e),lerp(cy,H/2,e),lerp(ww,W+30,e),lerp(hh,H+30,e),lerp(44,0,e)
def burst(c,x,y,t0,ta,n=34,seed=1,life=1.25,cols=(YEL,WHT,RED,CYA,GRN),v=620):      # little celebration
    q=ta-t0
    if not 0<q<life: return
    g=np.random.default_rng(seed); al=1-sm(q,life*.55,life)
    for i in range(n):
        an=g.uniform(0,6.283); sp=v*g.uniform(.45,1.05); d=sp*(1-math.exp(-3.2*q))/3.2*2.0; px,py=x+math.cos(an)*d,y+math.sin(an)*d*.8+330*q*q; s=g.uniform(9,19); c.save(); c.translate(px,py); c.rotate(g.uniform(0,6)+q*g.uniform(-9,9)); c.scale(1,abs(math.cos(q*g.uniform(4,10)))*.8+.2); c.rectangle(-s/2,-s/2,s,s*.62); c.set_source_rgba(*cols[i%len(cols)],al); c.fill(); c.restore()
def follow(c,x,y,t0,ta,tap=.70,sz=62,label='FOLLOW',done="YOU'RE IN",al=1.):      # button pops up, gets tapped, turns green
    q=ta-t0
    if q<=0 or al<=0: return
    e=back(q/.22); tp=q-tap; on=sm(tp,.0,.10); k=e*(1-.10*math.exp(-((tp)/.055)**2))*(1+.035*math.sin(ta*7)*(1-on)); s=label if on<.5 else done; font(c,sz,'Black'); L=tw(c,s)+sz*2.55; hgt=sz*1.95; col=tuple(lerp(a,b,on) for a,b in zip((1,.16,.26),(.10,.72,.36)))
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-L/2-4,-hgt/2+9,L+8,hgt+4,hgt/2); c.set_source_rgba(0,0,0,.42*al); c.fill(); rr(c,-L/2,-hgt/2,L,hgt,hgt/2); c.set_source_rgba(*col,al); c.fill_preserve(); c.set_source_rgba(1,1,1,.95*al); c.set_line_width(6); c.stroke()
    ix=-L/2+sz*.98
    if on<.5: c.set_line_cap(1); c.set_line_width(sz*.17); c.set_source_rgba(1,1,1,al); c.move_to(ix-sz*.30,0); c.line_to(ix+sz*.30,0); c.move_to(ix,-sz*.30); c.line_to(ix,sz*.30); c.stroke()
    else: tick(c,ix,0,sz*.72,WHT,al,.24)
    txt(c,s,ix+sz*.58,sz*.35,sz,WHT,al,'l',0); c.restore()
    f=tp+.34      # fingertip: a soft circle that comes down, then a ring runs out
    if 0<f<.52: u=sm(f,0,.32); ax_,ay_=x+L*.20+160*(1-u),y+30+210*(1-u); c.arc(ax_,ay_,46-10*math.exp(-((f-.34)/.06)**2),0,7); c.set_source_rgba(1,1,1,.62*sm(f,0,.1)*(1-sm(f,.40,.52))*al); c.fill_preserve(); c.set_source_rgba(1,1,1,.95*sm(f,0,.1)*(1-sm(f,.40,.52))*al); c.set_line_width(5); c.stroke()
    if 0<tp<.6:
        for d in(0,.09): u=(tp-d)/.5; (0<u<1) and (rr(c,x-L/2-90*u,y-hgt/2-60*u,L+180*u,hgt+120*u,hgt),c.set_source_rgba(1,1,1,.75*(1-u)*al),c.set_line_width(8*(1-u)+1),c.stroke())
    burst(c,x,y,t0+tap,ta)
def star(c,x,y,r,col=GOLD,a=1): c.new_path(); [c.line_to(x+math.cos(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.45),y+math.sin(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.45)) for k in range(10)]; c.close_path(); c.set_source_rgba(*col,a); c.fill()
def ticket(c,x,y,ta,t0,big='FRONT-ROW SEAT',small='ADMIT ONE',sub='INSIDE THE HUMAN BODY',ww=900,hh=270,al=1.):      # golden ticket flips in
    q=(ta-t0)/.46
    if q<=0 or al<=0: return
    fx=math.cos((1-min(1,q))**2*math.pi*1.5); c.save(); c.translate(x,y); c.rotate(math.radians(-4+1.4*math.sin(ta*2.2))); c.scale(max(.03,abs(fx))*back(q*1.2),back(q*1.2)); n=26; st=170
    def shape(o=0):
        c.new_path(); c.arc(-ww/2,-hh/2,n,0,math.pi/2); c.arc_negative(-ww/2,0,1,math.pi/2,-math.pi/2) if False else None; c.new_path(); X0,X1,Y0,Y1=-ww/2,ww/2,-hh/2,hh/2
        c.move_to(X0+n,Y0); c.line_to(X1-st-n,Y0); c.arc_negative(X1-st,Y0,n,math.pi,0); c.line_to(X1-n,Y0); c.arc_negative(X1,Y0,n,math.pi,math.pi/2); c.line_to(X1,Y1-n); c.arc_negative(X1,Y1,n,-math.pi/2,-math.pi); c.line_to(X1-st+n,Y1); c.arc_negative(X1-st,Y1,n,0,-math.pi); c.line_to(X0+n,Y1); c.arc_negative(X0,Y1,n,0,-math.pi/2); c.line_to(X0,Y0+n); c.arc_negative(X0,Y0,n,math.pi/2,0); c.close_path()
    c.save(); c.translate(6,14); shape(); c.set_source_rgba(0,0,0,.45*al); c.fill(); c.restore(); shape(); g=cairo.LinearGradient(-ww/2,-hh/2,ww/2,hh/2); sh=(ta*.55)%1.6-.3
    for p,co in((0,(.98,.70,.14)),(max(0,min(1,sh-.12)),(1,.80,.26)),(max(0,min(1,sh)),(1,.96,.70)),(max(0,min(1,sh+.12)),(1,.80,.26)),(1,(.96,.62,.10))): g.add_color_stop_rgba(p,*co,al)
    c.set_source(g); c.fill(); shape(); c.set_source_rgba(.45,.24,.02,.9*al); c.set_line_width(5); c.stroke(); c.set_dash([4,15]); c.set_line_cap(1); c.move_to(ww/2-st,-hh/2+n+10); c.line_to(ww/2-st,hh/2-n-6); c.set_line_width(6); c.stroke(); c.set_dash([])
    D=(.24,.11,.01); m=-st/2; txt(c,small,m,-hh/2+70,36,D,al,'c',0,'Bold'); star(c,m-150,-hh/2+58,17,D,al); star(c,m+150,-hh/2+58,17,D,al); txt(c,big,m,24,86,D,al,'c',0,'Black',mw=ww-st-90); txt(c,sub,m,hh/2-46,33,D,al,'c',0,'Bold',mw=ww-st-120)
    c.save(); c.translate(ww/2-st/2,0); c.rotate(-math.pi/2); txt(c,'YOU',0,20,64,D,al,'c',0); c.restore(); c.restore()
def medal(c,x,y,r,ta,t0,al=1.,icon='heart'):      # rosette drops in and swings a little
    q=(ta-t0)/.30
    if q<=0 or al<=0: return
    k=back(q); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(math.radians(5*math.sin(ta*3.1)))
    for sg in(-1,1): c.new_path(); c.move_to(sg*r*.12,r*.55); c.line_to(sg*r*.78,r*.62); c.line_to(sg*r*.98,r*2.05); c.line_to(sg*r*.60,r*1.78); c.line_to(sg*r*.30,r*2.12); c.close_path(); c.set_source_rgba(*((.86,.10,.18) if sg<0 else (.98,.18,.26)),al); c.fill()
    c.new_path(); [c.line_to(math.cos(i*math.pi/20)*r*(1.10 if i%2 else 1.0),math.sin(i*math.pi/20)*r*(1.10 if i%2 else 1.0)) for i in range(40)]; c.close_path(); g=cairo.RadialGradient(-r*.3,-r*.35,r*.1,0,0,r*1.1); g.add_color_stop_rgba(0,1,.95,.62,al); g.add_color_stop_rgba(.6,1,.76,.20,al); g.add_color_stop_rgba(1,.88,.52,.06,al); c.set_source(g); c.fill(); c.arc(0,0,r*.80,0,7); c.set_source_rgba(.55,.30,.02,.75*al); c.set_line_width(r*.05); c.stroke()
    if icon=='heart': heart(c,0,r*.05,r*1.05,(.90,.10,.18),al,0)
    c.restore()
def lock(c,x,y,s,a,op=0.,col=GOLD):      # padlock; op = how far it has opened
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(a,a); c.save(); c.translate(-s*.27*0,-s*.16*op); c.translate(s*.27,0); c.rotate(math.radians(32*op)); c.translate(-s*.27,0); c.set_line_cap(1); c.new_path(); c.move_to(s*.27,-s*.02); c.line_to(s*.27,-s*.32); c.arc_negative(0,-s*.32,s*.27,0,-math.pi); c.line_to(-s*.27,-s*.02 if op<.05 else -s*.20); c.set_source_rgba(0,0,0,.4); c.set_line_width(s*.20); c.stroke_preserve(); c.set_source_rgba(.86,.89,.94,1); c.set_line_width(s*.13); c.stroke(); c.restore()
    rr(c,-s*.45,-s*.06,s*.90,s*.72,s*.13); c.set_source_rgba(*col,1); c.fill_preserve(); c.set_source_rgba(.40,.22,.02,.9); c.set_line_width(s*.035); c.stroke(); c.arc(0,s*.24,s*.085,0,7); c.set_source_rgba(.25,.12,.01,1); c.fill(); c.rectangle(-s*.035,s*.25,s*.07,s*.22); c.fill(); c.restore()
def nexttag(c,x,y,s,a,sz=40,col=YEL):      # small "NEXT" tab that sits on a window
    if a<=0: return
    font(c,sz,'Black'); L=tw(c,s)+44; c.save(); c.translate(x,y); c.scale(max(.01,back(a)),max(.01,back(a))); rr(c,-L/2,-sz*.85,L,sz*1.7,18); c.set_source_rgba(*col,1); c.fill(); txt(c,s,0,sz*.36,sz,(.05,.04,.02),1,'c',0); c.restore()
def series(c,k,a):      # quiet series label, so people look for the other parts
    if a<=0: return
    s='HOW DOCTORS FIX IT'; font(c,34,'Bold'); L=tw(c,s); font(c,34,'Black'); M=tw(c,f'{k}/5'); X=W/2-(L+M+96)/2; rr(c,X,112,L+M+96,64,32); c.set_source_rgba(.02,.04,.09,.74*a); c.fill_preserve(); c.set_source_rgba(1,1,1,.20*a); c.set_line_width(2.5); c.stroke(); txt(c,s,X+30,156,34,WHT,a,'l',0,'Bold'); txt(c,f'{k}/5',X+L+62,156,34,YEL,a,'l',0)
def ring(c,x,y,r,t,col=RED,a=1,n=2):      # target ring: turning dashes and a pulse that runs out
    if a<=0: return
    c.set_line_cap(1); c.set_dash([r*.52,r*.27],-t*r*1.1); c.new_path(); c.arc(x,y,r,0,7); c.set_line_width(9); c.set_source_rgba(0,0,0,.45*a); c.stroke_preserve(); c.set_line_width(6); c.set_source_rgba(*col,a); c.stroke(); c.set_dash([])
    for k in range(n): u=(t*.9+k/n)%1; c.new_path(); c.arc(x,y,r*(1+.75*u),0,7); c.set_line_width(5*(1-u)+.5); c.set_source_rgba(*col,.7*(1-u)*a); c.stroke()
def gauge(c,p,a,lab,t,y=1392,col=None):      # how much room blood has
    if a<=0: return
    col=col or tuple(lerp(q,g,sm(p,.15,.8)) for q,g in zip(RED,GRN)); card(c,150,y,780,150,a); txt(c,lab,190,y+56,38,WHT,a,'l',0,'Bold'); bar(c,190,y+84,700,34,p,col,a)

def ico_phone(c,x,y,s,ta,a=1,num='911'):      # ringing phone
    if a<=0: return
    c.save(); c.translate(x,y); c.rotate(math.radians(5*math.sin(ta*34)*max(0,math.sin(ta*5)))); c.scale(s,s)
    for k in range(3): u=(ta*1.3+k/3)%1; rr(c,-.27-.22*u,-.5-.22*u,.54+.44*u,1.+.44*u,.12+.2*u); c.set_source_rgba(1,.27,.22,.55*(1-u)*a); c.set_line_width(.018); c.stroke()
    rr(c,-.27,-.5,.54,1.,.085); c.set_source_rgba(.05,.06,.09,a); c.fill_preserve(); c.set_source_rgba(.75,.79,.86,a); c.set_line_width(.022); c.stroke(); rr(c,-.235,-.455,.47,.91,.055); c.set_source_rgba(.10,.13,.20,a); c.fill(); txt(c,num,0,-.12,.215,WHT,a,'c',0); txt(c,'EMERGENCY',0,-.02,.062,(.75,.80,.88),a,'c',0,'Bold'); c.arc(0,.25,.125,0,7); c.set_source_rgba(.13,.78,.36,a); c.fill()
    c.save(); c.translate(0,.25); c.rotate(math.radians(-45)); c.new_path(); c.arc(0,.035,.075,math.radians(200),math.radians(340)); c.set_line_width(.036); c.set_line_cap(1); c.set_source_rgba(1,1,1,a); c.stroke(); c.restore(); c.restore()
def ico_person(c,x,y,s,col=WHT,a=1):      # simple figure
    c.set_source_rgba(*col,a); c.new_path(); c.arc(x,y-s*.36,s*.15,0,7); c.fill(); rr(c,x-s*.21,y-s*.17,s*.42,s*.66,s*.17); c.fill()
def ico_save(c,x,y,s,a=1,fill=0.,col=YEL):      # bookmark
    c.new_path(); c.move_to(x-s*.30,y-s*.42); c.line_to(x+s*.30,y-s*.42); c.line_to(x+s*.30,y+s*.44); c.line_to(x,y+s*.18); c.line_to(x-s*.30,y+s*.44); c.close_path(); c.set_line_join(1); c.set_source_rgba(0,0,0,.45*a); c.set_line_width(s*.17); c.stroke_preserve(); c.set_source_rgba(*col,fill*a); c.fill_preserve(); c.set_source_rgba(*(col if fill>.5 else WHT),a); c.set_line_width(s*.09); c.stroke()
def yesno(c,y,ta,t0,sz=84):      # two big answer buttons that take turns to pulse
    for k,(s,col) in enumerate((('YES',(.10,.72,.36)),('NO',(.93,.20,.24)))):
        q=(ta-t0-k*.16)/.24
        if q<=0: continue
        z=back(q)*(1+.05*math.sin(ta*6+k*math.pi)); c.save(); c.translate(W/2+(-1,1)[k]*215,y); c.scale(z,z); rr(c,-170,-78,340,156,78); c.set_source_rgba(*col,1); c.fill_preserve(); c.set_source_rgba(1,1,1,.95); c.set_line_width(7); c.stroke(); txt(c,s,0,sz*.35,sz,WHT,1,'c',0); c.restore()
def shield(c,x,y,s,a=1,col=(.10,.46,1)):      # badge of the person who knows
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(s*back(a),s*back(a))
    for k,(z,co) in enumerate(((1.12,(1,1,1)),(1.0,col))): c.new_path(); c.move_to(0,-.52*z); c.curve_to(.18*z,-.42*z,.34*z,-.40*z,.44*z,-.40*z); c.curve_to(.46*z,.10*z,.30*z,.40*z,0,.56*z); c.curve_to(-.30*z,.40*z,-.46*z,.10*z,-.44*z,-.40*z); c.curve_to(-.34*z,-.40*z,-.18*z,-.42*z,0,-.52*z); c.close_path(); c.set_source_rgba(*co,1); c.fill()
    heart(c,0,.02,.50,WHT,1,0); c.restore()
