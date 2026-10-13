"""Read-only: each wiki-name note searched for in the game's bundle and sections (whole and as a substring)."""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.extract.source import load_bundle
SECTIONS = pathlib.Path(sys.argv[1])
PAGES = ["Farming", "Area", "Boss", "Worship", "Coral Reef", "Arcade", "Skilling", "Minigames", "Dungeons",
         "Construction", "Gallery", "Breeding"]
v = json.load(open(HERE / "notes.json", encoding="utf-8"))

def plain(s):
    s = re.sub(r"\{\{(?:Icons|ItemDisplay|Area)\|([^}|]*)[^}]*\}\}", r"\1", s)
    s = re.sub(r"\[\[(?:File|Image):[^\]]*\]\]", "", s)
    s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s); s = re.sub(r"\[\[([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>|'''|''", "", s)
    return re.sub(r"\s+", " ", s).strip()

def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower().replace("_", " ")).strip()
hay = norm(load_bundle().data.decode("utf-8", "replace"))
for f in SECTIONS.glob("*.json"):
    hay += " | " + norm(f.read_text(encoding="utf-8"))
out = collections.defaultdict(list)
for x in v:
    if not any(x["page"] == f"Data:{p} Notes" for p in PAGES): continue
    if x["field"] in ("img", "image", "hide", "link", "picture", "x", "y", "anchor", "row"): continue
    p = plain(x["value"])
    found = bool(p) and len(norm(p)) >= 4 and (" " + norm(p) + " ") in (" " + hay + " ")
    out[(x["page"][5:-6], x["template"], x["field"])].append((x["row"], p, found))
res = {}
for k, rows in sorted(out.items()):
    hit = [r for r in rows if r[2]]
    print(f"{k[0]} | {k[1]} | {k[2]}: {len(rows)} notes, {len(hit)} found in the game")
    for r in hit[:6]: print("     IN GAME:", r[0][:30], "->", r[1][:70])
    for r in [r for r in rows if not r[2]][:3]: print("     not:", r[0][:30], "->", r[1][:70])
    res["|".join(k)] = rows
(HERE / "names.json").write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
