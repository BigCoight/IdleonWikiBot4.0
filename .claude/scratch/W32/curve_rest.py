"""For each system still without curves: a listed row's exported fields and text. Sends nothing."""
import collections, json, pathlib, re

from idleonwikibot.core.wiki.subjects.bonuses import bonus_systems
from idleonwikibot.repos.base import Loader
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.version import Version

wt = pathlib.Path(__file__).parents[3]
data = json.loads((wt / "generated/exported/1.22/wiki/Bonuses-data.json").read_text(encoding="utf-8"))
listed = set()
for one in data["stats"].values():
    listed |= set(one["bonuses"])
    for place in one.get("places", []):
        listed |= set(place["bonuses"])
missing = collections.defaultdict(list)
for name, bonus in data["bonuses"].items():
    if name in listed and re.search(r"[{}$]", bonus.get("text", "")) and "curve" not in bonus and "amount" not in bonus:
        missing[bonus["system"]].append(name)
systems, _ = bonus_systems()
repo_of = {one.system: one.repository for one in systems.values()}
loader = Loader.for_version(Version("1.22"))
classes = {cls.__name__: cls for cls in all_repositories()}
stats = loader.get(StatBonusRepo).as_list
key_of = {}
for stat in stats:
    for grant in stat.grants:
        key_of.setdefault((grant.repository, grant.name), (grant.key, grant.slot, grant.term))
for system, names in sorted(missing.items(), key=lambda pair: -len(pair[1])):
    repo = repo_of.get(system, "?")
    cls = classes.get(repo)
    print(f"== {len(names)} {system} ({repo})")
    shown = 0
    for name in names:
        base = data["bonuses"][name].get("item") or name
        hit = next((v for (r, n), v in key_of.items() if r == repo and n.lower().replace("_", " ") in (base.lower(), name.lower())), None)
        row = None
        if cls is not None and hit:
            held = loader.get(cls)
            one = held.by_key.get(hit[0])
            row = one.model_dump(by_alias=True, mode="json") if one is not None else None
        text = data["bonuses"][name]["text"][:90]
        fields = {k: v for k, v in (row or {}).items() if isinstance(v, int | float) and not isinstance(v, bool)}
        print(f"   {name[:34]:34} | {text} | slot {hit[1] if hit else '?'} | {json.dumps(fields)[:160]}")
        shown += 1
        if shown == 2:
            break
