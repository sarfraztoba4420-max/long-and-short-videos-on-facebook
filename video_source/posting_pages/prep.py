import json,os,subprocess as sp,re
Y='/home/user/YouTube_Pilot/'; N=json.load(open(Y+'Posting_Texts/night_assets.json')); D={x['key']:x for x in json.load(open(Y+'Posting_Texts/remake_dec.json'))}
print({k:v['cover'] for k,v in D.items()})
def ms(c): 
    c=float(c); return c if c>50 else c*1000
J='Shorts_3D/Remake_Jan/'; O=[(3,'key',None),(4,'lpa',None),(5,'stk',None),(6,'cig','01_Last_Cigarette'),(7,'slp','03_Four_Hours_Of_Sleep'),(8,'nrg','05_Energy_Drink'),(9,'sit','06_Sitting_8_Hours'),(10,'sod','08_Can_Of_Soda'),(11,'stn','10_Stent_Through_The_Wrist'),(12,'clo','11_Pulling_Out_A_Stroke_Clot'),(13,'hol','12_Hole_In_The_Heart'),(14,'val','13_New_Heart_Valve'),(15,'pac','15_Tiny_Pacemaker')]
old={6:'06_1_Last_Cigarette',7:'07_2_Four_Hours_Of_Sleep',8:'08_3_Energy_Drink_60_Minutes',9:'09_4_Sitting_8_Hours',10:'10_5_One_Can_Of_Soda',11:'11_1_Heart_Stent',12:'12_2_Stroke_Clot_Removal',13:'13_3_Hole_In_The_Heart',14:'14_4_New_Heart_Valve',15:'15_5_Tiny_Pacemaker',3:'03_Prediabetes',4:'04_Cholesterol',5:'05_Stroke'}
M={}
for n,k,f in O:
    p=Y+(J+f if f else 'Shorts_3D/Remake_Dec/'+D[k]['file'])+'.mp4'; c=ms(N[k]['cover_ms'] if k in N else D[k]['cover'])
    b=open(p,'rb').read(); ps=[]
    for i in range(0,len(b),33500000):
        o=f'p/{k}_{i//33500000}.mp4'; open(o,'wb').write(b[i:i+33500000]); ps.append([o,len(b[i:i+33500000])])
    cov=f'img/{old[n]}_cover.jpg'
    sp.run(['ffmpeg','-v','error','-y','-ss',str(c/1000),'-i',p,'-frames:v','1','-q:v','3',cov],check=True)
    sp.run(['ffmpeg','-v','error','-y','-i',cov,'-vf','scale=270:-2','-q:v','4',f't/s{n}.jpg'],check=True)
    M[n]=dict(k=k,parts=ps,size=len(b),cover=cov); print(n,k,c,ps,os.path.getsize(cov),os.path.getsize(f't/s{n}.jpg'))
json.dump(M,open('m.json','w'))
