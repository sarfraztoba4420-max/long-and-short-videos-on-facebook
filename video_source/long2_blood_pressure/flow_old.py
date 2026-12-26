import cv2,numpy as np
def mid(a,b,u=.5,_c={}):      # in-between frame from dense optical flow in both directions
    ga,gb=(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in(a,b)); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(ga,gb,None); g=d.calc(gb,ga,None); h,w=ga.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    A=cv2.remap(a,X-u*f[...,0],Y-u*f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); B=cv2.remap(b,X-(1-u)*g[...,0],Y-(1-u)*g[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    # where the two warps disagree (something was uncovered) lean on whichever flow is self-consistent
    def cons(f,g): q=cv2.remap(g,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return np.exp(-np.linalg.norm(f+q,axis=2)/1.5)
    wa=cv2.GaussianBlur(cons(f,g),(0,0),2)*(1-u)+1e-3; wb=cv2.GaussianBlur(cons(g,f),(0,0),2)*u+1e-3; return np.clip((A*wa[...,None]+B*wb[...,None])/(wa+wb)[...,None],0,255).astype(np.uint8)
