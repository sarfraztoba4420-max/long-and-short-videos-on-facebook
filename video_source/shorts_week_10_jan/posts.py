# titles, descriptions and captions of the five Shorts for 10 to 15 January 2027 ("How doctors fix it"); writes posts.json and the captions file
import json
END="Made by an MBBS student. Educational only, not medical advice.\n"; CR="3D anatomy, modified: HuBMAP Human Reference Atlas and BodyParts3D (DBCLS), both CC BY 4.0."
P=[]
def add(k,n,file,day,dn,title,head,ig_head,body,q,fo,src,tags,part):
    yt=f"{head}\n\n{body}\n\n💬 {q}\n🔔 {fo.replace('Follow','Subscribe')}\n\nHow Doctors Fix It, part {part} of 5\n{END}Sources: {src}\n{CR}\n\n{tags} #shorts"
    ig=f"{ig_head}\n\n{body}\n\n💬 {q}\n➕ {fo}\n\nHow Doctors Fix It, part {part} of 5\nSources: {src}. Educational only, not medical advice.\n{CR}\n\n{tags} #medicalanimation"
    tt=f"{ig_head} {q} {fo} Sources: {src}. Educational only, not medical advice. {CR} {tags} #learnontiktok"
    P.append(dict(key=k,n=n,file=file,day=day,dn=dn,title=title,yt=yt,ig=ig,tt=tt))
add('stent','Stent','1_Heart_Stent','2027-01-10','Sun 10 Jan',"How Doctors Open a 90% Blocked Heart Artery 🫀 #shorts",
 "A heart artery that is 90% blocked. Watch how doctors open it without opening the chest. 🫀","This heart artery is 90% blocked. Watch it open. 🫀",
 "🖐️ Doctors often go in through an artery in the wrist (sometimes the groin)\n🧵 A wire thinner than a pencil lead crosses the blockage\n🎈 A tiny balloon pushes the plaque aside, and a metal mesh stays behind to hold the artery open\n💊 Most stents also release medicine, to keep the artery from closing again\n\n⚠️ A stent fixes one spot. It doesn't cure the disease. And never stop your blood thinners without asking your doctor.",
 "Know someone with a stent? Send them this.","Follow for a front-row seat: next, a clot comes out of a living brain.",
 "Mayo Clinic; American College of Cardiology","#stent #hearthealth #heartattack #cardiology",1)
add('clot','Stroke clot removal','2_Stroke_Clot_Removal','2027-01-11','Mon 11 Jan',"How Doctors Pull a Clot Out of the Brain 🧠 #shorts",
 "In a major stroke, almost 2 million brain cells are lost every minute. Watch how doctors pull the clot out. 🧠","This clot is killing almost 2 million brain cells a minute. Watch it come out. 🧠",
 "🦵 A tube goes in at the top of the leg, or the wrist\n🫀 It travels up past the heart, through the neck and into the brain\n🕸️ A tiny mesh opens inside the clot and grabs it, often with suction\n⏱️ For some patients this can help up to 24 hours after the stroke begins. But every minute counts\n\n🚨 Face drooping, arm weak, speech strange? Call 911. Don't drive. Don't wait.",
 "Save this now, and send it to someone you love.","You just learned how to save a life. People like you belong here. Follow.",
 "Saver, Stroke 2006 (average estimate); American Heart Association / American Stroke Association 2026 guideline; StatPearls","#stroke #brainhealth #strokeawareness #befast",2)
add('hole','Hole in the heart','3_Hole_In_The_Heart','2027-01-12','Tue 12 Jan',"There's a Hole in This Heart. Watch It Close 🫀 #shorts",
 "A hole between the two upper chambers of the heart, closed without opening the chest. 🫀","There's a hole in this heart, and the person has no idea. 🫀",
 "↩️ With every beat, blood leaks from the left side back to the right\n📈 Over the years, the right side stretches and too much blood goes to the lungs\n🦵 The fix goes up a leg vein, in a tube thinner than a pencil\n⭕ Two small discs close the hole, and your own tissue grows over them within months\n\nℹ️ Not every hole needs this. Small ones may never cause trouble, and others need surgery. About 1 in 4 adults has a tiny flap in the same wall (a PFO), and most never need treatment.",
 "Would you want to know? Comment YES or NO.","Follow, and next we go inside a heart valve.",
 "American Heart Association; Cleveland Clinic; MedlinePlus; JAMA review","#heart #holeintheheart #hearthealth #cardiology",3)
