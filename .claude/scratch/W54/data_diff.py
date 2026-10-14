"""Read-only: each data page this branch changes, against the live page: the build, and every changed value.

    python .claude/scratch/W54/data_diff.py [--out data_diff.json]
"""
import importlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

SUBJECTS = {"caverns.page": "Caverns", "talent": "Talent", "worship": "Worship", "skilling": "Skilling", "dungeons": "Dungeons",
            "worlds": "Worlds", "post_office": "PostOffice", "atom_collider": "AtomCollider", "bubba": "Bubba",
            "event_shop": "EventShop", "the_rift": "TheRift", "killroy": "Killroy", "laboratory": "Laboratory",
            "card_pack": "CardPack", "npc": "NPC"}


def walk(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            walk(a.get(k, "<none>"), b.get(k, "<none>"), f"{path}.{k}", out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f"{path}[{i}]", out)
    elif a != b and not (isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) < 1e-9):
        out.append((path, a, b))


source = Source.for_version(Version("1.22", ROOT / "generated" / "sections"))
wiki = Wiki(DEFAULT_API)
report = {}
import os
for module, name in [(m, n) for m, n in SUBJECTS.items() if not os.environ.get("ONLY") or n in os.environ["ONLY"].split(",")]:
    if module == "npc":
        from idleonwikibot.subjects.npc import npc_data
        built = npc_data(source, "1.22")
        page, new = built.title, json.loads(built.text)
    else:
        mod = importlib.import_module(f"idleonwikibot.subjects.{module}")
        cls = next(v for v in vars(mod).values() if isinstance(v, type) and v.__module__ == mod.__name__
                   and hasattr(v, "wiki_name") and v.wiki_name() == name)
        page = cls.title()
        new = cls(source, "1.22").payload()
    live = json.loads(wiki.read(page) or "{}")
    out = []
    walk({k: v for k, v in live.items() if k != "_generated"}, {k: v for k, v in new.items() if k != "_generated"}, "", out)
    report[page] = {"live_from": (live.get("_generated") or {}).get("from"), "changes": len(out),
                    "sample": [(p, str(a)[:80], str(b)[:80]) for p, a, b in out[:12]]}
    print(f"{page}: live from {report[page]['live_from']}, {len(out)} changed values")
    for p, a, b in report[page]["sample"][:6]:
        print(f"   {p[:90]}: {a} -> {b}")
(HERE / "data_diff.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
