#!/bin/bash
# auto.sh : as each January video finishes rendering: export it, then run every check and make the look-over sheet
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; D=Shorts_3D
while read v n <&3; do
  F=/home/user/YouTube_Pilot/$D/$n.mp4; [ -e log/auto_$v.done ] && continue
  until python3 ready.py $v | grep -q READY; do sleep 8; done
  ./export.sh $v $D/$n > log/x_$v.out 2>&1 < /dev/null
  { python3 chk.py $F & K=$v python3 hear.py $F 2>&1 | tail -1 & wait; } > log/c_$v.out 2>&1
  L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F); ffmpeg -v error -y -i $F -vf "fps=51/$L,scale=200:-1,tile=13x4:padding=3" -frames:v 1 w_$v.png < /dev/null; ffmpeg -v error -y -t 2.5 -i $F -vf "fps=4,scale=240:-1,tile=10x1" -frames:v 1 h_$v.png < /dev/null
  touch log/auto_$v.done
done 3<<L
nrg Remake_Jan/05_Energy_Drink
key Remake_Dec/1_Prediabetes_Jammed_Key
lpa Remake_Dec/2_Lpa_Cholesterol_With_A_Tail
stk Remake_Dec/3_Stroke_BE_FAST
cig Remake_Jan/01_Last_Cigarette
slp Remake_Jan/03_Four_Hours_Of_Sleep
sit Remake_Jan/06_Sitting_8_Hours
sod Remake_Jan/08_Can_Of_Soda
stn Remake_Jan/10_Stent_Through_The_Wrist
clo Remake_Jan/11_Pulling_Out_A_Stroke_Clot
hol Remake_Jan/12_Hole_In_The_Heart
val Remake_Jan/13_New_Heart_Valve
pac Remake_Jan/15_Tiny_Pacemaker
sock Week_17_Jan/1_Sock_Marks
stand Week_17_Jan/2_Dizzy_When_You_Stand
cut Week_17_Jan/3_Inside_A_Paper_Cut
vein Week_17_Jan/4_Varicose_Veins
skip Week_17_Jan/5_Skipped_Heartbeat
L
