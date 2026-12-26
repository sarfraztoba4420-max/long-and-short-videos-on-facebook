# sheet.py <video> [from] [to] : both test pictures of each shot side by side, labelled
import sys,glob,cv2,numpy as np,json
v=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 99; T=json.load(open('timeline.json')); H=430 if v not in('fat','sugar') else 230; per=10 if H==430 else 8; L=[]
for x in [x for x in T['shots'] if x['video']==v][a:b]:
    for f in sorted(glob.glob(f"pv/{x['name']}/*.png")): m=cv2.imread(f); m=cv2.resize(m,(round(m.shape[1]*H/m.shape[0]),H),interpolation=cv2.INTER_AREA); cv2.putText(m,x['name']+' '+f[-8:-4],(4,16),0,.5,(0,255,255),1,cv2.LINE_AA); L.append(m)
per=8 if H==430 else 6
rows=[np.hstack(L[i:i+per]+[np.zeros_like(L[0])]*(per-len(L[i:i+per]))) for i in range(0,len(L),per)]; cv2.imwrite(f'sheet_{v}.png',np.vstack(rows)); print(len(L))
