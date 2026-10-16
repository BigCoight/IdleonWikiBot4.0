import sys, time
sys.path.insert(0, ".")
from idleonwikibot.repos.version import Version
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.subjects import pack_mule_search as S

src = Source.for_version(Version("1.22"))
rec = dict(src.repo(AnvilRecipeRepo).items())
recipes = {k: S.Recipe(o.tab, o.level_req_to_craft, tuple((c.item, int(c.quantity)) for c in o.components)) for k, o in rec.items()}
names = {k: str(o.display_name or k) for k, o in rec.items()}
hard_names = {"Birthday Hat"} | {n for n in names.values() if n.endswith("NPC Token")}
mats = {c for r in recipes.values() for c, _ in r.components if c not in recipes}
hard = {k for k, n in names.items() if n in hard_names} | {m for m in mats if m.startswith("NPCtoken")}
print(len(hard), "hard keys")
for tab in (2, 3, 4):
    t0 = time.time()
    pool = S.available(recipes, tab, frozenset(hard))
    c = S.choose(recipes, tab, frozenset(hard), 110)
    print(tab, "pool", len(pool), "->", None if c is None else (len(c.recipes), c.materials, c.stack), round(time.time() - t0, 1), "s")
