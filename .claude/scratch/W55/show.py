"""Build the bonuses payload and print the rows of given systems in given stats: show.py ROOT system stat..."""
import json, pathlib, sys
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.bonuses import _payload
from fresh import fresh_version
p = _payload(Source.for_version(fresh_version(sys.argv[1])), "1.22")
pathlib.Path(".claude/scratch/W55/payload.json").write_text(json.dumps(p), encoding="utf-8")
want = sys.argv[2]
for stat in sys.argv[3:]:
    v = p["stats"].get(stat, {})
    for n, st in zip(v.get("bonuses", []), v.get("stacks", [])):
        b = p["bonuses"][n]
        if want in str(b.get("system")): print(stat, "|", n, "|", st, "|", {k: b[k] for k in b if k in ("system", "text", "page", "curve", "picture")})
