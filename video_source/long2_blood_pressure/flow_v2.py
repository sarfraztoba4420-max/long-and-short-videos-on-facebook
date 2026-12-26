import cv2,numpy as np
_g={}; LAST=0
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
def mid(a,b,u=.5):      # in-between frame from dense optical flow in both directions
    ga,gb=(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in(a,b)); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(ga,gb,None); g=d.calc(gb,ga,None); h,w=ga.shape; Y,X=_grid(h,w)
    def cons(f,g): q=cv2.remap(g,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return np.exp(-np.linalg.norm(f+q,axis=2)/1.5)
    ca,cb=cons(f,g),cons(g,f); f=_glob(f,ca,X,Y); g=_glob(g,cb,X,Y)
    ax,ay=X-u*f[...,0],Y-u*f[...,1]; bx,by=X-(1-u)*g[...,0],Y-(1-u)*g[...,1]
    A=cv2.remap(a,ax,ay,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); B=cv2.remap(b,bx,by,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    ins=lambda x,y:np.clip(np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))+1.5,0,1)
    # lean on whichever picture really contains this spot and whose flow is self-consistent
    wa=(cv2.GaussianBlur(ca,(0,0),2)*(1-u)+1e-3)*(ins(ax,ay)+1e-4); wb=(cv2.GaussianBlur(cb,(0,0),2)*u+1e-3)*(ins(bx,by)+1e-4); return np.clip((A*wa[...,None]+B*wb[...,None])/(wa+wb)[...,None],0,255).astype(np.uint8)
