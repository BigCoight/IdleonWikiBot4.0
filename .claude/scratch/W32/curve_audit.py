"""Every system whose listed rows have a mark and no curve: the repository, its
model's curve-like fields, and the fill repository that names it. Sends nothing."""
import collections, json, pathlib, re, typing

from idleonwikibot.core.wiki.subjects.bonuses import bonus_systems
from idleonwikibot.repos.registry import all_repositories

wt = pathlib.Path(__file__).parents[3]
data = json.loads((wt / "generated/exported/1.22/wiki/Bonuses-data.json").read_text(encoding="utf-8"))
listed = set()
for one in data["stats"].values():
    listed |= set(one["bonuses"])
    for place in one.get("places", []):
        listed |= set(place["bonuses"])
missing = collections.Counter()
for name, bonus in data["bonuses"].items():
    if name in listed and re.search(r"[{}$]", bonus.get("text", "")) and "curve" not in bonus and "amount" not in bonus and "fixed" not in bonus and "tiers" not in bonus and "secondCurve" not in bonus:
        missing[bonus["system"]] += 1
systems, _ = bonus_systems()
repo_of = {one.system: one.repository for one in systems.values()}
classes = {cls.__name__: cls for cls in all_repositories()}
fills = {name: cls for name, cls in classes.items() if "Fill" in name}
CURVY = re.compile(r"scal|curve|per_level|increment|x1|fill|growth|func", re.I)


def model_of(cls):
    for base in getattr(cls, "__orig_bases__", ()):
        args = typing.get_args(base)
        if args:
            return args[0]
    return None


def curvy_fields(model, path="", seen=None):
    seen = seen or set()
    if model is None or model in seen or not hasattr(model, "model_fields"):
        return []
    seen.add(model)
    found = []
    for field, info in model.model_fields.items():
        text = str(info.annotation)
        if CURVY.search(field) or "Scaling" in text:
            found.append(path + field)
        for arg in typing.get_args(info.annotation) or (info.annotation,):
            for inner in typing.get_args(arg) or (arg,):
                if hasattr(inner, "model_fields") and inner.__name__ != "Scaling":
                    found += curvy_fields(inner, f"{path}{field}.", seen)
    return found


for system, count in missing.most_common():
    repo = repo_of.get(system, "?")
    cls = classes.get(repo)
    fields = curvy_fields(model_of(cls)) if cls else []
    stem = re.sub(r"Repo$", "", repo)
    fill = [name for name in fills if name.startswith(stem[:8])]
    print(f"{count:4} {system:26} {repo:30} fields={fields[:4]} fill={fill}")
