"""Second pass over the rows the data does not name: find each in the game."""
import json, pathlib, re
from collections import Counter, defaultdict

here = pathlib.Path(__file__).parent
check = json.loads((here / "check.json").read_text(encoding="utf-8"))
rows_raw = {(r["page"], r["table"], r["nm"]): r for r in json.loads((here / "rows_matched.json").read_text(encoding="utf-8"))}
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))
B, S = data["bonuses"], data["stats"]
idx = json.loads((here / "nameidx.json").read_text(encoding="utf-8"))
import sys; sys.path.insert(0, str(here))
from stats_map import STATS


def norm(text):
    return re.sub(r"[^a-z0-9]", "", text.replace("&#039;", "'").replace("%27", "'").lower())


base = defaultdict(list)
for name, b in B.items():
    base[norm(b.get("item", name))].append(name)
    base[norm(name)].append(name)
systems_of = defaultdict(set)
for name, b in B.items():
    systems_of[name].add(norm(b["system"]))

DECOR = [r"\s*\((?:Ch|Hy)-[^)]*\)", r"\s*-\s*\d\w+ Effect$", r"\s*\(Minor Link Bonus\)$",
         r"\s*Bonus$", r"\s*Pet$", r"\s*Family Bonus$"]


def candidates(r):
    out = []
    nm = r["nm"].strip().lstrip("|")
    out.append(nm)
    for pat in DECOR:
        out.append(re.sub(pat, "", nm))
    cell = r["name"]
    out += re.findall(r"\[\[File:([^|\]]+?)\.(?:png|gif|jpg)", cell, re.I)
    out += [a.replace("_", " ") for a in re.findall(r"#([^|\]]+)", cell)]
    out += re.findall(r"\{\{\w+\|([^|}]+)", cell)
    return [c.strip() for c in out if c and c.strip()]


result = Counter()
found_rows = []
for o in check["rows"]:
    if o["how"] != "none":
        continue
    r = rows_raw[(o["page"], o["table"], o["nm"])]
    page = o["page"].replace("Template:Skillingbonus/", "SB/")
    stats = STATS.get((page, o["table"]), [])
    fed = [n for s in stats for n in S[s]["bonuses"]]
    hit = None
    for c in candidates(r):
        if norm(c) in base:
            names = base[norm(c)]
            pick = [n for n in names if n in fed] or names
            hit = ("data name", pick[0])
            break
    if hit is None:
        # A generic row: its words name a system the list's stat already draws.
        words = {norm(c) for c in candidates(r)} | {norm(re.sub(r"\[\[[^|\]]*\||\]\]|\[\[", "", r["cat"]))}
        same = [n for n in fed if systems_of[n] & words]
        if same:
            hit = ("system in stat", f"{len(same)} rows of {B[same[0]]['system']}")
    if hit is None:
        for c in candidates(r):
            if norm(c) in idx:
                hit = ("game row, not a source", idx[norm(c)][0][0])
                break
    kind = hit[0] if hit else "not in the game data"
    result[kind] += 1
    found_rows.append({**o, "pass2": kind, "found": hit[1] if hit else ""})
print(dict(result))
by_repo = Counter(x["found"] for x in found_rows if x["pass2"] == "game row, not a source")
print("game rows not reached, by repository:", by_repo.most_common(25))
print("not in game data (sample):", [x["nm"] for x in found_rows if x["pass2"] == "not in the game data"][:60])
(here / "pass2.json").write_text(json.dumps(found_rows, ensure_ascii=False, indent=1), encoding="utf-8")
