# descriptions, pinned comments and TikTok captions for the two long videos; checks the length limits
import json
R='/tmp/claude-0/s/403302907423/scratchpad/lng/'; O='/home/user/YouTube_Pilot/LongForm/'
def ch(v,L):
    st=json.load(open(R+v+'/timeline.json'))['starts']; st=st if isinstance(st,list) else list(st.values()); return '\n'.join(f'{int(st[k])//60}:{int(st[k])%60:02d} {t}' for k,t in L)
CR='3D anatomy, modified: HuBMAP Human Reference Atlas and BodyParts3D (DBCLS), both CC BY 4.0. https://creativecommons.org/licenses/by/4.0/\nAnimations are illustrations, not to scale.'
V=[dict(v='dry',n=5,file='5_30_Days_Without_Alcohol',when='Thu 14 January 2027, 8:00 PM Pakistan (10 AM New York)',tk='Sat 16 January 2027, 7:00 AM Pakistan (9 PM New York, Fri 15 January)',title='30 Days Without Alcohol: What Happens Inside Your Body',th='30 DAYS NO ALCOHOL / DAY 1 vs DAY 30',
desc='''What happens inside your body when you stop drinking alcohol for 30 days? Watch it in 3D, day by day: your liver, heart, sleep, brain, and even blood signals linked to cancer. If you're doing Dry January, this is what each week is doing for you.

⚠️ IF YOU DRINK HEAVILY EVERY DAY, DON'T STOP SUDDENLY ON YOUR OWN. Alcohol withdrawal can cause seizures and can be fatal. Talk to a doctor first. In the US, the SAMHSA National Helpline is free, private and open 24/7: 1-800-662-4357. In an emergency, call 911.

What day are you on? Put your number in the comments. Day 0 counts. 💛

CHAPTERS
'''+ch('dry',[(0,'Your last drink for 30 days'),(3,'Hour 1: your liver gets to work'),(5,'Day 1: why you wake up thirsty'),(7,'Days 2 and 3: the dangerous part'),(11,'Day 7: your sleep'),(13,'Day 14: the calories you skipped'),(15,'Weeks 2 to 3: your liver makes a comeback'),(18,'Month 1: your brain'),(19,'Day 30: what the blood tests showed'),(23,'Alcohol and 7 types of cancer'),(24,'What happens on day 31?'),(26,'What day are you on?')])+'''

GOOD TO KNOW
• The day 30 study followed 94 moderate to heavy drinkers who stopped, and 47 who didn't. People picked their own group, so it shows a change, not perfect proof.
• The brain study was in people recovering from alcohol use disorder.
• The sleep numbers and the 6 month follow-up come from a survey, so people reported them themselves.
• The liver comeback is about fat. Deep scarring (cirrhosis) usually doesn't fully heal.

Subscribe and we'll count the days with you. Send this to the person you'd do 30 days with.

Made by an MBBS student. Education only, not medical advice.

SOURCES
One month without alcohol, BMJ Open 2018: https://pmc.ncbi.nlm.nih.gov/articles/PMC5942469
Liver fat after 2 to 3 weeks: https://pmc.ncbi.nlm.nih.gov/articles/PMC8041137
Alcohol and cancer, US Surgeon General 2025: https://www.hhs.gov/surgeongeneral/priorities/alcohol-cancer/index.html
Withdrawal: https://my.clevelandclinic.org/health/diseases/alcohol-withdrawal
How the brain adapts to alcohol: https://pmc.ncbi.nlm.nih.gov/articles/PMC6761824/
Brain recovery, Alcohol 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC10902196
Alcohol and REM sleep, 27 studies: https://research.monash.edu/en/publications/the-effect-of-alcohol-on-subsequent-sleep-in-healthy-adults-a-sys/
Heart rate during sleep: https://pmc.ncbi.nlm.nih.gov/articles/PMC7819834
Acetaldehyde, NIAAA: https://webarchive.library.unt.edu/eot2008/20080916053231/http://pubs.niaaa.nih.gov/publications/AA72/AA72.htm
Thirst and hangovers, NIAAA: https://pubs.niaaa.nih.gov/publications/hangoversfactsheet/hangover_fact_sheet.pdf
Calories in wine, MedlinePlus: https://medlineplus.gov/ency/patientinstructions/000886.htm
Month off survey, University of Sussex: https://www.sussex.ac.uk/broadcast/read/47131

'''+CR+'''

#alcoholfree #liverhealth #dryjanuary''',
pin='''DAY 0 💛
What day are you on? Reply with your number, then come back and change it.
Heavy daily drinker? Please talk to a doctor before you stop. In the US: 1-800-662-4357, free and private, 24/7.''',
tik='''30 days without alcohol. This is what happens inside you, day by day. 🍷➡️💧

🕐 Hour 1: your liver gets to work
⚠️ Days 2 and 3: the part to watch
😴 Day 7: your sleep
🧡 Weeks 2 to 3: your liver makes a comeback
🧠 Month 1: your brain
🩸 Day 30: what the blood tests showed

💬 What day are you on? Day 0 counts.
➕ Follow, and on day 30 we'll be the first to cheer for you.

If you drink heavily every day, don't stop suddenly on your own. Withdrawal can be dangerous. Talk to a doctor first. In the US, call 1-800-662-4357, free and private, 24/7.

Made by an MBBS student. Education only, not medical advice. The study was small and people picked their own group.
Sources: BMJ Open 2018; Thomes 2021; US Surgeon General 2025; Alcohol 2024; University of Sussex 2018
3D anatomy, modified: HuBMAP Human Reference Atlas and BodyParts3D (DBCLS), both CC BY 4.0.

#alcoholfree #dryjanuary #liverhealth #learnontiktok'''),
dict(v='age',n=6,file='6_Your_Arteries_At_Every_Age',when='Sat 16 January 2027, 8:00 PM Pakistan (10 AM New York)',tk='Sun 17 January 2027, 7:00 AM Pakistan (9 PM New York, Sat 16 January)',title='Your Arteries at 20, 30, 40, 50 and 60: Find Your Age',th='FIND YOUR AGE / 20 30 40 50 60',
desc='''How old are you? Find your age and see what's probably happening inside your arteries right now, in 3D. At 20, 30, 40, 50 and 60, there's one move that can change what comes next.

Have you made yours? Comment your decade, and YES or NO. ❤️

FIND YOUR AGE
'''+ch('age',[(0,'How old are you?'),(3,'Your 20s: elastic, but look closer'),(5,'Your move in your 20s'),(6,'Your 30s: the fatty pocket'),(8,'Your move in your 30s'),(9,'Your 40s: where it gets sneaky'),(12,'Your move in your 40s'),(13,"Already past your age? Don't leave"),(14,'Your 50s: 4 in 10'),(16,'Your move: the big five'),(18,'Your 60s: over 2 billion beats'),(21,'Your move in your 60s'),(22,'Is it too late?'),(24,'Did you make your move?')])+'''

YOUR MOVE
• 20s: get your cholesterol checked (from 19, about every 5 years)
• 30s: ask for your 30 year risk (free PREVENT calculator)
• 40s: if your risk is in the middle, ask about a calcium scan
• 50s: check blood pressure, cholesterol, blood sugar, weight and smoking
• 60s: get your blood pressure under control

These are talking points for your doctor, not a diagnosis. Family history, diabetes, smoking or very high cholesterol can mean you need checks earlier. Chest pain, sudden trouble breathing, or weakness on one side is an emergency: call 911.

GOOD TO KNOW
• These numbers are averages from groups of people. Your own arteries may look better or worse.
• The top heart speed is an estimate (208 minus 0.7 times your age).
• The 2 million people study shows a link, not proof.

Subscribe, so you're ready before your next decade starts. Send this to someone in a different decade.

Made by an MBBS student. Education only, not medical advice.

SOURCES
Plaque in donated hearts, Circulation 2001: https://pubmed.ncbi.nlm.nih.gov/11390341/
Advanced plaque at 30 to 34, Circulation 2000: https://pmc.ncbi.nlm.nih.gov/articles/PMC1853040
Spain, PESA study: https://pubmed.ncbi.nlm.nih.gov/25882487/
Sweden, SCAPIS study: https://pmc.ncbi.nlm.nih.gov/articles/PMC8448414
2 million people, NEJM 2025: https://pubmed.ncbi.nlm.nih.gov/40162648/
2026 US cholesterol guideline: https://www.acc.org/About-ACC/Press-Releases/2026/03/13/18/01/ACCAHA-Issue-Updated-Guideline-For-Managing-Lipids-Cholesterol
High blood pressure in the US, CDC: https://www.cdc.gov/nchs/products/databriefs/db511.htm
Elastic fibers in arteries: https://pmc.ncbi.nlm.nih.gov/articles/PMC8977146
Top heart rate by age: https://pubmed.ncbi.nlm.nih.gov/11153730/
Calcium scan: https://my.clevelandclinic.org/health/diagnostics/16824-calcium-score-screening-heart-scan
Can plaque shrink? PACMAN-AMI: https://www.acc.org/Latest-in-Cardiology/Clinical-Trials/2022/04/02/13/36/PACMAN-AMI

'''+CR+'''

#arteries #hearthealth #healthtips''',
pin='''Which decade are you in, and did you make your move? 👇
20s: cholesterol test
30s: 30 year risk
40s: ask about a calcium scan
50s: the big five
60s: blood pressure
Reply like this: "40s: YES"''',
tik='''How old are you? Find your age and look inside your arteries. ❤️

2️⃣0️⃣ Elastic, but look closer
3️⃣0️⃣ The fatty pocket
4️⃣0️⃣ Where it gets sneaky
5️⃣0️⃣ 4 in 10 already have it
6️⃣0️⃣ Over 2 billion beats

At every age there's one move that can change what comes next.

💬 Comment your decade, and YES or NO. Did you make your move?
➕ Follow, so you know what to do before your next decade starts. Most people won't.

Averages from studies, so your arteries may differ. Ask your doctor which checks you need.
Made by an MBBS student. Education only, not medical advice.
Sources: Circulation 2000, 2001, 2015 and 2021; NEJM 2025; ACC/AHA 2026; CDC 2024; PACMAN-AMI 2022
3D anatomy, modified: HuBMAP Human Reference Atlas and BodyParts3D (DBCLS), both CC BY 4.0.

#arteries #hearthealth #healthtips #learnontiktok''')]
out=[]
for q in V:
    assert len(q['title'])<=70 and len(q['desc'])<=4950 and '<' not in q['desc'] and '>' not in q['desc'] and len(q['tik'])<=2150,(q['v'],len(q['title']),len(q['desc']),len(q['tik']))
    open(O+q['file']+'.md','w').write(f"# Long video {q['n']}: {q['title']}\n\n**Publish on YouTube:** {q['when']}\n**Publish on TikTok:** {q['tk']}\n\n**Title:** {q['title']}\n\n**Thumbnail text:** {q['th']}\n\n## Description\n\n```\n{q['desc']}\n```\n\n## Pinned comment (paste after it goes live)\n\n```\n{q['pin']}\n```\n\n## TikTok caption\n\n```\n{q['tik']}\n```\n"); print(q['v'],'title',len(q['title']),'description',len(q['desc']),'tiktok',len(q['tik'])); out.append(q)
json.dump(out,open(R+'lposts.json','w'),ensure_ascii=False,indent=1)
