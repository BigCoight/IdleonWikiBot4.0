"""Per list with hand rows: each stat's term heads (resolved and not), and name matches."""
import collections, json, pathlib, re, sys
from idleonwikibot.core.wiki.notes import note_calls
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
LIVE = pathlib.Path(".claude/scratch/W55/live")
d = json.load(open(".claude/scratch/W55/survey.json", encoding="utf-8"))
def split(s): return [x.strip() for x in (s or "").split(",") if x.strip()]
liststats = collections.defaultdict(set)
for c in json.loads((LIVE / "calls.json").read_text(encoding="utf-8")):
    calls, _ = note_calls(c["call"], c["call"][2:].split("|")[0].strip())
    if calls: liststats[calls[0].named.get("title") or calls[0].named.get("stat") or ""].update(split(calls[0].named.get("stat")))
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
byname = {s.name: s for s in repo.as_list if s.name}; byid = {s.id: s for s in repo.as_list}
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
out = []
for title in sorted({x["list"] for x in d["hand"]}):
    out.append(f"\n### {title}")
    grants = []
    for s in sorted(liststats[title]):
        st = byname[s]; seen = [st.id]
        todo = list(st.includes)
        grants += st.grants
        heads = collections.Counter(re.sub(r"\(.*", "", g.term) for g in st.grants)
        out.append(f"  [{s}] {st.id} heads: " + ", ".join(f"{h}×{n}" for h, n in sorted(heads.items())))
    for x in [x for x in d["hand"] if x["list"] == title]:
        k = norm(re.sub(r"\(\d\)", "", x["key"]))
        twins = sorted({g.name for g in grants if k and (k in norm(g.name) or norm(g.name) in k) and len(norm(g.name)) > 3})
        out.append(f"  - {x['key']}" + (f"  TWIN? {twins[:4]}" if twins else ""))
pathlib.Path(".claude/scratch/W55/heads.txt").write_text("\n".join(out), encoding="utf-8")
