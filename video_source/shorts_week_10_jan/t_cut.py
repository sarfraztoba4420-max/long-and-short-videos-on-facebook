exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/hcut.py').read())
mode=os.environ['MODE']; H=CutHeart(mode); hlights(); BG.inputs['Color'].default_value=(.006,.022,.040,1); sc.cycles.max_bounces=3
z=float(os.environ.get('Z','1')); tg=[float(v) for v in os.environ.get('TG','0,0,0').split(',')]
H.pose(float(os.environ.get('SQ','0')),0,float(os.environ.get('OP','0'))); aim((tg[0]+.6,-13/z,tg[2]+.8),tg,60)
sc.render.filepath=os.environ['OUTP']; t0=time.time(); bpy.ops.render.render(write_still=True); print('s',round(time.time()-t0,1))

if os.environ.get('GRID'):
    import cv2; p=os.environ['OUTP']; im=cv2.imread(p); h,w_=im.shape[:2]
    for k in range(-16,17):
        a=k*.25; c=(0,255,255) if k%4==0 else (90,140,90)
        for A,B in(((a,-.03,-4),(a,-.03,3)),((-3,-.03,a),(3,-.03,a))): x0,y0,_=proj(A); x1,y1,_=proj(B); cv2.line(im,(int(x0*w_),int(y0*h)),(int(x1*w_),int(y1*h)),c,1)
        if k%2==0: x0,y0,_=proj((a,-.03,tg[2])); cv2.putText(im,f'{a:g}',(int(x0*w_)+2,14),0,.42,(255,255,255),1); x0,y0,_=proj((tg[0],-.03,a)); cv2.putText(im,f'{a:g}',(2,int(y0*h)-2),0,.42,(255,255,255),1)
    cv2.imwrite(p,im)
