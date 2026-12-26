# chkI.py <folder> <script> <shot...> : runs the "meta" pass of each scene and reports any keyframe list whose times are out of order
import sys,os,subprocess
if len(sys.argv)>4 or not sys.argv[1].startswith('@'):
    F,PY=sys.argv[1:3]
    for s in sys.argv[3:]:
        r=subprocess.run([sys.executable,'-I',__file__,'@'+F,PY,s],capture_output=True,text=True,cwd=F); L=sorted({l for l in (r.stdout+r.stderr).splitlines() if l.startswith('ORDER')}); e=[l for l in r.stderr.splitlines() if 'Error' in l][-1:]; print(s,'ok' if not L and not e else (L[:6],e),flush=True)
else:
    import numpy as np
    def mk(orig):
        import traceback as tb; import numpy as N; seen=set()
        def wrapped(x,xp,fp,*a,**k):
            if (N.diff(N.asarray(xp,float))<0).any():
                q=tb.extract_stack()[-2]
                if q.lineno not in seen: seen.add(q.lineno); print('ORDER line',q.lineno,[round(float(v),2) for v in xp],flush=True)
            return orig(x,xp,fp,*a,**k)
        return wrapped
    np.interp=mk(np.interp); F_=sys.argv[1][1:]; PY_=sys.argv[2]; sys.argv=[PY_,sys.argv[3],'meta']; exec(compile(open(F_+'/'+PY_).read(),PY_,'exec'),{'__name__':'__main__','__file__':F_+'/'+PY_})
