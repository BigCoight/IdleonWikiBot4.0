"""Publishes Module:Bonuses/data.json then Module:Bonuses on their live revisions,
purges, and re-checks the sandbox lists (template calls; nothing else is saved).
Dry run without `--go`."""
import json, pathlib, re, sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

wt = pathlib.Path(__file__).parents[3]
DATA, MOD = "Module:Bonuses/data.json", "Module:Bonuses"
EXPECTED = {DATA: 101511, MOD: 101512}
new_data = (wt / "generated/exported/1.22/wiki/Bonuses-data.json").read_text(encoding="utf-8")
new_mod = (wt / "wiki/Module_Bonuses.lua").read_text(encoding="utf-8")
BASE = "User:BigCoight/sandbox/Bonus Places"
LISTS = ["Drop Rate", "Critical Chance", "Kill Per Kill", "Boss Damage", "STR"]
w = Wiki(DEFAULT_API)

revs = {t: w.revisions([t])[t] for t in (DATA, MOD)}
for title, rev in revs.items():
    print(f"{title}: live rev {rev.revid} by {rev.user}")
    if rev.revid != EXPECTED[title]:
        sys.exit(f"{title} moved since the last publish ({rev.revid}); stopping")
nd = json.loads(new_data)
curved = sum(1 for one in nd["bonuses"].values() if any(k in one for k in ("curve", "secondCurve", "fixed", "tiers")))
print(f"data: {len(nd['bonuses'])} bonuses, {curved} with a curve, a fixed amount or tiers; {len(new_data)} bytes")
if "--go" not in sys.argv:
    sys.exit("dry run")

w.log_in(*upload.credentials(None, None))
for title, text, model, summary in [
    (DATA, new_data, "json", "Bonus data from the game: each bonus's curve, fixed amount or tiers, "
                             "read from its system's own fields and fills"),
    (MOD, new_mod, "", "Bonus lists: calculators fill every mark (`{`, `}`, `$`), tiers and fixed amounts; "
                       "places that add share one table"),
]:
    if w.revisions([title])[title].revid != revs[title].revid:
        sys.exit(f"{title} moved; stopping")
    w.edit(title, text, summary, content_model=model)
    print("saved", title, w.revisions([title])[title].revid)
(wt / "wiki/Module_Bonuses.lua").write_text(w.read(MOD), encoding="utf-8")

pages = [f"{BASE}/{one}" for one in LISTS]
w._call({"action": "purge", "titles": "|".join([MOD, DATA, "Template:BonusModifiers", *pages]),
         "formatversion": "2"}, post=True)
for title in pages:
    parsed = w._call({"action": "parse", "formatversion": "2", "page": title, "prop": "text|wikitext",
                      "disablelimitreport": "1"}, post=True)["parse"]
    html = parsed["text"]
    print(f"{title}: source {parsed['wikitext'].strip()!r}, errors "
          f"{len(re.findall(r'class=\"(?:error|scribunto-error)', html))}, red links "
          f"{len(re.findall(r'class=\"new\"', html))}, tables {html.count('<table')}, "
          f"level boxes {html.count('gtc-field')}")
