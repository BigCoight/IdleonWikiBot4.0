"""Four layouts of one list, each on its own sandbox page; nothing else is written.

The draft module is today's Module:Bonuses with a `layout=` argument, rendered
through TemplateSandbox with the data inline, and saved as expanded output.
"""
import json, pathlib, re, sys
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API

here = pathlib.Path(__file__).parent
wt = pathlib.Path(r"C:/Users/AJZul/Desktop/IdleonWork/wt-W32")
s = (wt / "wiki/Module_Bonuses.lua").read_text(encoding="utf-8")
start = s.index("    local rows = {}\n    for _, name in ipairs(names) do rows[#rows + 1] = row(name, data) end")
end = s.index("    if #also > 0 then")
lua = s[:start] + (here / "layouts_lua.txt").read_text(encoding="utf-8") + s[end:]
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))
stats = {"Drop Rate"}
names = {n for st in stats for n in data["stats"][st]["bonuses"]}
subset = {"bonuses": {k: v for k, v in data["bonuses"].items() if k in names},
          "stats": {k: v for k, v in data["stats"].items() if k in stats}}
draft = lua.replace("local data = mw.loadJsonData(DATA)",
                    "local data = mw.text.jsonDecode([==[" + json.dumps(subset, ensure_ascii=False) + "]==])")
assert draft != lua
BASE = "User:BigCoight/sandbox/Bonus Layouts"
LAYOUTS = {
    "One row per formula term": "terms",
    "Grouped by system": "system",
    "Grouped by family, light headings": "family",
    "Grouped by family, collapsible": "familycollapsed",
    "Grouped by system, light headings": "systemlight",
    "Summary then detail": "summary",
    "Icon grid for items": "grid",
    "As published today": "",
}
w = Wiki(DEFAULT_API)
pages = {}
for title, layout in LAYOUTS.items():
    call = "{{#invoke:Bonuses|list|title=Drop Rate Sources|stat=Drop Rate" + (f"|layout={layout}" if layout else "") + "}}"
    got = w._call({"action": "expandtemplates", "formatversion": "2", "title": f"{BASE}/{title}", "text": call,
                   "prop": "wikitext", "templatesandboxtitle": "Module:Bonuses", "templatesandboxtext": draft,
                   "templatesandboxcontentmodel": "Scribunto"}, post=True)
    body = got["expandtemplates"]["wikitext"]
    html = w._call({"action": "parse", "formatversion": "2", "title": f"{BASE}/{title}", "text": body,
                    "contentmodel": "wikitext", "prop": "text", "disablelimitreport": "1"}, post=True)["parse"]["text"]
    errors = len(re.findall(r'class="(?:error|scribunto-error)', html))
    rows = len(re.findall(r"<tr", html))
    red = len(re.findall(r'class="new"', html))
    print(f"{title}: {len(body)} chars, errors {errors}, table rows {rows}, red links {red}")
    pages[title] = (f"The Drop Rate list drawn as: '''{title}'''. Compare: "
                    + ", ".join(f"[[{BASE}/{one}]]" for one in LAYOUTS) + ".\n\n" + body)
if "--go" not in sys.argv:
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
for title, text in pages.items():
    full = f"{BASE}/{title}"
    rev = w.revisions([full])[full]
    if rev and rev.user != "BigCoight":
        sys.exit(f"{full} last edited by {rev.user}")
    w.edit(full, text, "Bonus list layouts for comparison")
    print("saved", full, w.revisions([full])[full].revid)
