"""Render the enemy module's draft against the live wiki, and set it beside the live pages. Read-only.

    python .claude/scratch/enemy_render.py [Title ...]

The draft module goes to `action=parse` through TemplateSandbox with the data
inlined in place of `mw.loadJsonData`, so nothing is saved: not the module, not
its data page. Each page is parsed under a sandbox title, so no store runs.

For each title: the infobox's data lines and the drop table's rows, ours against
the live page's, and every error, leaked brace, `<BAD NUMBER>` and `1 in INF`.
Writes the rendered HTML under `.claude/scratch/enemy_renders/`.
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.enemy import enemy_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OUT = pathlib.Path(".claude/scratch/enemy_renders")
OUT.mkdir(exist_ok=True)
SANDBOX = "User:BigCoight/sandbox/Enemy/"
DEFAULT = ["Frog", "Baby Troll", "Crystal Carrot", "King Doot", "Baba Yaga", "Trench Fish", "Verminous",
           "Rift Slug", "Shell Snake", "Snowman"]

SUMMARY = "--all" in sys.argv
if SUMMARY:
    fetched = json.loads(pathlib.Path(sys.argv[sys.argv.index("--all") + 1]).read_text(encoding="utf-8"))
    titles = sorted(set(fetched["Template:InfoEnemy"]) | {"Verminous"})
else:
    titles = sys.argv[1:] or DEFAULT
source = Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections")))
page = json.loads(enemy_data(source, "1.22").text)
wanted = [one for one in page["enemies"] if one["page"] in titles]
inline = json.dumps({"enemies": wanted, "tables": page["tables"]}, ensure_ascii=False)
lua = pathlib.Path("wiki/Module_Enemy.lua").read_text(encoding="utf-8")
lua = lua.replace("mw.loadJsonData('Module:Enemy/data.json')", "mw.text.jsonDecode([==[" + inline + "]==])")


def parse(title: str, text: str, sandbox: bool) -> str:
    asked = {"action": "parse", "format": "json", "title": title, "text": text,
             "contentmodel": "wikitext", "prop": "text"}
    if sandbox:
        asked.update(templatesandboxtitle="Module:Enemy", templatesandboxtext=lua,
                     templatesandboxcontentmodel="Scribunto")
    return str(WIKI._call(asked, post=True)["parse"]["text"]["*"])


def plain(fragment: str) -> str:
    text = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def infobox_lines(rendered: str) -> list[str]:
    box = re.search(r'<aside class="portable-infobox.*?</aside>', rendered, re.S)
    if box is None:
        return []
    lines = []
    for label, value in re.findall(r'<h3 class="pi-data-label[^"]*">(.*?)</h3>\s*<div class="pi-data-value[^"]*">(.*?)</div>',
                                   box.group(0), re.S):
        lines.append(f"{plain(label)}: {plain(value)}")
    smart = re.findall(r'class="pi-smart-data-label[^"]*"[^>]*>(.*?)</div>', box.group(0), re.S)
    values = re.findall(r'class="pi-smart-data-value[^"]*"[^>]*>(.*?)</div>', box.group(0), re.S)
    lines += [f"{plain(label)}: {plain(value)}" for label, value in zip(smart, values)]
    groups = re.findall(r'<table class="pi-horizontal-group">(.*?)</table>', box.group(0), re.S)
    for group in groups:
        heads = [plain(one) for one in re.findall(r"<th[^>]*>(.*?)</th>", group, re.S)]
        cells = [plain(one) for one in re.findall(r"<td[^>]*>(.*?)</td>", group, re.S)]
        lines += [f"{head}: {cell}" for head, cell in zip(heads, cells)]
    return lines


def drop_rows(rendered: str) -> list[str]:
    at = rendered.find("Droptable for")
    if at < 0:
        return []
    start = rendered.rfind("<table", 0, at)
    end = rendered.find("</table>", at)
    return [plain(one) for one in re.findall(r"<tr.*?</tr>", rendered[start:end], re.S)][1:]


def problems(rendered: str) -> list[str]:
    found = []
    for pattern in (r'class="error', "scribunto-error", "BAD NUMBER", "1 in INF", r"\{\{", r"\}\}", r"\|\*\}\}"):
        count = len(re.findall(pattern, rendered))
        if count:
            found.append(f"{pattern} x{count}")
    return found


for title in titles:
    row = next((one for one in wanted if one["page"] == title), None)
    if row is None:
        print(f"===== {title}: no row")
        continue
    ours = parse(SANDBOX + title, f"{{{{#invoke:Enemy|infobox|enemy={title}}}}}\n{{{{#invoke:Enemy|drops|enemy={title}}}}}",
                 True)
    exists = WIKI.read(title) is not None
    live = (str(WIKI._call({"action": "parse", "format": "json", "page": title, "prop": "text"})["parse"]["text"]["*"])
            if exists else "")
    name = re.sub(r"[^\w]+", "_", title)
    (OUT / f"{name}.ours.html").write_text(ours, encoding="utf-8")
    (OUT / f"{name}.live.html").write_text(live, encoding="utf-8")
    if SUMMARY:
        mine, theirs = drop_rows(ours), drop_rows(live)
        box = set(infobox_lines(ours)) ^ set(infobox_lines(live))
        print(f"{title:28} {row['id']:16} problems={','.join(problems(ours)) or '-':10} "
              f"drops ours/live={len(mine)}/{len(theirs)} same={mine == theirs} "
              f"differ={sum(1 for a, b in zip(mine, theirs) if a != b)} infobox-changed={len(box)}")
        continue
    print(f"===== {title} ({row['id']})  problems: {problems(ours) or 'none'}")
    for label, mine, theirs in (("infobox", infobox_lines(ours), infobox_lines(live)),
                                ("drops", drop_rows(ours), drop_rows(live))):
        if mine == theirs:
            print(f"  {label}: identical ({len(mine)} lines)")
            continue
        print(f"  {label}: ours {len(mine)} lines, live {len(theirs)}")
        for line in difflib.unified_diff(theirs, mine, "live", "ours", lineterm="", n=0):
            if not line.startswith(("---", "+++", "@@")):
                print("     ", line[:160])