add('valve','New heart valve','4_New_Heart_Valve','2027-01-13','Wed 13 Jan',"A New Heart Valve, Without Opening the Chest 🫀 #shorts",
 "This heart valve has turned stiff. Watch a new one go in through the leg. 🫀","This heart valve barely opens. Watch doctors put a new one inside it. 🫀",
 "🪨 Calcium makes the aortic valve stiff, so the heart strains to push blood out\n🦵 For many patients, the new valve goes in through the leg, folded onto a balloon\n⚡ For a few seconds, doctors make the heart beat so fast that it barely pumps\n🐄 The new flaps are made from cow or pig tissue\n🏠 Many patients go home the next day\n\n🚨 Stairs leave you breathless, dizzy or with chest pain? Don't just blame your age. Ask a doctor to listen to your heart.",
 "Send this to your parents.","Every family needs one person who knows this. Let it be you. Follow.",
 "American Heart Association; NHLBI; Cleveland Clinic; American College of Cardiology","#heartvalve #tavr #hearthealth #agingparents",4)
add('pace','Pacemaker','5_Tiny_Pacemaker','2027-01-15','Fri 15 Jan',"This Heart Keeps Stopping. The Fix Is This Small 🔋 #shorts",
 "A heart that keeps pausing, and a whole pacemaker about the size of a large vitamin. 🔋","This heart keeps stopping. One. Two. Three. 🫀",
 "⚡ Every heartbeat starts with a tiny spark in the right atrium\n🔌 When the heart's wiring fails, the heart can skip, slow down or pause\n📦 The usual fix is a small box under the skin, with wires into the heart\n💊 But some people now get a pacemaker with no wires at all, placed inside the heart through a leg vein\n🔋 The battery can last about 5 to 15 years\n\n🚨 Ever fainted for no reason? Don't shrug it off. Get your heart checked.",
 "Would you trust a machine this small? Comment YES or NO.","Follow. The next one could be about the symptom you keep ignoring.",
 "Cleveland Clinic; FDA","#pacemaker #heartrhythm #hearthealth #medtech",5)
json.dump(P,open('/tmp/claude-0/s/403302907423/scratchpad/wk3/posts.json','w'),ensure_ascii=False,indent=1)
def md():
    o=["# Shorts for 10 to 15 January 2027 (How Doctors Fix It): titles, captions and hashtags\n","| Video | Date (Pakistan) | YouTube | Instagram | TikTok |\n|---|---|---|---|---|"]+[f"| {p['n']} | {p['dn']} | 2:00 AM | 4:00 AM | 7:00 AM |" for p in P]+["\nIn New York that is the evening before: YouTube 4 PM, Instagram 6 PM, TikTok 9 PM.\n"]
    for p in P: o.append(f"## {p['n']} ({p['file']}.mp4)\n\n**YouTube title:** {p['title']}\n\n**YouTube description**\n\n```\n{p['yt']}\n```\n\n**Instagram caption**\n\n```\n{p['ig']}\n```\n\n**TikTok caption**\n\n```\n{p['tt']}\n```\n")
    return '\n'.join(o)
if __name__=='__main__':
    for p in P: print(p['key'],'title',len(p['title']),'yt',len(p['yt']),'ig',len(p['ig']),'tt',len(p['tt'])); assert len(p['title'])<=100 and len(p['ig'])<=2200 and len(p['tt'])<=2200 and '—' not in p['yt']+p['ig']+p['tt']
    open('/home/user/YouTube_Pilot/Shorts_3D/Week_of_10_Jan_Captions.md','w').write(md())
