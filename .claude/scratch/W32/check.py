"""The check: every Skillingbonus row against the bonuses the data holds, both ways."""
import json, pathlib, re
from collections import Counter, defaultdict

here = pathlib.Path(__file__).parent
rows = json.loads((here / "rows_matched.json").read_text(encoding="utf-8"))
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))
B, S = data["bonuses"], data["stats"]

from stats_map import STATS
for key, names in STATS.items():
    for name in names:
        assert name in S, f"{key}: no stat {name}"


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.replace("&#039;", "'").lower())


by_base: dict[str, list[str]] = defaultdict(list)
for name, bonus in B.items():
    by_base[norm(bonus.get("item", name))].append(name)
    if bonus.get("item"):
        by_base[norm(name)].append(name)

results = []
tally = Counter()
for r in rows:
    page = r["page"].replace("Template:Skillingbonus/", "SB/")
    stats = STATS.get((page, r["table"]), [])
    fed = {n for s in stats for n in S[s]["bonuses"]}
    found = by_base.get(norm(r["nm"]), [])
    if len(found) == 1:
        how, chosen = "name", found[0]
    elif found:
        feeding = [n for n in found if n in fed]
        how, chosen = ("name+stat", feeding[0]) if len(feeding) == 1 else ("ambiguous", "; ".join(found[:4]))
    else:
        how, chosen = "none", ""
    tally[how] += 1
    results.append({**{k: r[k] for k in ("page", "table", "nm", "desc")}, "how": how, "bonus": chosen,
                    "feeds": bool(chosen and chosen in fed)})

tables = defaultdict(list)
for one in results:
    tables[(one["page"], one["table"])].append(one)
missing_total = 0
lines = []
for (page, table), group in tables.items():
    stats = STATS.get((page.replace("Template:Skillingbonus/", "SB/"), table), [])
    listed = {one["bonus"] for one in group if one["how"] in ("name", "name+stat")}
    fed = [n for s in stats for n in S[s]["bonuses"]]
    missing = [n for n in dict.fromkeys(fed) if n not in listed]
    missing_total += len(missing)
    lines.append((page, table, stats, len(group), sum(1 for o in group if o["how"] in ("name", "name+stat")),
                  sum(1 for o in group if o["feeds"]), missing))
print("rows", len(results), dict(tally))
print("tables with a stat:", sum(1 for l in lines if l[2]), "of", len(lines))
print("rows matched that the stat's formula reads:", sum(1 for o in results if o["feeds"]))
print("formula bonuses no list of that stat names:", missing_total)
(here / "check.json").write_text(json.dumps({"rows": results, "tables": [
    {"page": p, "table": t, "stats": s, "rows": n, "matched": m, "feeding": f, "formulaOnly": mi}
    for p, t, s, n, m, f, mi in lines]}, ensure_ascii=False, indent=1), encoding="utf-8")
for p, t, s, n, m, f, mi in lines[:8]:
    print(f"{p} :: {t} | stats {s} | rows {n} matched {m} feeding {f} | formula-only {len(mi)}: {mi[:6]}")
