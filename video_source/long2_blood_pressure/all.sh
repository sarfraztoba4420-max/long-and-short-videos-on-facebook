cd /tmp/claude-0/s/403302907423/scratchpad/bp
S="2 5 9 3 13 14 12 1 0 4 6 8 10 11 15 7"
for w in 1 2 3 4; do bash cw.sh "$S" & done; wait; echo ALLSEG; cat cw.log
