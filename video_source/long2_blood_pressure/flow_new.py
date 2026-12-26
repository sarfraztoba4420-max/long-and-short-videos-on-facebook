import cv2,numpy as np
_g={}; LAST=0; _M3=np.float32([[1/3,1/3,1/3]])
def _grid(h,w):
    if (h,w) not in _g:
        Y,X=np.mgrid[0:h,0:w].astype(np.float32); _g[h,w]=(Y,X)
    return _g[h,w]
def _glob(f,c,X,Y):      # whole-camera movement, used near borders where the picture leaves or enters the frame
    s=12; m=c[6::s,6::s]>.5; 
    if m.sum()<60: return f
    P=np.stack([X[6::s,6::s][m],Y[6::s,6::s][m]],1); Q=P+f[6::s,6::s][m]; M,k=cv2.findHomography(P,Q,cv2.RANSAC,2.0)
    if M is None: return f
    global LAST; LAST=float(k.mean())
    if LAST<.90: return f
    h,w=X.shape; d=M[2,0]*X+M[2,1]*Y+M[2,2]; gx=(M[0,0]*X+M[0,1]*Y+M[0,2])/d-X; gy=(M[1,0]*X+M[1,1]*Y+M[1,2])/d-Y
    tx,ty=X+gx,Y+gy; e=np.minimum(np.minimum(tx,w-1-tx),np.minimum(ty,h-1-ty)); a=np.clip((14-e)/12,0,1)*(1-c); a=np.maximum(a,(e<1).astype(np.float32)); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),2)[...,None]
    return (f*(1-a)+np.stack([gx,gy],2)*a).astype(np.float32)
_L=[None,None,None]
def _prep(a,b):        # everything that depends only on the pair of pictures (shared by all in-between moments)
    if _L[0] is a and _L[1] is b: return _L[2]
    ga,gb=(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in(a,b)); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(ga,gb,None); g=d.calc(gb,ga,None); h,w=ga.shape; Y,X=_grid(h,w)
    def cons(f,g): q=cv2.remap(g,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return np.exp(-np.linalg.norm(f+q,axis=2)/1.5)
    ca,cb=cons(f,g),cons(g,f); f=_glob(f,ca,X,Y); g=_glob(g,cb,X,Y)
    H=[f,-g]
    for c,q in((ca,f),(cb,-g)):
        s=8; z=cv2.resize(q,(w//s,h//s),interpolation=cv2.INTER_AREA)
        for ks in(5,): z2=np.dstack([cv2.medianBlur(z[...,0],ks),cv2.medianBlur(z[...,1],ks)]); z2=np.dstack([cv2.medianBlur(z2[...,0],ks),cv2.medianBlur(z2[...,1],ks)]); H.append(cv2.resize(z2,(w,h),interpolation=cv2.INTER_LINEAR))
        k=cv2.resize((c>.6).astype(np.float32),(w//4,h//4),interpolation=cv2.INTER_AREA); q4=cv2.resize(q*(c>.6)[...,None],(w//4,h//4),interpolation=cv2.INTER_AREA)
        for sg in(3,10): n=cv2.GaussianBlur(k,(0,0),sg)+1e-4; H.append(cv2.resize(cv2.GaussianBlur(q4,(0,0),sg)/n[...,None],(w,h),interpolation=cv2.INTER_LINEAR))
    t=12; gm=ca[6::t,6::t]>.5
    if gm.sum()>60:
        P=np.stack([X[6::t,6::t][gm],Y[6::t,6::t][gm]],1); M,_=cv2.findHomography(P,P+f[6::t,6::t][gm],cv2.RANSAC,1.0)
        if M is not None: d_=M[2,0]*X+M[2,1]*Y+M[2,2]; H.append(np.dstack([(M[0,0]*X+M[0,1]*Y+M[0,2])/d_-X,(M[1,0]*X+M[1,1]*Y+M[1,2])/d_-Y]).astype(np.float32))
    _L[:]=[a,b,(f,g,ca,cb,H,X,Y,h,w)]; return _L[2]
def mid(a,b,u=.5):      # in-between frame from dense optical flow in both directions
    f,g,ca,cb,H,X,Y,h,w=_prep(a,b)
    ax,ay=X-u*f[...,0],Y-u*f[...,1]; bx,by=X-(1-u)*g[...,0],Y-(1-u)*g[...,1]
    A=cv2.remap(a,ax,ay,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); B=cv2.remap(b,bx,by,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    ins=lambda x,y:np.clip(np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))+1.5,0,1)
    wa=(cv2.GaussianBlur(ca,(0,0),2)*(1-u)+1e-3)*(ins(ax,ay)+1e-4); wb=(cv2.GaussianBlur(cb,(0,0),2)*u+1e-3)*(ins(bx,by)+1e-4); O=(A*wa[...,None]+B*wb[...,None])/(wa+wb)[...,None]
    # where the two warped pictures disagree, test several possible movements and keep the one that matches in both pictures
    D=np.abs(A-B).mean(2); m=cv2.GaussianBlur(cv2.dilate((cv2.GaussianBlur(D,(0,0),1.2)>7).astype(np.float32),np.ones((9,9),np.uint8)),(0,0),2.5)
    if m.max()<.05: return np.clip(O,0,255).astype(np.uint8)
    # work only on 64 px tiles that need it (48 px core + 8 px margin)
    C,G=48,8; R=[(y,x) for y in range(0,h,C) for x in range(0,w,C) if m[y:y+C,x:x+C].max()>.02]; e64=np.arange(-G,C+G,dtype=np.float32); ty,tx=np.meshgrid(e64,e64,indexing='ij')
    Xs=np.concatenate([tx+x for y,x in R]).clip(0,w-1); Ys=np.concatenate([ty+y for y,x in R]).clip(0,h-1); xi,yi=Xs.astype(np.int32),Ys.astype(np.int32); N=np.zeros(Xs.shape+(3,),np.float32); S=np.zeros(Xs.shape,np.float32)
    for q in H:
        q=q[yi,xi]; x1,y1,x2,y2=Xs-u*q[...,0],Ys-u*q[...,1],Xs+(1-u)*q[...,0],Ys+(1-u)*q[...,1]; L=30000
        Pa=np.concatenate([cv2.remap(a,x1[z:z+L].astype(np.float32),y1[z:z+L].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for z in range(0,len(Xs),L)]).astype(np.float32); Pb=np.concatenate([cv2.remap(b,x2[z:z+L].astype(np.float32),y2[z:z+L].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for z in range(0,len(Xs),L)]).astype(np.float32)
        e=cv2.GaussianBlur(cv2.transform(cv2.absdiff(Pa,Pb),_M3),(7,7),1.6); ia,ib=ins(x1,y1),ins(x2,y2); e=e+(1-np.minimum(ia,ib))*6; k=(cv2.exp((-e/1.5).astype(np.float32))+1e-9); za,zb=((1-u)*(ia+1e-3)).astype(np.float32),(u*(ib+1e-3)).astype(np.float32); N+=((Pa*za[...,None]+Pb*zb[...,None])/(za+zb)[...,None])*k[...,None]; S+=k
    N/=S[...,None]; m=np.clip(m,0,1)[...,None]; T=C+2*G
    for n_,(y,x) in enumerate(R): y2_,x2_=min(h,y+C),min(w,x+C); p=N[n_*T+G:n_*T+G+y2_-y,G:G+x2_-x]; mm=m[y:y2_,x:x2_]; O[y:y2_,x:x2_]=O[y:y2_,x:x2_]*(1-mm)+p*mm
    return np.clip(O,0,255).astype(np.uint8)
