"""Read-only: every live module that requires Module:GameTable, saved under
live/ with its revision and last editor, and every #invoke of those modules on
pages outside User: and Module:."""
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
LIVE = HERE / "live"
LIVE.mkdir(exist_ok=True)
w = Wiki(DEFAULT_API)

mods, cont = [], {}
while True:
    r = w._call({"action": "query", "format": "json", "list": "allpages", "apnamespace": "828",
                 "aplimit": "500", **cont})
    mods += [p["title"] for p in r["query"]["allpages"]]
    if "continue" not in r:
        break
    cont = r["continue"]
names = [m for m in mods if not m.endswith(".json") and not m.endswith(".css")]
revs = {}
for i in range(0, len(names), 50):
    revs.update(w.revisions(names[i:i + 50]))
REQ = re.compile(r"require\(\s*['\"]Module:GameTable['\"]\s*\)")
users = sorted(m for m, r in revs.items() if r and REQ.search(r.text))
meta = {}
for m in users + ["Module:GameTable", "Module:Notes", "Module:PerLevel"]:
    r = revs[m]
    (LIVE / (m.split(":", 1)[1].replace("/", "_") + ".lua")).write_text(r.text, encoding="utf-8")
    meta[m] = {"revid": r.revid, "user": r.user}
print(len(names), "modules;", len(users), "require Module:GameTable (",
      sum(1 for u in users if "/sandbox" in u), "of them /sandbox )")

INV = re.compile(r"\{\{\s*#invoke:\s*([^|}]+?)\s*\|\s*([^|}]+?)\s*(\|[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*)?\}\}", re.I)
calls = collections.defaultdict(list)
for m in users:
    if "/sandbox" in m:
        continue
    name = m.split(":", 1)[1]
    pages = [p for p in w.embedded_in(m) if not p.startswith(("User:", "Module:"))]
    texts = {}
    for i in range(0, len(pages), 50):
        texts.update(w.read_many(pages[i:i + 50]))
    for page, text in texts.items():
        for g in INV.finditer(text or ""):
            if g.group(1).strip().replace("_", " ").lower() == name.lower():
                calls[f"{name}|{g.group(2).strip()}"].append([page, (g.group(3) or "").strip()])
json.dump({"modules": meta, "invokes": calls}, open(HERE / "live.json", "w", encoding="utf-8"), indent=1)
print(len(calls), "module|function pairs invoked;", sum(len(v) for v in calls.values()), "calls")
