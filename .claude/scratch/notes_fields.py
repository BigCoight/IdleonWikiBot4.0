import sys,re,collections; sys.path.insert(0,'.')
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w=Wiki(DEFAULT_API)
r=w._call({"action":"query","format":"json","list":"allpages","apnamespace":"3000","aplimit":"500"})
ns=[p["title"] for p in r["query"]["allpages"] if p["title"].endswith("Notes")]
texts={}
for i in range(0,len(ns),40): texts.update(w.read_many(ns[i:i+40]))
def calls(text):
    i=0
    while True:
        m=re.search(r"\{\{\s*([A-Za-z]*Note)\s*\|",text[i:])
        if not m: return
        s=i+m.start(); d=0; j=s
        while j<len(text):
            if text.startswith("{{",j): d+=1; j+=2; continue
            if text.startswith("}}",j):
                d-=1; j+=2
                if d==0: break
                continue
            j+=1
        yield m.group(1), text[s+2:j-2]; i=j
def parts(inner):
    d=0;out=[];cur=""
    for k,ch in enumerate(inner):
        if inner.startswith(("{{","[["),k): d+=1
        if inner.startswith(("}}","]]"),k): d-=1
        if ch=="|" and d==0: out.append(cur); cur=""
        else: cur+=ch
    out.append(cur); return out
EDITOR=re.compile(r"^(note|notes|link|links|source|tip|tooltip|text|before|after|caption|table|row|group|picture|image|icon|alt|see|name)$",re.I)
summary=[]
for t in ns:
    s=texts.get(t) or ""
    n=0; data=collections.Counter()
    for name,inner in calls(s):
        n+=1
        for p in parts(inner)[1:]:
            if "=" in p:
                k=p.split("=",1)[0].strip()
                if not EDITOR.match(k) and not k.isdigit(): data[k]+=1
    summary.append((sum(data.values()),n,t,data.most_common(8)))
for d,n,t,top in sorted(summary,reverse=True):
    if n: print(f"{d:5} data-like fields in {n:4} notes  {t}  {top}")
