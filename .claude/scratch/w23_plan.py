"""W23: which articles read a bot data page and carry no notice. Read only."""
import json, sys, pathlib
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import data_tables, update_checks
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
filled = data_tables.filled_by_data_page()
titles = sorted(set(__import__("re").findall(r'title="(Module:[^"]+/data\.json)"', "".join(
    p.read_text(encoding="utf-8") for p in pathlib.Path("idleonwikibot/core/wiki/subjects").rglob("*.py")))))
readers = {}
for t in titles:
    for a in update_checks.readers_of(w, t, filled.get(t, set())):
        readers.setdefault(a, []).append(t.removeprefix("Module:").removesuffix("/data.json"))
    print(t, len(readers), flush=True)
notice = set(w.embedded_in("Template:TableNotes", "0"))
entity = {k: set(w.embedded_in(f"Template:{k}", "0")) for k in ("ItemInfobox", "NPCInfobox", "EnemyInfobox")}
area = set(w.embedded_in("Template:Area", "0"))
rest = {a: s for a, s in readers.items() if a not in notice and not any(a in v for v in entity.values())}
out = {"all": len(readers), "notice": len(notice & set(readers)),
       "entity": {k: len(v & set(readers)) for k, v in entity.items()},
       "rest": rest, "rest_area_only": sorted(a for a in rest if a in area and set(rest[a]) <= {"Area"})}
pathlib.Path(".claude/scratch/w23_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print({k: v for k, v in out.items() if k != "rest"}.keys(), len(rest))
