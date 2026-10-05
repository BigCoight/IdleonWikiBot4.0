import json, sys, pathlib
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
out = pathlib.Path(sys.argv[1])
w = Wiki(DEFAULT_API)
emb = w.embedded_in("Template:Skillingbonus")
emb2 = w.embedded_in("Template:Skillingbonus/head")
sub = w._call({"action":"query","format":"json","list":"allpages","apprefix":"Skillingbonus","apnamespace":"10","aplimit":"500"})
subs = [p["title"] for p in sub["query"]["allpages"]]
titles = sorted(set(emb)|set(emb2)|set(subs))
texts = {}
for i in range(0,len(titles),40): texts.update(w.read_many(titles[i:i+40]))
revs = {}
for i in range(0,len(titles),40): revs.update(w.revisions(titles[i:i+40]))
json.dump({"embedded":emb,"embedded_head":emb2,"subpages":subs,
  "texts":texts,"revs":{t:(r.__dict__ if r and hasattr(r,'__dict__') else (r._asdict() if r and hasattr(r,'_asdict') else str(r))) for t,r in revs.items()}},
  open(out/"live.json","w",encoding="utf-8"),indent=1,default=str)
print(len(emb), len(emb2), len(subs), len(titles))
print("\n".join(titles))
