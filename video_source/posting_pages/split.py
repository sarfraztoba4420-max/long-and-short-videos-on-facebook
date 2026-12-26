import json,os
Y='/home/user/YouTube_Pilot/';W='Week1/';T='Shorts_3D/';L='LongForm/';K='TikTok_Long/'
F={'s1':W+'1_Heart_Attack','s2':W+'2_Blood_Pressure','s3':W+'3_Prediabetes','s4':W+'4_Cholesterol_2026','s5':W+'5_Stroke_BE_FAST','s6':T+'1_Last_Cigarette','s7':T+'2_Four_Hours_Of_Sleep','s8':T+'3_Energy_Drink_60_Minutes','s9':T+'4_Sitting_8_Hours','s10':T+'5_One_Can_Of_Soda','s11':T+'1_Heart_Stent','s12':T+'2_Stroke_Clot_Removal','s13':T+'3_Hole_In_The_Heart','s14':T+'4_New_Heart_Valve','s15':T+'5_Tiny_Pacemaker',
'l1w':L+'1_Heart_Attack_FINAL_1080p','l2w':L+'2_High_Blood_Pressure_3D_upload','l3w':L+'3_24_Hours_Inside_Your_Body_upload','l4w':L+'4_Walk_30_Minutes_A_Day_upload','l5w':L+'5_30_Days_Without_Alcohol_upload','l6w':L+'6_Your_Arteries_At_Every_Age_upload',
'l1t':K+'1_Heart_Attack_TikTok_upload','l2t':K+'2_Blood_Pressure_TikTok_upload','l3t':K+'3_24_Hours_TikTok_upload','l4t':K+'4_Walk_30_Minutes_TikTok','l5t':K+'5_30_Days_No_Alcohol_TikTok','l6t':K+'6_Your_Arteries_TikTok'}
FILES=['s11','s14','s13','s8','s6','s10','l1t','l2t','l3t']
N=33500000; parts=[]
for k,f in F.items():
    p=Y+f+'.mp4'; s=os.path.getsize(p); src=open(p,'rb'); i=0
    n=-(-s//N)
    while (d:=src.read(N)):
        o=f'parts/{k}_{i}.mp4'; open(o,'wb').write(d); parts.append((o,len(d),'file' if k in FILES else 'asset')); i+=1
json.dump(parts,open('parts.json','w'))
CAP=64*2**20
for kind in('asset','file'):
    P=sorted([p for p in parts if p[2]==kind],key=lambda p:-p[1]); bins=[]
    for o,s,_ in P:
        for b in bins:
            if b[0]+s<=CAP-20000: b[0]+=s;b[1].append(o);break
        else: bins.append([s,[o]])
    print(kind,sum(p[1] for p in P)/1e6,len(bins))
    for b in bins: print('  ',round(b[0]/1e6,1),' '.join(x[6:-4] for x in b[1]))
