"""Every Template:Skillingbonus/ subpage's list calls."""
import json, pathlib, re
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
w = Wiki(DEFAULT_API)
got = w._call({"action": "query", "format": "json", "list": "allpages", "apprefix": "Skillingbonus/",
               "apnamespace": "10", "aplimit": "500"})
titles = [p["title"] for p in got["query"]["allpages"]]
texts = w.read_many(titles)
calls = json.loads(pathlib.Path(".claude/scratch/W55/live/calls.json").read_text(encoding="utf-8"))
for t, text in texts.items():
    for m in re.finditer(r"\{\{\s*(BonusModifiers|#invoke:Bonuses)\s*\|", text, re.I):
        i, depth = m.start(), 0
        for j in range(i, len(text) - 1):
            if text[j:j+2] == "{{": depth += 1
            elif text[j:j+2] == "}}":
                depth -= 1
                if depth == 0: break
        calls.append({"page": t, "call": text[i:j+2]})
pathlib.Path(".claude/scratch/W55/live/calls.json").write_text(json.dumps(calls, indent=1), encoding="utf-8")
print(len(titles), "subpages;", len(calls), "calls in all")
print([c["call"] for c in calls if c["page"].startswith("Template")][:5])
