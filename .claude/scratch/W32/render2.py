"""Render Module:Bonuses drafts through TemplateSandbox; nothing is saved.

The draft reads its data inline (the data page is not on the wiki yet): only
the bonuses and stats the calls below use are carried.
"""
import json, pathlib, re, sys
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API

here = pathlib.Path(__file__).parent
wt = pathlib.Path(r"C:/Users/AJZul/Desktop/IdleonWork/wt-W32")
lua = (wt / "wiki/Module_Bonuses.lua").read_text(encoding="utf-8")
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))

MINING = ["Brute Efficiency", "Big Pick", "Copper Collector", "Tool Proficiency", "Iron Ore Card",
          "Void Ore Card", "Viking Cap", "Mining Overalls", "Dirty Coal Miner Baggy Soot Pants",
          "Cavern Trekkers", "Rough Rockers", "Golden Peanut", "Dwarfo Beardus (Bonus 1)",
          "Hearty Diggy", "Stronk Tools", "Void Vial", "Dwarven Supplies (Bonus 1)",
          "Pickaxe Stamp", "Cool Diggy Tool Stamp", "Mining Statue"]
CALLS = {
    "glimbo": "{{#invoke:Bonuses|list|title=Glimbo Bonuses|bonuses=Glimbo Insider Trading Secrets, Glimbo BOGO Offer, Glimbo Coupon}}",
    "mining_names": "{{#invoke:Bonuses|list|title=Mining Power & Efficiency|stat=Mining Efficiency, Mining Power}}",
    "mining_stat": "{{#invoke:Bonuses|list|stat=Mining Efficiency}}",
    "mining_table": "{{#invoke:Bonuses|list|style=table|title=Mining Power & Efficiency|bonuses=" + ", ".join(MINING[:6]) + "}}",
}
wanted_stats = {"Mining Efficiency", "Mining Power"}
names = set(MINING) | {"Glimbo Insider Trading Secrets", "Glimbo BOGO Offer", "Glimbo Coupon"}
for s in wanted_stats:
    names |= set(data["stats"][s]["bonuses"])
subset = {"bonuses": {k: v for k, v in data["bonuses"].items() if k in names},
          "stats": {k: v for k, v in data["stats"].items() if k in wanted_stats}}
draft = lua.replace("local data = mw.loadJsonData(DATA)",
                    "local data = mw.text.jsonDecode([==[" + json.dumps(subset, ensure_ascii=False) + "]==])")
assert draft != lua
w = Wiki(DEFAULT_API)
for name, text in CALLS.items():
    got = w._call({"action": "parse", "format": "json", "formatversion": "2", "text": text,
                   "title": "User:BigCoight/sandbox/Bonuses", "contentmodel": "wikitext",
                   "prop": "text", "disablelimitreport": "1",
                   "templatesandboxtitle": "Module:Bonuses", "templatesandboxtext": draft,
                   "templatesandboxcontentmodel": "Scribunto"}, post=True)
    html = got["parse"]["text"]
    (here / f"render2_{name}.html").write_text(html, encoding="utf-8")
    errors = re.findall(r'class="(?:error|scribunto-error)[^>]*>(.{0,160})', html)
    body = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    leaks = re.findall(r".{0,40}(?:\{\{|\}\}).{0,40}", body)
    cards = len(re.findall(r'class="gt-up-card|class="gt-card"|<tr', html))
    print(f"{name}: {len(html)} bytes, errors {len(errors)}, leaks {len(leaks)}, cards/rows {cards}")
    for one in errors[:5]: print("   E", re.sub("<[^>]+>", "", one))
    for one in leaks[:3]: print("   L", one)
