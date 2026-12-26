# find when a word is spoken: exact word first (same capitals), then ignoring capitals, then as part of a word
import re
_n=lambda x:re.sub(r'[^A-Za-z0-9]','',x)
def pick(words,k,j=0,end=False):
    k=_n(k); c=2 if end else 1
    for f in(lambda x:_n(x)==k,lambda x:_n(x).lower()==k.lower(),lambda x:k.lower() in _n(x).lower()):
        h=[q[c] for q in words if f(q[0])]
        if len(h)>j: return h[j]
    raise KeyError((k,j,[q[0] for q in words]))
