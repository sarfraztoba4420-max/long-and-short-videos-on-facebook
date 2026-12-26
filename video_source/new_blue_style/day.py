import re,json
t=open('/tmp/claude-0/s/403302907423/scratchpad/wk4/old/All_Captions_before.md').read()
parts=dict((int(m.group(1)),m.group(2)) for m in re.finditer(r'(?ms)^# Short (\d+):(.*?)(?=^# |\Z)',t))
J={
6:('cig','6b2a8ce1a2a05f3451a042f5',1000,'2027-01-01','Quit Smoking Timeline: What Your Body Repairs First 🚭 #shorts','Day 1 starts now. Here is what your heart gets back when you quit. 🚭🫀','The day you quit is the day your heart starts healing. Follow, we are cheering for you.'),
7:('slp','6b2b2dee39293001c1633b62',1000,'2027-01-03','Only 4 Hours of Sleep? Your Body Today 😴 #shorts','Only 4 hours last night? This is your body today. ☕🫀','Follow. Your body talks all night, and we translate.'),
8:('nrg','6b2ae734234d431c30c7023c',1000,'2027-01-05','Energy Drink: 60 Minutes Inside Your Body ⚡ #shorts','Reaching for an energy drink this afternoon? Watch this first. ⚡','Follow. You read the label now. Most people never do.'),
9:('sit','6b2b3c61a5ba76874b6a8010',1000,'2027-01-06','At a Desk All Day? Look Inside Your Legs 🪑 #shorts','Still in your chair? Your leg pump has almost switched off. 🪑🦵','Follow, and stand up while you do it. That already puts you ahead of most desks.'),
10:('sod','6b2b2f02a5ba76874b6a71d9',1400,'2027-01-08','Soda With Lunch? Follow the Sugar 🥤 #shorts','Soda with lunch? Follow all 10 teaspoons of sugar. 🥤','Follow. Once you see inside, you can never unsee it.'),
11:('stn','6b2c0d364a809622045a28a1',1200,'2027-01-10','Stent Placement in 3D: How a Blocked Artery Opens 🫀 #shorts','A heart artery, reopened through the wrist. This is how. 🫀',None),
12:('clo','6b2c0df1921620a60c2f3b02',2400,'2027-01-11','Stroke Clot Removal in 3D 🧠 #shorts','The clot is in the brain. The way in is often the top of the leg. 🧠',None),
13:('hol','6b2c18c420003d1894208773',2000,'2027-01-12','How Doctors Close a Hole in the Heart 🫀 #shorts','How do you close a hole in the heart without opening the chest? 🫀',None),
14:('val','6b2c2ac8a058d7495b459690',1000,'2027-01-13','TAVR in 3D: A New Valve Through the Leg 🫀 #shorts','A new heart valve that travels in through the leg. 🫀',None),
15:('pac','6b2c33ebe38776fb6ffcbc24',3600,'2027-01-15','A Pacemaker With No Wires 🔋 #shorts','A pacemaker with no wires, sitting inside the heart. 🔋',None)}
out={}
for n,(k,a,o,d,ti,h,f) in J.items():
    b=re.findall(r'(?s)```\n(.*?)\n```',parts[n]); assert len(b)>=4,(n,len(b))
    old,yt,ig,tt=b[:4]
    hook=ig.split('\n')[0]; assert tt.startswith(hook),(n,)
    yt='\n'.join([h]+yt.split('\n')[1:]); ig='\n'.join([h]+ig.split('\n')[1:]); tt=h+tt[len(hook):]
    if f:
        assert '➕ Follow to learn how your body works.' in ig and '🔔 Subscribe to learn how your body really works.' in yt
        ig=ig.replace('➕ Follow to learn how your body works.','➕ '+f)
        yt=yt.replace('🔔 Subscribe to learn how your body really works.','🔔 '+re.sub(r'\bFollow\b','Subscribe',f))
    out[k]=dict(asset=a,cover_ms=o,date=d,title=ti,yt=yt,ig=ig,tt=tt)
json.dump(out,open('day_versions.json','w'),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,v['date'],len(v['title']),len(v['ig']),v['title'])
print(out['sod']['yt']); print(out['cig']['ig']); print(out['clo']['tt'])
