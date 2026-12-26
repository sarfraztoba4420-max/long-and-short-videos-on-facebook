# size, length, sound, full decode and a picture sheet for one tall video
import subprocess,sys,cv2,numpy as np,os
f=sys.argv[1]; o=sys.argv[2]; d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout); e=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f,'-map','0:a','-f','null','-'],capture_output=True,text=True).stderr
v=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,nb_frames,color_space','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip(); s=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=s[s.rindex('Summary'):]
im=[]
for t in list(np.linspace(1,d-1.2,9))+[d-.15]:
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=216:384','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; im.append(np.frombuffer(r,np.uint8).reshape(384,216,3) if len(r)==384*216*3 else np.zeros((384,216,3),np.uint8))
cv2.imwrite(o,np.hstack(im)); print(os.path.basename(f),os.path.getsize(f),round(d,2),v,'sound errors:',e[:80] or 'none',' '.join(l.strip() for l in s.splitlines() if 'I:' in l or 'Peak:' in l))
