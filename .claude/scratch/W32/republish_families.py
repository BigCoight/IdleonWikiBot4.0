"""Republish Module:Bonuses/data.json and Module:Bonuses on their live revisions."""
import difflib, json, pathlib, sys
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
wt = pathlib.Path(r"C:/Users/AJZul/Desktop/IdleonWork/wt-W32")
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
DATA, MOD, TPL = "Module:Bonuses/data.json", "Module:Bonuses", "Template:BonusModifiers"
new_data = (wt / "generated/exported/1.22/wiki/Bonuses-data.json").read_text(encoding="utf-8")
new_mod = (wt / "wiki/Module_Bonuses.lua").read_text(encoding="utf-8")
new_tpl = (wt / "wiki/Template_BonusModifiers.wiki").read_text(encoding="utf-8")
revs = {t: w.revisions([t])[t] for t in (DATA, MOD, TPL)}
live_data, live_mod = json.loads(w.read(DATA)), w.read(MOD)
nd = json.loads(new_data)
added = set(nd["bonuses"]) - set(live_data["bonuses"]); removed = set(live_data["bonuses"]) - set(nd["bonuses"])
changed = [k for k in set(nd["bonuses"]) & set(live_data["bonuses"]) if nd["bonuses"][k] != live_data["bonuses"][k]]
print(f"{DATA} rev {revs[DATA].revid} by {revs[DATA].user}: +{len(added)} -{len(removed)} ~{len(changed)} bonuses; stats {len(live_data['stats'])} -> {len(nd['stats'])}")
print("  changed fields:", sorted({f for k in changed for f in set(nd['bonuses'][k]) ^ set(live_data['bonuses'][k]) | {f for f in nd['bonuses'][k] if nd['bonuses'][k].get(f) != live_data['bonuses'][k].get(f)}}))
print("  removed sample:", sorted(removed)[:8])
print(f"{MOD} rev {revs[MOD].revid} by {revs[MOD].user}:")
print("".join(difflib.unified_diff(live_mod.splitlines(True), new_mod.splitlines(True), n=1)))
live_tpl = w.read(TPL)
print(f"{TPL} rev {revs[TPL].revid} by {revs[TPL].user}:")
print("".join(difflib.unified_diff(live_tpl.splitlines(True), new_tpl.splitlines(True), n=1)))
print("stats with percent:", sum(1 for v in nd["stats"].values() if v.get("percent")))
if not go:
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
for title, text, model, summary in [
    (DATA, new_data, "json", "Bonus data from the game: each bonus's family; rules a stat reads join its rows; statue, cloud, jelly and shiny pet sources; twin rows merged"),
    (MOD, new_mod, "", "Bonus lists: rows grouped by family, each closed until its heading is clicked, at fixed column widths"),
    (TPL, new_tpl, "", "Doc: the table's family grouping"),
]:
    if w.revisions([title])[title].revid != revs[title].revid:
        sys.exit(f"{title} moved; stopping")
    w.edit(title, text, summary, content_model=model)
    print("saved", title, w.revisions([title])[title].revid)
(wt / "wiki/Module_Bonuses.lua").write_text(w.read(MOD), encoding="utf-8")
(wt / "wiki/Template_BonusModifiers.wiki").write_text(w.read(TPL), encoding="utf-8")
