# renders the in-between frames that optical flow cannot build (fast falling cubes, cans popping up): x_<shot> -> every frame of that shot or range
import sys
n=sys.argv[1][2:]; sys.argv[1]=n; R=dict(d9='46:110:1')
if sys.argv[2]!='meta' and n in R: sys.argv[2]=R[n]
exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk2/'+dict(e2='s_can.py',d2='s_can.py',d9='s_can.py')[n]).read())
