#!/bin/bash
cd /tmp/claude-0/s/403302907423/scratchpad/wk4; Y=/home/user/YouTube_Pilot
go(){ until [ -e done/$1 ]; do sleep 10; done; ./export.sh $1_t $2 > log/exp_$1_t.log 2>&1; python3 chk.py $Y/$2.mp4 >> log/exp_$1_t.log 2>&1; touch done/$1_t; }
go fat TikTok_Long/7_Where_Belly_Fat_Goes_TikTok; go sugar TikTok_Long/8_High_Blood_Sugar_TikTok
