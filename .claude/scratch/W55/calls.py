"""Every article call drawing a bonus list: its page, template and arguments."""
import json, pathlib, re
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
w = Wiki(DEFAULT_API)
titles, cont = [], {}
while True:
    got = w._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": "Module:Bonuses",
                   "eilimit": "500", **cont})
    titles += [p["title"] for p in got["query"]["embeddedin"]]
    if "continue" not in got: break
    cont = got["continue"]
texts = {}
for k in range(0, len(titles), 50): texts.update(w.read_many(titles[k:k+50]))
calls = []
for t, text in texts.items():
    for m in re.finditer(r"\{\{\s*(Skillingbonus|BonusModifiers|#invoke:Bonuses)\s*\|", text, re.I):
        i, depth = m.start(), 0
        for j in range(i, len(text) - 1):
            if text[j:j+2] == "{{": depth += 1
            elif text[j:j+2] == "}}":
                depth -= 1
                if depth == 0: break
        calls.append({"page": t, "call": text[i:j+2]})
pathlib.Path(".claude/scratch/W55/live/calls.json").write_text(json.dumps(calls, indent=1), encoding="utf-8")
print(len(titles), "pages", len(calls), "calls")
for c in calls[:4]: print(c)
