import json
C="heart health,medical animation,3d animation,human body,health explained"
A="how your body works,anatomy"
T={
"Short 1: Heart attack":"heart attack,what happens during a heart attack,heart attack symptoms,heart attack animation,blocked artery,plaque rupture,blood clot,heart attack warning signs,heart disease,call 911",
"Short 2: Blood pressure 180/120":"blood pressure 180/120,hypertensive crisis,high blood pressure,hypertension,dangerous blood pressure,high blood pressure symptoms,when to call 911,blood pressure reading,stroke warning signs",
"Short 3: Prediabetes":"prediabetes,prediabetes symptoms,prediabetes reversal,a1c,a1c test,blood sugar,insulin resistance,type 2 diabetes,diabetes prevention,high blood sugar",
"Short 4: Cholesterol test":"cholesterol,lp(a),lipoprotein a,cholesterol test,ldl cholesterol,high cholesterol,heart disease risk,cholesterol guidelines 2026,apob,lipid panel",
"Short 5: Stroke: BE FAST":"stroke,be fast,stroke symptoms,stroke warning signs,signs of stroke,stroke awareness,brain health,face drooping,arm weakness,call 911",
"Short 6: Your last cigarette":"quit smoking,what happens when you quit smoking,quit smoking timeline,last cigarette,smoking effects,lungs after quitting smoking,nicotine,benefits of quitting smoking,stop smoking",
"Short 7: 4 hours of sleep":"4 hours of sleep,sleep deprivation,lack of sleep,what happens when you don't sleep,sleep and heart health,sleep and blood pressure,how much sleep do i need,poor sleep effects",
"Short 8: Energy drink, 60 minutes":"energy drink,what energy drinks do to your body,energy drink effects,caffeine,caffeine effects,energy drinks and heart,how much caffeine is safe,blood pressure,energy drink side effects",
"Short 9: Sitting 8 hours":"sitting all day,sitting 8 hours a day,effects of sitting too long,sitting disease,desk job health,prolonged sitting,blood sugar,walk every 30 minutes,blood clot",
"Short 10: One can of soda":"soda,what soda does to your body,sugar,added sugar,can of soda,sugar and liver,fatty liver,blood sugar spike,insulin,sugary drinks",
"Short 11: Stent":"stent,how a stent works,heart stent,angioplasty,blocked artery,coronary artery disease,heart attack treatment,stent procedure,stent animation,cardiology",
"Short 12: Stroke clot removal":"stroke,thrombectomy,mechanical thrombectomy,stroke treatment,brain clot removal,blood clot in brain,stroke symptoms,be fast,how doctors remove a clot,neurology",
"Short 13: Hole in the heart":"hole in the heart,atrial septal defect,asd,asd closure,congenital heart defect,heart defect,hole in heart repair,heart procedure,heart murmur,cardiology",
"Short 14: New heart valve":"heart valve replacement,tavr,tavi,aortic stenosis,new heart valve,aortic valve,valve replacement without open heart surgery,heart valve animation,cardiology",
"Short 15: Tiny pacemaker":"pacemaker,leadless pacemaker,tiny pacemaker,smallest pacemaker,how a pacemaker works,slow heartbeat,bradycardia,heart rhythm,heart block,cardiology",
"Short 16: Sock marks":"sock marks,swollen legs,swollen ankles,pitting edema,edema,leg swelling,heart failure signs,heart failure symptoms,fluid retention,swollen feet",
"Short 17: Dizzy when you stand":"dizzy when standing up,dizziness,lightheaded when standing,orthostatic hypotension,low blood pressure,head rush,why do i get dizzy,seeing black when standing up,dehydration,fainting",
"Short 18: Inside a paper cut":"paper cut,how blood clots,blood clotting,platelets,fibrin,how a cut heals,wound healing,blood clot animation,heart attack,plaque rupture",
"Short 19: Varicose veins":"varicose veins,varicose veins causes,why veins bulge,vein valves,spider veins,leg veins,poor circulation,venous insufficiency,dvt,leg pain",
"Short 20: Skipped heartbeat":"heart skips a beat,skipped heartbeat,heart palpitations,palpitations,pvc heart,premature ventricular contractions,irregular heartbeat,ectopic beats,heart flutter,heart thump",
"Long 1: Heart attack, minute by minute":"heart attack,heart attack minute by minute,what happens during a heart attack,heart attack symptoms,heart attack symptoms in women,heart attack warning signs,blocked artery,heart attack animation,heart attack treatment,time is muscle",
"Long 2: 6 blood pressure mistakes":"blood pressure,how to check blood pressure at home,blood pressure mistakes,high blood pressure,hypertension,blood pressure monitor,correct blood pressure reading,normal blood pressure,blood pressure cuff,lower blood pressure",
"Long 3: 24 hours inside your body":"24 hours inside your body,what your body does in a day,circadian rhythm,body clock,inside the human body,cortisol,melatonin,sleep,blood pressure in the morning,digestion",
"Long 4: Walk 30 minutes a day":"walking,walking 30 minutes a day,benefits of walking,what happens when you walk every day,walking for heart health,walking for weight loss,lower blood pressure,blood sugar,daily walk,exercise benefits",
"Long 5: 30 days without alcohol":"30 days without alcohol,quit drinking,dry january,what happens when you stop drinking,no alcohol for 30 days,alcohol and liver,fatty liver,alcohol withdrawal,benefits of quitting alcohol,sober",
"Long 6: Your arteries at every age":"arteries,clogged arteries,atherosclerosis,arteries by age,plaque buildup,heart disease,cholesterol,prevent heart disease,artery plaque,coronary artery disease",
"Long 7: Where belly fat goes":"belly fat,visceral fat,how to lose belly fat,where does fat go when you lose weight,weight loss,belly fat loss,fat burning,visceral fat explained,waist size,fatty liver",
"Long 8: High blood sugar":"high blood sugar,blood sugar,diabetes,type 2 diabetes,prediabetes,diabetes symptoms,what high blood sugar does to your body,a1c,insulin resistance,lower blood sugar"}
# YouTube counts commas, and two quote marks for each tag that has a space
size=lambda s: sum(len(t)+(2 if ' ' in t else 0) for t in s.split(','))+s.count(',')
R={}
for k,v in T.items():
    L=v.split(',')
    for x in(C+','+A).split(','):
        if x not in L and size(','.join(L+[x]))<=480: L.append(x)
    s=','.join(L); assert len(set(L))==len(L); R[k]=s.replace(',',', '); print(size(s),len(L),k)
json.dump(R,open('tags.json','w'),indent=1)
open('/home/user/YouTube_Pilot/YouTube_Tags.md','w').write('# YouTube tags for every video\n\nCopy one block. In YouTube Studio open the video, tap Details, then Show more, and paste it in the Tags box.\n\n'+'\n\n'.join(f'## {k}\n\n```\n{v}\n```' for k,v in R.items())+'\n')
