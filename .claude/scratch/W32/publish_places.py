"""Publishes Module:Bonuses/data.json then Module:Bonuses on their live revisions,
purges, re-checks the lists, and re-saves the sandbox lists from the live pages.
Dry run without `--go`."""
import json, pathlib, re, sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

wt = pathlib.Path(__file__).parents[3]
DATA, MOD = "Module:Bonuses/data.json", "Module:Bonuses"
EXPECTED = {DATA: 101491, MOD: 101492}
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
live = json.loads(w.read(DATA))
nd = json.loads(new_data)
print(f"data: bonuses {len(live['bonuses'])} -> {len(nd['bonuses'])}, stats {len(live['stats'])} -> {len(nd['stats'])}, "
      f"stats with places {sum(1 for v in nd['stats'].values() if v.get('places'))}, {len(new_data)} bytes")
if "--go" not in sys.argv:
    sys.exit("dry run")

w.log_in(*upload.credentials(None, None))
for title, text, model, summary in [
    (DATA, new_data, "json", "Bonus data from the game: where each bonus counts (dungeons, caverns, maps, worlds) "
                             "and whether a place replaces the stat; Boss Damage; dungeon passive stats and RNG items"),
    (MOD, new_mod, "", "Bonus lists: a list per place below the main one; level calculators on family rows; "
                       "only-against remarks"),
]:
    if w.revisions([title])[title].revid != revs[title].revid:
        sys.exit(f"{title} moved; stopping")
    w.edit(title, text, summary, content_model=model)
    print("saved", title, w.revisions([title])[title].revid)
(wt / "wiki/Module_Bonuses.lua").write_text(w.read(MOD), encoding="utf-8")

w._call({"action": "purge", "titles": f"{MOD}|{DATA}|Template:BonusModifiers", "formatversion": "2"}, post=True)
for stat in LISTS:
    full = f"{BASE}/{stat}"
    call = "{{BonusModifiers|title=" + stat + "|stat=" + stat + "}}"
    body = w._call({"action": "expandtemplates", "formatversion": "2", "title": full, "text": call,
                    "prop": "wikitext"}, post=True)["expandtemplates"]["wikitext"]
    html = w._call({"action": "parse", "formatversion": "2", "title": full, "text": body,
                    "contentmodel": "wikitext", "prop": "text", "disablelimitreport": "1"}, post=True)["parse"]["text"]
    errors = len(re.findall(r'class="(?:error|scribunto-error)', html))
    red = len(re.findall(r'class="new"', html))
    print(f"live {stat}: errors {errors}, red links {red}, tables {html.count('<table')}, "
          f"level boxes {html.count('gtc-field')}")
    if errors or red:
        sys.exit("not saving the sandbox: errors or red links")
    text = (f"The {stat} list as the live [[Module:Bonuses]] draws it. Compare: "
            + ", ".join(f"[[{BASE}/{one}]]" for one in LISTS) + ".\n\n" + body)
    rev = w.revisions([full])[full]
    if rev and rev.user != "BigCoight":
        sys.exit(f"{full} last edited by {rev.user}; stopping")
    w.edit(full, text, "Bonus lists by place, as the live module draws them")
    print("saved", full, w.revisions([full])[full].revid)
