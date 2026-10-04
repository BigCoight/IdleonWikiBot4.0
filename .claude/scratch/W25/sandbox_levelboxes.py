"""W25's sandbox pass for the level boxes (decision 30) and Sushi's base column.

Writes, under `User:BigCoight/sandbox/W25/`:

- one page per article that prints a per-level fill: the article's live text
  expanded with the draft of `Module:GameTable` (TemplateSandbox), so the page
  is static; its categories dropped but the gadget's, which loads the
  GameCalculator gadget. The wiki allows no module in user space, so a module
  draft is never saved: Sushi Station, which needs both drafts, is expanded
  with `Module:SushiStation`'s draft holding `Module:GameTable`'s inline;
- `Changes`: every changed line of each page the go would write, removed red,
  added green, context grey, one table a page.

And the gadget build to `User:BigCoight/Calculator.js` (the test copy loaded by
hand). Without --write the pages land in .claude/scratch/W25/sandbox/levelboxes/.

    python .claude/scratch/W25/sandbox_levelboxes.py [--write]
"""

from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
OUT = HERE / "sandbox" / "levelboxes"
ROOT = "User:BigCoight/sandbox/W25"
GADGET_TEST = "User:BigCoight/Calculator.js"
GADGET_CATEGORY = "[[Category:Pages using gadget GameCalculator]]"
SUMMARY = "W25 sandbox: level boxes and the calculator mark (drafts; no article changed)"
ARTICLES = [
    "Alchemy/High-IQ Cauldron", "Alchemy/Kazam Cauldron", "Alchemy/Power Cauldron", "Alchemy/Quicc Cauldron",
    "Coral Kid", "Coral Reef", "Dancing Coral", "Drop Rate", "Farming", "Guilds", "Jelly", "Legend Talents",
    "Mr Minehead's Depth Charge", "Obols", "Sushi Station", "The Caverns/Bolaia", "The Caverns/Cosmo",
    "The Caverns/Sentinel Passages", "Wind Walker",
]
# The pages the go would write: (title, live copy, draft, what changes).
WRITES = [
    ("Module:GameTable", HERE / "Module_GameTable.live-100919.lua", HERE / "Module_GameTable.levelbox.lua",
     "Level boxes: a row with a per-level fill gets a box; the gadget fills the row from it."),
    ("Module:SushiStation", HERE / "Module_SushiStation.live-100312.lua", HERE / "Module_SushiStation.nobase.lua",
     "Sushi: the Base Value / Level column removed."),
]
GADGET = ("MediaWiki:Gadget-GameCalculator.js", HERE.parents[2] / ".claude" / "context" / "state" / "mediawiki" / "Gadget-GameCalculator.js")
ROW = {
    "-": 'style="background-color:rgba(220,40,40,0.22)"',
    "+": 'style="background-color:rgba(40,170,60,0.22)"',
    " ": 'style="opacity:0.6"',
}


def lf(text: str) -> str:
    return text.replace("\r\n", "\n")


def live(wiki: Wiki, title: str) -> tuple[int, str]:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "content|ids",
                      "rvslots": "main", "formatversion": "2"})
    page = got["query"]["pages"][0]
    if "missing" in page:
        return 0, ""
    rev = page["revisions"][0]
    return rev["revid"], rev["slots"]["main"]["content"]


TABBER = re.compile(r"(<tabber[^>]*>)(.*?)(</tabber>)", re.S | re.I)


def expanded(wiki: Wiki, title: str, text: str, module: str, source: str) -> str:
    """The text with every template expanded, a tabber's tabs too: the wiki leaves an
    extension tag's content for the parse, which on a saved page would run the live
    modules (and store Cargo rows under the sandbox page)."""
    got = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": title, "text": text,
                      "prop": "wikitext", "templatesandboxtitle": module, "templatesandboxtext": source,
                      "templatesandboxcontentmodel": "Scribunto"}, post=True)
    out = got["expandtemplates"]["wikitext"]
    return TABBER.sub(lambda m: m.group(1) + expanded(wiki, title, m.group(2), module, source) + m.group(3), out)


def sushi_with_gametable(sushi: str, gametable: str) -> str:
    """Module:SushiStation's draft with Module:GameTable's draft in place of its require."""
    old = "local T = require('Module:GameTable')"
    if sushi.count(old) != 1:
        raise SystemExit("Module:SushiStation no longer requires Module:GameTable as T")
    return sushi.replace(old, "local T = (function()\n" + gametable + "\nend)()")


def without_categories(text: str) -> str:
    return re.sub(r"\[\[\s*Category\s*:[^\]]*\]\]", "", text, flags=re.I)


def nowiki(line: str) -> str:
    return "<code><nowiki>" + line.replace("</nowiki>", "&lt;/nowiki>") + "</nowiki></code>" if line else ""


