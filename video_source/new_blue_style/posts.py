import json
AN="3D anatomy, modified: HuBMAP Human Reference Atlas and BodyParts3D (DBCLS), both CC BY 4.0."
def sh(key,n,file,day,dn,title,hook_yt,hook_ig,bul,warn,talk,fol_yt,fol,src,tags,tt):
    yt=f"{hook_yt}\n\n"+'\n'.join(bul)+f"\n\n⚠️ {warn}\n\n💬 {talk}\n🔔 {fol_yt}\n\nMade by an MBBS student. Educational only, not medical advice.\nSources: {src}\n{AN}\n\n{tags} #shorts"
    ig=f"{hook_ig}\n\n"+'\n'.join(bul)+f"\n\n⚠️ {warn}\n\n💬 {talk}\n➕ {fol}\n\nSources: {src}. Educational only, not medical advice.\n{AN}\n\n{tags} #medicalanimation"
    t=f"{tt} {talk} {fol} Sources: {src}. Educational only, not medical advice. {AN} {tags} #learnontiktok"
    return dict(key=key,n=n,file=file,day=day,dn=dn,title=title,yt=yt,ig=ig,tt=t)
P=[
sh('sock','Sock marks','1_Sock_Marks','2027-01-17','Sun 17 Jan',"Your Sock Marks Could Be a Warning From Your Heart 🧦🫀 #shorts",
"Deep sock marks every evening? Press your thumb into your shin. If it leaves a dent, that's not fat. It's water. 🧦","Deep sock marks? Do this 5-second thumb test. 🧦👇",
["👍 Press your shin with your thumb for about 5 seconds, then let go","🕳️ A dent that stays is called pitting edema: water sitting under the skin","🫀 A weak heart can cause it. So can weak leg veins, kidney or liver problems, some medicines, pregnancy, or a long day on your feet","✅ Most sock marks are harmless. A dent that stays, or swelling that keeps coming back, needs a doctor"],
"Swelling with shortness of breath or chest pain: call 911. One leg suddenly swollen, warm and painful: get seen today.",
"Did you just press your leg? Comment DENT or NO DENT.","Subscribe. You can now read a sign most people hide under a sock, and the next one is already coming.","Follow for the next sign. You can now read one that most people hide under a sock.",
"Cleveland Clinic; Mayo Clinic","#swollenlegs #hearthealth #heartfailure #edema","Deep sock marks? Press your shin with your thumb. If a dent stays, that's water, not fat. 🧦 Most marks are harmless, but a dent that stays needs a doctor. Short of breath too? Call 911."),
sh('stand','Dizzy when you stand','2_Dizzy_When_You_Stand','2027-01-18','Mon 18 Jan',"Why You Get Dizzy When You Stand Up Too Fast 😵‍💫 #shorts",
"You stand up and the world goes black for a second. Here's what is happening inside you. 😵‍💫","You stand up, and everything goes black. Here's why. 😵‍💫",
["⬇️ Gravity pulls about a pint of blood down into your legs and belly","🧠 Your brain, at the very top, runs low","🚨 Pressure sensors in your neck fire. Your heart speeds up and your blood vessels tighten","💡 Blood climbs back up, and the lights come on"],
"If it keeps happening, or you faint, get it checked. It can be dehydration, a medicine, or your heart. Fainting with chest pain or trouble breathing: call 911.",
"Does this happen to you in the morning, after a hot shower, or both?","Subscribe to see what else your body does for you without saying a word.","Follow to see what else your body does for you without saying a word.",
"StatPearls (NCBI); Harvard Health","#dizziness #bloodpressure #hearthealth #healthtips","You stand up, and everything goes black. Gravity just pulled about a pint of blood down, and your body has seconds to fix it. 😵‍💫 Keeps happening, or you faint? Get it checked."),
sh('cut','Inside a paper cut','3_Inside_A_Paper_Cut','2027-01-19','Tue 19 Jan',"What Happens Inside a Paper Cut (Then It Gets Dark) 🩸 #shorts",
"You got a paper cut, and a tiny army is already moving. But the same army can stop your heart. 🩸","Inside a paper cut. Wait for the dark side. 🩸",
["1️⃣ The broken vessel squeezes itself tighter","2️⃣ Platelets rush in, grow arms and grab each other","3️⃣ Sticky threads called fibrin weave a net over the hole","🫀 When a plaque cracks open in a heart artery, your body builds the same kind of clot. There, it can block the blood: a heart attack"],
"Chest pressure, pain in the arm, jaw or back, cold sweat, trouble breathing: call 911. Don't wait.",
"Did you know a finger cut and a heart attack use the same clot? YES or NO?","Subscribe for the next twist inside your body.","Follow for the next twist inside your body.",
"National Heart, Lung, and Blood Institute; MedlinePlus","#bloodclot #heartattack #hearthealth #humanbody","Inside a paper cut, a tiny army builds a net in minutes. Then watch the same clot do something terrible in the heart. 🩸 Chest pressure? Call 911."),
sh('vein','Varicose veins','4_Varicose_Veins','2027-01-20','Wed 20 Jan',"This Is Why Your Veins Bulge: a Tiny Broken Door 🦵 #shorts",
"This vein is bulging because a tiny door inside it is broken. 🦵","A bulging vein is a broken door. Look inside. 🦵",
["🚪 Leg veins are lined with one-way doors that stop blood from falling back down","🦵 With every step, your calf squeezes the vein and pushes blood up","💥 When a door gets weak, blood pools, the wall stretches, and the vein twists","🚶 Walking helps. So does putting your legs up"],
"If one leg turns swollen, warm and painful, call a doctor today. It could be a clot. With chest pain or trouble breathing, call 911.",
"Who in your family has these veins? Send them this.","Subscribe for the next layer. You just saw what's under your own skin.","Follow for the next layer. You just saw what's under your own skin.",
"National Heart, Lung, and Blood Institute; UCHealth; Mayo Clinic","#varicoseveins #veins #leghealth #circulation","A bulging vein is a broken one-way door. Look inside. 🦵 Walking helps, and so does putting your legs up. One leg swollen, warm and painful? Call a doctor today."),
sh('skip','Skipped heartbeat','5_Skipped_Heartbeat','2027-01-22','Fri 22 Jan',"Why Your Heart Skips a Beat (It Actually Didn't) 💓 #shorts",
"Your heart just skipped a beat. Except, it didn't. 💓","That skipped heartbeat? It didn't skip. 💓",
["⚡ A spot lower in the heart fires too early","🤏 The heart squeezes before it's full, so that beat is too weak to feel","⏸️ A pause follows, and the heart fills with extra blood","👊 The next beat lands like a punch. That's the thump you feel","☕ Stress, caffeine, nicotine and alcohol can all set it off"],
"Once in a while it's usually harmless. If it happens often, ask your doctor. With fainting, chest pain or trouble breathing, call 911.",
"When do you feel it: coffee, stress, or lying in bed?","Subscribe and stay one beat ahead. Most people just get scared. You know the reason.","Follow and stay one beat ahead. Most people just get scared. You know the reason.",
"Mayo Clinic; MSD Manual","#palpitations #hearthealth #heartbeat #cardiology","That skipped heartbeat? It didn't skip. It came early, and the next one hit like a punch. 💓 Usually harmless once in a while. Fainting, chest pain or trouble breathing? Call 911."),
]
END="Made by an MBBS student. Education only, not medical advice."
fat_yt=f"""There are two kinds of belly fat, and the one you can't pinch is the dangerous one. Watch it shrink from the inside in 3D, and see where the fat really goes. (Even most doctors, dietitians and trainers in one survey got that wrong.)

Before you watch: where do YOU think burned fat goes? Comment your guess. 👇

INSIDE THIS VIDEO
0:00 The belly fat you can't pinch
0:14 Two kinds of fat
0:27 What hidden fat does to your body
0:42 4 hours of sleep, 2 weeks
0:55 The tape measure test
1:12 What unlocks your fat cells
1:37 Why week one can fool you
1:57 The catch, and where fat really goes
2:22 What works (not crunches)
2:35 A goal that cut diabetes risk 58%
2:49 Your 30 day challenge

THE TAPE MEASURE TEST
• Wrap it around your waist, just above your hip bones, and breathe out
• Higher risk: over 40 inches for men, over 35 inches for women
• If your family is Asian, the danger can start lower: about 35.5 inches for men, 31.5 inches for women

WHAT WORKS
• Eat a little less, move a little more
• Walk fast for 30 minutes, 5 days a week
• Lift something heavy twice a week
• Swap sugary drinks for water, and protect your sleep

Pregnant, under 18, taking medicine for diabetes, or you've had an eating disorder? Talk to your doctor before you try to lose weight.

GOOD TO KNOW
• The sleep study was small: 12 healthy adults.
• The survey asked 150 doctors, dietitians and trainers.
• The 58% result came from people at high risk of type 2 diabetes who aimed to lose 7% of their weight and moved at least 150 minutes a week.

Subscribe, because next we chase sugar through your whole body.

{END}

SOURCES
Where fat goes, BMJ 2014: https://pubmed.ncbi.nlm.nih.gov/25516540/
Sleep and hidden belly fat, Mayo Clinic: https://newsnetwork.mayoclinic.org/discussion/lack-of-sleep-increases-unhealthy-abdominal-fat/
Liver fat and eating less: https://pmc.ncbi.nlm.nih.gov/articles/PMC4016916/
Diabetes Prevention Program, NIDDK: https://www.niddk.nih.gov/about-niddk/research-areas/diabetes/diabetes-prevention-program-dpp
Waist size and risk, NHLBI: https://www.nhlbi.nih.gov/health/heart-healthy-living/healthy-weight
Waist size in different groups, Harvard: https://www.hsph.harvard.edu/obesity-prevention-source/waist-circumference-guidelines-for-different-ethnic-groups/

{AN} https://creativecommons.org/licenses/by/4.0/
Animations are illustrations, not to scale.

#bellyfat #weightloss #visceralfat"""
def soc(x,tag): return x+tag
fat_c=f"""There are two kinds of belly fat. The one you can't pinch is the dangerous one. 📏

🤏 The soft layer you can pinch sits under your skin
🫀 The hidden kind wraps around your liver, stomach and intestines
📏 Higher risk: waist over 40 inches for men, over 35 for women (lower if your family is Asian)
🫁 And when you burn fat, most of it leaves through your breath

💬 Where did you think burned fat goes? Be honest.
📤 Send this to the person doing 100 crunches a day.
➕ You just saw something no mirror will ever show you. Follow, because next we chase sugar through your whole body.

{END}
Sources: BMJ 2014; Mayo Clinic 2022; NIDDK; NHLBI
{AN}

"""
sug_yt=f"""Your blood sugar can be high for years, and you may not feel a thing. In this 3D journey we follow sugar from one normal meal to your eyes, heart, kidneys and feet, then show you how to push it back down.

1 in 4 American adults with diabetes doesn't know they have it. When was your last A1C test? 👇

FOLLOW THE SUGAR
0:00 High for years, no symptoms
0:16 From your plate to your blood
0:27 When insulin's locks stop working
0:42 Did one dessert do this?
1:04 Stop 1: your eyes
1:15 Stop 2: your heart
1:25 Stop 3: your kidneys
1:39 Stop 4: your feet
1:56 The good news
2:11 Push the number down today
2:37 Can type 2 go into remission?
2:52 Warning signs

A1C, IN SIMPLE NUMBERS
• Below 5.7%: normal
• 5.7% to 6.4%: prediabetes
• 6.5% or higher: can mean diabetes (your doctor usually confirms it with a second test)

START TODAY
• Walk for 10 minutes after you eat
• Vegetables and protein first, bread last
• Protect your sleep
• Take the medicine your doctor gives you, and don't stop it on your own

Get help the same day for: very thirsty and peeing a lot with vomiting, belly pain, fast breathing or confusion. Call 911 if someone is confused or can't stay awake.

GOOD TO KNOW
• The 37% result comes from a long study that shows a link (UKPDS).
• In the DiRECT trial, 46% of people in the weight loss group were in remission at one year. They had medical support, and it lasted best for those who kept the weight off.
• Type 1 diabetes is different. It always needs insulin.

Send this to the one person in your family who skips checkups. Subscribe, and keep the front-row seat.

{END}

SOURCES
Diabetes statistics, CDC: https://www.cdc.gov/diabetes/php/data-research/index.html
Preventing complications, CDC: https://www.cdc.gov/diabetes/hcp/clinical-guidance/prevent-complications.html
A1C and complications, UKPDS 35, BMJ 2000: https://pubmed.ncbi.nlm.nih.gov/10938048/
Remission, DiRECT, Lancet 2018: https://pubmed.ncbi.nlm.nih.gov/29221645/
Walking after meals, Diabetologia 2016: https://pubmed.ncbi.nlm.nih.gov/27747394/

{AN} https://creativecommons.org/licenses/by/4.0/
Animations are illustrations, not to scale.

#bloodsugar #diabetes #prediabetes"""
sug_c=f"""Your blood sugar can be high for years, and you may not feel a thing. 🍬 Follow it through the body, in 3D.

👁️ Stop 1: your eyes
🫀 Stop 2: your heart
🫘 Stop 3: your kidneys
🦶 Stop 4: your feet
✅ Then: how to push the number down, starting with a 10-minute walk after you eat

🩸 A1C: below 5.7 is normal, 5.7 to 6.4 is prediabetes, 6.5 or higher can mean diabetes

💬 When was your last A1C test? This year, years ago, or never?
📤 Send this to the one person in your family who skips checkups.
➕ Not everyone will look inside their own body. You just did. Follow, and keep the front-row seat.

{END} Never stop a medicine on your own.
Sources: CDC; UKPDS 35 (BMJ 2000); DiRECT (Lancet 2018); Diabetologia 2016
{AN}

"""
P+=[dict(key='fat',n='Where belly fat goes',file='7_Where_Belly_Fat_Goes',day='2027-01-21',dn='Thu 21 Jan',title="Where Belly Fat Really Goes (Most Doctors Got This Wrong)",yt=fat_yt,ig=fat_c+"#bellyfat #weightloss #visceralfat #medicalanimation",tt=fat_c+"#bellyfat #weightloss #visceralfat #learnontiktok"),
dict(key='sugar',n='High blood sugar',file='8_High_Blood_Sugar',day='2027-01-23',dn='Sat 23 Jan',title="What High Blood Sugar Does to Your Body, From Eyes to Toes",yt=sug_yt,ig=sug_c+"#bloodsugar #diabetes #prediabetes #medicalanimation",tt=sug_c+"#bloodsugar #diabetes #prediabetes #learnontiktok")]
json.dump(P,open('posts.json','w'),ensure_ascii=False,indent=1)
for p in P: print(p['key'],len(p['title']),len(p['yt'].encode()),len(p['ig']),len(p['tt']),p['ig'].count('#'))
