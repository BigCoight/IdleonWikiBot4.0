"""Read-only: the live data pages behind the Cargo note templates, against their notes."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)
titles, more = [], {}
while True:
    got = w._call({"action": "query", "list": "allpages", "apnamespace": "828", "aplimit": "500", "format": "json", **more})
    titles += [o["title"] for o in got["query"]["allpages"]]
    if "continue" not in got: break
    more = {"apcontinue": got["continue"]["apcontinue"]}
data = [t for t in titles if t.endswith("data.json")]
print([t for t in data if re.search(r"Talent|Tome|Quest|Task|NPC|Compan|Gem", t)])

pages = {t: json.loads(w.read(t)) for t in ["Module:Talent/data.json", "Module:Tome/data.json", "Module:Quest/data.json",
                                               "Module:Tasks/data.json", "Module:NPC/data.json"]}
(HERE / "data_pages.json").write_text(json.dumps(pages, ensure_ascii=False), encoding="utf-8")
for t, d in pages.items():
    print("==", t, list(d)[:12])
    for k, v in d.items():
        if k.startswith("_") and k != "_tables": continue
        sample = v if not isinstance(v, (dict, list)) else (list(v.items())[:1] if isinstance(v, dict) else v[:1])
        print("  ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", json.dumps(sample, ensure_ascii=False)[:400])