def diff_table(title: str, old: str, new: str, note: str) -> str:
    """Every changed line of `old` -> `new` with two lines of context, as a wikitable."""
    out = [f"=== [[{title}]] ===", note, '{| class="wikitable" style="width:100%"', "! Line !! Text"]
    a, b = lf(old).split("\n"), lf(new).split("\n")
    for group in difflib.SequenceMatcher(None, a, b, autojunk=False).get_grouped_opcodes(2):
        out.append('|-\n| colspan="2" style="opacity:0.6" | …')
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                out += [f"|- {ROW[' ']}\n| {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
                continue
            out += [f"|- {ROW['-']}\n| − {i1 + k + 1} || {nowiki(a[i1 + k])}" for k in range(i2 - i1)]
            out += [f"|- {ROW['+']}\n| + {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
    out.append("|}")
    return "\n".join(out)


def put(wiki: Wiki, title: str, text: str) -> int:
    """One sandbox page written on the revision read just before (or created)."""
    revid, _ = live(wiki, title)
    payload = {"action": "edit", "title": title, "text": text, "summary": SUMMARY, "bot": "1",
               "token": wiki._token or ""}
    if revid:
        payload["baserevid"] = str(revid)
    else:
        payload["createonly"] = "1"
    got = wiki._call(payload, post=True)
    if got.get("edit", {}).get("result") != "Success":
        raise SystemExit(f"refused: {title}: {got}")
    return int(got["edit"].get("newrevid") or revid)


def main() -> None:
    write = "--write" in sys.argv
    wiki = Wiki(DEFAULT_API)
    OUT.mkdir(parents=True, exist_ok=True)
    if write:
        wiki.log_in(*upload.credentials(None, None))

    lives = {}
    for title, base, _draft, _note in WRITES:
        revid, text = live(wiki, title)
        if lf(text).strip() != lf(base.read_text(encoding="utf-8")).strip():
            raise SystemExit(f"{title} changed since {base.name} (now {revid}); rebuild the draft on it")
        lives[title] = (revid, text)
    gametable = WRITES[0][2].read_text(encoding="utf-8")
    sushi = sushi_with_gametable(WRITES[1][2].read_text(encoding="utf-8"), gametable)

    saved: dict[str, int] = {}
    gadget_rev, gadget_live = live(wiki, GADGET[0])
    build = GADGET[1].read_text(encoding="utf-8")
    if write:
        saved[GADGET_TEST] = put(wiki, GADGET_TEST, build)

    report = []
    for article in ARTICLES:
        revid, text = live(wiki, article)
        if article == "Sushi Station":
            body = expanded(wiki, article, text, "Module:SushiStation", sushi)
            drafts = "Module:GameTable and Module:SushiStation"
        else:
            body = expanded(wiki, article, text, "Module:GameTable", gametable)
            drafts = "Module:GameTable"
        boxes = body.count('class="gt-level"')
        errors = body.count('class="error"') + body.count("scribunto-error")
        page = (f"''W25 sandbox: [[{article}]] (revision {revid}) expanded with the draft of {drafts}; "
                f"static text, nothing here is stored. Every change: [[{ROOT}/Changes]].''\n\n"
                + without_categories(body) + "\n" + GADGET_CATEGORY + "\n")
        (OUT / (article.replace("/", "__") + ".wiki")).write_text(page, encoding="utf-8")
        if write:
            saved[f"{ROOT}/{article}"] = put(wiki, f"{ROOT}/{article}", page)
        report.append((article, revid, boxes, errors))

    changes = [
        "''W25: every line the go would change, each page's live revision against its draft. "
        "Removed lines red, added green, context grey. The articles as drawn: the pages below.''",
        "",
        "== Pages written ==",
    ]
    for title, _base, draft, note in WRITES:
        revid, text = lives[title]
        changes.append(diff_table(title, text, draft.read_text(encoding="utf-8"),
                                  f"Live revision {revid}; the draft is the green lines. {note}"))
    changes.append(diff_table(GADGET[0], gadget_live, build,
                              f"Installed revision {gadget_rev}; the maintainer installs it. Every box follows the "
                              f"theme, and a sized box keeps room for its padding. Test copy: [[{GADGET_TEST}]]."))
    changes += ["", "== The articles, drawn with the drafts ==", '{| class="wikitable"',
                "! Article !! Live revision !! Level boxes !! Errors"]
    for article, revid, boxes, errors in report:
        changes.append(f"|-\n| [[{ROOT}/{article}|{article}]] || {revid} || {boxes} || {errors}")
    changes.append("|}")
    text = "\n".join(changes) + "\n"
    (OUT / "Changes.wiki").write_text(text, encoding="utf-8")
    if write:
        saved[f"{ROOT}/Changes"] = put(wiki, f"{ROOT}/Changes", text)

    for article, revid, boxes, errors in report:
        print(f"{article:32} {revid:>7} boxes {boxes:>4} errors {errors}")
    for title, rev in saved.items():
        print("saved", rev, title)


if __name__ == "__main__":
    main()
