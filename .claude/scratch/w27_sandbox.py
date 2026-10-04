"""W27: the Bestiary and Bestiary/Table drawn on the sandbox, and the change list.

    python .claude/scratch/w27_sandbox.py          dry run: the plan, sizes and counts, nothing sent
    python .claude/scratch/w27_sandbox.py --go     write the sandbox pages

`Module:Bestiary` is not on the wiki yet, so each sandbox page holds what a call of it draws, as
static wikitext: the draft module runs in the Scribunto console (`action=scribunto-console`,
which saves nothing) against the live `Module:Enemy/data.json`. The tiles use a sandbox copy of
`Template:Bestiary/entry` with the new `Tooltip` parameter.

Pages written, all under `User:BigCoight/sandbox/W27/`: `Bestiary entry` (the template),
`Bestiary`, `Bestiary Table` (the content's own choice of form), `Bestiary Table numbers`
(`style=numbers`), and `Changes` (every changed line of every live page: removed red, added
green).
"""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
from draft_module import _lua  # noqa: E402
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

BOX = "User:BigCoight/sandbox/W27/"
SUMMARY = "W27: the Bestiary and Bestiary/Table drawn from the enemy data (sandbox)"
MODULE = pathlib.Path("wiki/Module_Bestiary.lua")

OLD_TOOLTIP = "{{#invoke:Area|getAreaTooltipHtml|{{{Area}}}}}"
NEW_TOOLTIP = "{{{Tooltip|{{#invoke:Area|getAreaTooltipHtml|{{{Area|}}}}}}}}"

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0]


def console(lua: str, function: str, args: dict[str, str] | None = None) -> str:
    token = w._call({"action": "query", "format": "json", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
    lua_args = ", ".join(f"[ {_lua(k)} ] = {_lua(v)}" for k, v in (args or {}).items())
    question = f"=p.{function}(mw.getCurrentFrame():newChild{{title = 'Draft', args = {{{lua_args}}}}})"
    got = w._call({"action": "scribunto-console", "format": "json", "title": "Module:Bestiary", "content": lua,
                   "question": question, "token": token, "clear": "1"}, post=True)
    if got.get("type") != "normal":
        raise SystemExit(f"{function}: {got.get('message') or got}")
    return str(got["print"] + got["return"])


STYLES = re.compile("'\"`UNIQ--templatestyles-[0-9a-f]+-QINU`\"'")


def static(text: str) -> str:
    """A console result as wikitext: the TemplateStyles strip marker as the tag it stands for."""
    return STYLES.sub('<templatestyles src="Template:GameTable/styles.css" />', text)


def scan(html: str) -> dict[str, int]:
    return {"error": html.count('class="error"'), "scribunto": html.count("scribunto-error"),
            "bad number": html.count("BAD NUMBER"), "1 in INF": html.count("1 in INF"),
            "{{": html.count("{{"), "|*}}": html.count("|*}}")}


live = {t: w.read(t) or "" for t in ("Bestiary", "Bestiary/Table", "Template:Bestiary/entry")}
revisions = {t: revision(t) for t in live}
assert live["Template:Bestiary/entry"].count(OLD_TOOLTIP) == 1, "the live tile template is not the one read"
entry = live["Template:Bestiary/entry"].replace(OLD_TOOLTIP, NEW_TOOLTIP, 1)

head = live["Bestiary"].split("{{Special/FeaturesBox", 1)[0]
article = head + "{{#invoke:Bestiary|boxes}}\n"
table_article = "{{#invoke:Bestiary|table}}\n\n[[Category:Enemies]]\n"
assert "[[Category:Enemies]]" in live["Bestiary/Table"]

lua = MODULE.read_text(encoding="utf-8")
assert lua.count("title = 'Bestiary/entry'") == 2
sandbox_lua = lua.replace("title = 'Bestiary/entry'", f"title = '{BOX}Bestiary entry'")
tables = static(console(lua, "table"))
tables_numbers = static(console(lua, "table", {"style": "numbers"}))

pages = {
    BOX + "Bestiary entry": entry,
    BOX + "Bestiary": head,
    BOX + "Bestiary Table": tables + "\n",
    BOX + "Bestiary Table numbers": tables_numbers + "\n",
}


def nowiki(text: str) -> str:
    return text.replace("</nowiki>", "&lt;/nowiki&gt;")


def change_block(title: str, old: str, new: str) -> str:
    lines = list(difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=0))
    removed = [line[1:] for line in lines if line.startswith("-") and not line.startswith("---")]
    added = [line[1:] for line in lines if line.startswith("+") and not line.startswith("+++")]
    out = [f"== [[{title}]] ==", f"{len(removed)} lines removed, {len(added)} added "
           f"(revision {revisions[title]['revid']}, last edited by {revisions[title]['user']})."]
    box = 'style="font-family:monospace;white-space:pre-wrap;padding:0 4px;background:%s;"'
    if removed:
        out.append(f'<div {box % "#ffd7d7"}><nowiki>' + nowiki("\n".join(removed)) + "</nowiki></div>")
    if added:
        out.append(f'<div {box % "#d7ffd7"}><nowiki>' + nowiki("\n".join(added)) + "</nowiki></div>")
    return "\n".join(out)


changes = ["Every change W27 would make to the live wiki. Red is removed, green is added.\n"]
changes.append(change_block("Bestiary", live["Bestiary"], article))
changes.append(change_block("Bestiary/Table", live["Bestiary/Table"], table_article))
changes.append(change_block("Template:Bestiary/entry", live["Template:Bestiary/entry"], entry))
module_box = 'style="font-family:monospace;white-space:pre-wrap;padding:0 4px;background:#d7ffd7;"'
changes.append("== [[Module:Bestiary]] (new page) ==\n"
               f"{len(lua.splitlines())} lines, new. Draws the boxes and the table from "
               "[[Module:Enemy/data.json]].\n"
               '<div class="mw-collapsible mw-collapsed" style="margin:4px 0;">\n'
               f"<div {module_box}><nowiki>" + nowiki(lua) + "</nowiki></div></div>")
pages[BOX + "Changes"] = "\n\n".join(changes) + "\n"

print("live:", {t: (len(text), revisions[t]["revid"], revisions[t]["user"]) for t, text in live.items()})
for title, text in pages.items():
    print(f"  {len(text):9,} bytes  {title}")
print(f"new article Bestiary: {len(article)} bytes (was {len(live['Bestiary'])}); "
      f"Bestiary/Table: {len(table_article)} bytes (was {len(live['Bestiary/Table'])})")
if not go:
    print("\nnothing was sent. Pass --go to write the sandbox pages.")
    raise SystemExit(0)

w.log_in(*upload.credentials(None, None))
# The tiles use the sandbox template, so it is written before the boxes are drawn.
w.edit(BOX + "Bestiary entry", entry, SUMMARY)
print("  wrote", BOX + "Bestiary entry")
pages[BOX + "Bestiary"] = head + static(console(sandbox_lua, "boxes"))
for title, text in pages.items():
    if title != BOX + "Bestiary entry":
        w.edit(title, text, SUMMARY)
        print("  wrote", title)
for title in pages:
    html = w.rendered(title)
    hovers = html.count('data-simple-tooltip="<div class=') + html.count("data-simple-tooltip=\"&lt;div class=")
    print(f"  {title}: {len(html):,} bytes, {scan(html)}, tiles {html.count('tile-halves')}, hovers {hovers}")
