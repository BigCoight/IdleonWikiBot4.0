"""W27: the Bestiary and Bestiary/Table drawn on the sandbox, and the change list.

    python .claude/scratch/w27_sandbox.py          dry run: the plan and sizes, nothing sent
    python .claude/scratch/w27_sandbox.py --go     create the module and write the sandbox pages

`Module:Bestiary` is created (a new page nothing reads) if it is not on the wiki; one the bot made
is updated from the local file, and one anyone else touched is refused. The sandbox pages call
it. Pages written, all under `User:BigCoight/sandbox/Bestiary/`: `Bestiary entry` (the tile template,
with the `Tooltip` parameter and without the tile's purple square), `Bestiary`, `Bestiary Table`
(cards), `Bestiary Table numbers` (`style=numbers`), and `Changes` (every changed line of every
live page: removed red, added green).
"""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

BOX = "User:BigCoight/sandbox/Bestiary/"
SUMMARY = "Bestiary: tiles and table drawn from the enemy data (sandbox)"
MODULE_TITLE = "Module:Bestiary"
MODULE = pathlib.Path("wiki/Module_Bestiary.lua")

OLD_TOOLTIP = "{{#invoke:Area|getAreaTooltipHtml|{{{Area}}}}}"
NEW_TOOLTIP = "{{{Tooltip|{{#invoke:Area|getAreaTooltipHtml|{{{Area|}}}}}}}}"
OLD_TILE = '<div class="tile-halves">'
NEW_TILE = '<div class="tile-halves"{{#if:{{{Flat|}}}| style="background: none;"}}>'

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict | None:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else None


def scan(html: str) -> dict[str, int]:
    return {"error": html.count('class="error"'), "scribunto": html.count("scribunto-error"),
            "bad number": html.count("BAD NUMBER"), "1 in INF": html.count("1 in INF"),
            "{{": html.count("{{"), "|*}}": html.count("|*}}"), "UNIQ": html.count("UNIQ")}


live = {t: w.read(t) or "" for t in ("Bestiary", "Bestiary/Table", "Template:Bestiary/entry")}
revisions = {t: revision(t) for t in live}
template = live["Template:Bestiary/entry"]
assert template.count(OLD_TOOLTIP) == 1 and template.count(OLD_TILE) == 1, "the live tile template is not the one read"
entry = template.replace(OLD_TOOLTIP, NEW_TOOLTIP, 1).replace(OLD_TILE, NEW_TILE, 1)

head = live["Bestiary"].split("{{Special/FeaturesBox", 1)[0]
article = head + "{{#invoke:Bestiary|boxes}}\n"
table_article = "{{#invoke:Bestiary|table}}\n\n[[Category:Enemies]]\n"
assert "[[Category:Enemies]]" in live["Bestiary/Table"]

lua = MODULE.read_text(encoding="utf-8")
pages = {
    BOX + "Bestiary entry": entry,
    BOX + "Bestiary": head + "{{#invoke:Bestiary|boxes|entry=" + BOX + "Bestiary entry}}\n",
    BOX + "Bestiary Table": "{{#invoke:Bestiary|table}}\n",
    BOX + "Bestiary Table numbers": "{{#invoke:Bestiary|table|style=numbers}}\n",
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


changes = ["Every change the Bestiary work would make to the live wiki. Red is removed, green is added.\n"]
changes.append(change_block("Bestiary", live["Bestiary"], article))
changes.append(change_block("Bestiary/Table", live["Bestiary/Table"], table_article))
changes.append(change_block("Template:Bestiary/entry", live["Template:Bestiary/entry"], entry))
module_box = 'style="font-family:monospace;white-space:pre-wrap;padding:0 4px;background:#d7ffd7;"'
changes.append("== [[Module:Bestiary]] (new page, created) ==\n"
               f"{len(lua.splitlines())} lines. Draws the boxes and the table from "
               "[[Module:Enemy/data.json]].\n"
               '<div class="mw-collapsible mw-collapsed" style="margin:4px 0;">\n'
               f"<div {module_box}><nowiki>" + nowiki(lua) + "</nowiki></div></div>")
pages[BOX + "Changes"] = "\n\n".join(changes) + "\n"

module_now = revision(MODULE_TITLE)
print("live:", {t: (len(text), revisions[t]["revid"], revisions[t]["user"]) for t, text in live.items()})
print(f"  {MODULE_TITLE}: {'exists, ' + str(module_now) if module_now else 'free'}; local file {len(lua)} bytes")
for title, text in pages.items():
    print(f"  {len(text):9,} bytes  {title}")
if not go:
    print("\nnothing was sent. Pass --go to send it.")
    raise SystemExit(0)

w.log_in(*upload.credentials(None, None))
if module_now is None:
    w.edit(MODULE_TITLE, lua, "Module:Bestiary: the Bestiary and its table drawn from Module:Enemy/data.json")
    print("  created", MODULE_TITLE)
elif (w.read(MODULE_TITLE) or "").strip() != lua.strip():
    if module_now["user"] != "BigCoight":
        raise SystemExit(f"{MODULE_TITLE} was edited by {module_now['user']}: it was not touched")
    w.edit(MODULE_TITLE, lua, "Module:Bestiary: a tile background option")
    print("  updated", MODULE_TITLE)
for title, text in pages.items():
    w.edit(title, text, SUMMARY)
    print("  wrote", title)
for title in pages:
    html = w.rendered(title)
    hovers = html.count('data-simple-tooltip="<div class=') + html.count('data-simple-tooltip="&lt;div class=')
    print(f"  {title}: {len(html):,} bytes, {scan(html)}, tiles {html.count('tile-halves')}, hovers {hovers}")
