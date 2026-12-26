import json
m=json.load(open('f/e6/meta.json')); print(type(m), list(m)[:5] if isinstance(m,dict) else len(m))
print(json.dumps(m)[:600])
