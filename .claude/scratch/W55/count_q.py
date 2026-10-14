"""Count `?` stacks in the bonuses payload this checkout builds, by stat, with the unclassified code."""
import collections, json, pathlib, sys
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.bonuses import _payload
from fresh import fresh_version
src = Source.for_version(fresh_version(sys.argv[1]))
p = _payload(src, "1.22")
q = {s: [b for b, st in zip(v["bonuses"], v.get("stacks", [])) if "?" in st.split()] for s, v in p["stats"].items()}
q = {s: v for s, v in q.items() if v}
print("? pairs", sum(map(len, q.values())), "stats", len(q))
for s, v in sorted(q.items(), key=lambda kv: -len(kv[1]))[:40]: print(f"  {len(v):3} {s}: {v[:5]}")
out = sys.argv[2] if len(sys.argv) > 2 else ".claude/scratch/W55/q_after.json"
pathlib.Path(out).write_text(json.dumps({"q": q, "all": {s: dict(zip(v["bonuses"], v.get("stacks", []))) for s, v in p["stats"].items()}}, indent=1), encoding="utf-8")
