"""Read-only: every note value classified, from the render diff (render_diff.json) and the Cargo checks.

    python .claude/scratch/W54/classify.py

TableNote classes as in W52's classify_notes.py (repeats, names, replaces, adds, unseen), plus
presentation (pictures, placement, hide, raw rows) and cargo (a Cargo note template's value).
Writes classes.json; prints counts per page.
"""
import collections, difflib, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / ".claude" / "scratch")); sys.path.insert(0, str(ROOT / ".claude" / "scratch" / "W52"))
from classify_notes import PLACEHOLDER, norm  # noqa: E402
from notes_audit import CARGO, PRESENTATION  # noqa: E402
from survey import plain  # noqa: E402

diff = json.loads((HERE / "render_diff.json").read_text(encoding="utf-8"))
chunks: dict[tuple, dict] = {}
for one in diff:
    for c in one.get("chunks", []):
        key = (one["notes"], c["kind"], tuple(c["with"]), tuple(c["without"]))
        chunks.setdefault(key, {"notes": one["notes"], "kind": c["kind"], "with": c["with"], "without": c["without"],
                                "articles": []})["articles"].append(one["article"])
by_page = collections.defaultdict(list)
for one in chunks.values():
    one["with_n"] = norm(" ".join(one["with"]))
    by_page[one["notes"]].append(one)
values = json.loads((HERE / "notes.json").read_text(encoding="utf-8"))
out = []
for row in values:
    field, value, page = row["field"], row["value"], row["page"]
    if row["template"] in CARGO:
        out.append(row | {"class": "cargo"}); continue
    if field in PRESENTATION or field in ("before", "after_row", "anchor"):
        out.append(row | {"class": "presentation"}); continue
    said = norm(plain(value))
    found = [c for c in by_page.get(page, []) if said and said in c["with_n"]]
    rep = [c for c in found if c["kind"].startswith("replaces")]
    if rep:
        best = max(rep, key=lambda c: max((difflib.SequenceMatcher(None, said, norm(l)).ratio() for l in c["without"]), default=0))
        game = max(best["without"], key=lambda l: difflib.SequenceMatcher(None, said, norm(l)).ratio(), default="")
        ratio = difflib.SequenceMatcher(None, said, norm(game)).ratio()
        kind = "repeats" if ratio >= 0.6 else "names" if PLACEHOLDER.match(game.strip()) else "replaces"
        out.append(row | {"class": kind, "game": game, "ratio": round(ratio, 2)})
    elif found:
        out.append(row | {"class": "adds"})
    else:
        out.append(row | {"class": "unseen"})
(HERE / "classes.json").write_text(json.dumps(out, indent=0, ensure_ascii=False), encoding="utf-8")
print(len(out), dict(collections.Counter(o["class"] for o in out)))
table = collections.defaultdict(collections.Counter)
for o in out: table[o["page"] if o["page"].startswith("Data:") else "(NPC pages)"][o["class"]] += 1
for page, got in sorted(table.items(), key=lambda kv: -sum(kv[1].values())):
    print(f"  {page.removeprefix('Data:'):30} {sum(got.values()):4}  " + ", ".join(f"{k} {v}" for k, v in got.most_common()))
