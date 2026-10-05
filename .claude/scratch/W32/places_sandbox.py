"""Saves the lists by place to four sandbox pages, drawn by the worktree's
Module:Bonuses with the data inline; nothing else is written. `--go` to save."""
import json, pathlib, re, sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

wt = pathlib.Path(__file__).parents[3]
lua = (wt / "wiki/Module_Bonuses.lua").read_text(encoding="utf-8")
data = json.loads((wt / "generated/exported/1.22/wiki/Bonuses-data.json").read_text(encoding="utf-8"))
BASE = "User:BigCoight/sandbox/Bonus Places"
LISTS = {"Drop Rate": "Drop Rate", "Critical Chance": "Critical Chance", "Kill Per Kill": "Kill Per Kill",
         "Boss Damage": "Boss Damage",
         "STR": "STR"}
w = Wiki(DEFAULT_API)
pages = {}
for title, stat in LISTS.items():
    listed = data["stats"][stat]
    names = set(listed["bonuses"]) | {n for one in listed.get("places", []) for n in one["bonuses"]}
    subset = {"bonuses": {k: v for k, v in data["bonuses"].items() if k in names}, "stats": {stat: listed}}
    draft = lua.replace("local data = mw.loadJsonData(DATA)",
                        "local data = mw.text.jsonDecode([==[" + json.dumps(subset, ensure_ascii=False) + "]==])")
    assert draft != lua
    full = f"{BASE}/{title}"
    call = "{{BonusModifiers|title=" + title + "|stat=" + stat + "}}"
    body = w._call({"action": "expandtemplates", "formatversion": "2", "title": full, "text": call,
                    "prop": "wikitext", "templatesandboxtitle": "Module:Bonuses", "templatesandboxtext": draft,
                    "templatesandboxcontentmodel": "Scribunto"}, post=True)["expandtemplates"]["wikitext"]
    html = w._call({"action": "parse", "formatversion": "2", "title": full, "text": body,
                    "contentmodel": "wikitext", "prop": "text", "disablelimitreport": "1"}, post=True)["parse"]["text"]
    errors = len(re.findall(r'class="(?:error|scribunto-error)', html))
    red = len(re.findall(r'class="new"', html))
    print(f"{full}: {len(body)} chars, errors {errors}, red links {red}, tables {html.count('<table')}")
    if errors or red:
        sys.exit("not saving: errors or red links")
    pages[full] = (f"The {stat} list drawn by place. Compare: "
                   + ", ".join(f"[[{BASE}/{one}]]" for one in LISTS) + ".\n\n" + body)
if "--go" not in sys.argv:
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
for full, text in pages.items():
    rev = w.revisions([full])[full]
    if rev and rev.user != "BigCoight":
        sys.exit(f"{full} last edited by {rev.user}; stopping")
    w.edit(full, text, "Bonus lists by place, for review")
    print("saved", full, w.revisions([full])[full].revid)
