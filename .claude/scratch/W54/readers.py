"""Read-only: each Cargo note template's table, and every module or template naming that table (its readers)."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
T = ["TalentNote", "TomeNote", "TasksNote", "NPCNote", "QuestNote", "CompanionNote", "GemShopNote", "SpelunkingNote", "EnemyNote"]
src = w.read_many(["Template:" + t for t in T])
for t in T:
    s = src.get("Template:" + t) or ""
    tables = sorted(set(re.findall(r"_table\s*=\s*(\w+)", s)))
    print(f"== {t}: tables {tables}; embedded in {len(w.embedded_in('Template:' + t))}")
    for table in tables:
        hits = set()
        for ns in ("828", "10", "0", "3000"):
            more = {}
            while True:
                got = w._call({"action": "query", "list": "search", "srsearch": f'insource:"{table}"', "srnamespace": ns,
                               "srlimit": "100", "format": "json", **more})
                hits |= {o["title"] for o in got["query"]["search"]}
                if "continue" not in got: break
                more = {"sroffset": str(got["continue"]["sroffset"])}
        print("   ", table, "named by", sorted(h for h in hits if h != "Template:" + t)[:15], len(hits))
