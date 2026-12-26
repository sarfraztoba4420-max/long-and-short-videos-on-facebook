import subprocess,sys,cv2,numpy as np
O='/home/user/YouTube_Pilot/TikTok_Long/'; F={'1':('1_Heart_Attack_TikTok_upload.mp4',[3,8,105,118,134,152,166,236,262,300]),'2':('2_Blood_Pressure_TikTok_upload.mp4',[2,5,9,18,60,110,180,196,205,272]),'3':('3_24_Hours_TikTok_upload.mp4',[2,6,12,45,75,90,150,190,215,250]),'4':('4_Walk_30_Minutes_TikTok.mp4',[3,8,14,32,52,60,88,112,170,180])}
k=sys.argv[1]; f,T=F[k]; im=[]
for t in T:
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',O+f,'-frames:v','1','-vf','scale=240:426','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; a=np.frombuffer(r,np.uint8).reshape(426,240,3).copy()[70:290]; cv2.putText(a,str(t),(4,212),0,.6,(0,255,0),2); im.append(a)
cv2.imwrite(f'cov{k}.png',np.hstack(im))
