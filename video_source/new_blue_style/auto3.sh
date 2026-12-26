#!/bin/bash
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; Y=/home/user/YouTube_Pilot
go(){ b=${1%_t}; until python3 ready.py $b | grep -q READY && { [ $b != sugar ] || [ -e sugar_ok ]; }; do sleep 8; done; ./export.sh $1 $2 > log/exp_$1.log 2>&1; python3 chk.py $Y/$2.mp4 >> log/exp_$1.log 2>&1; touch done/$1; }
go vein Shorts_3D/Week_17_Jan/4_Varicose_Veins; go cut Shorts_3D/Week_17_Jan/3_Inside_A_Paper_Cut; go stand Shorts_3D/Week_17_Jan/2_Dizzy_When_You_Stand
go fat LongForm/7_Where_Belly_Fat_Goes_1080p; go fat_t TikTok_Long/7_Where_Belly_Fat_Goes_TikTok
go sugar LongForm/8_High_Blood_Sugar_1080p; go sugar_t TikTok_Long/8_High_Blood_Sugar_TikTok
