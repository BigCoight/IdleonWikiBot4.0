"""W25's sandbox pass for the level boxes (decision 30) and Sushi's base column.

Writes, under `User:BigCoight/sandbox/W25/`:

- `Module:GameTable` and `Module:SushiStation`: the drafts (Scribunto pages);
- one page per article that prints a per-level fill: the article's live text
  expanded with those drafts (TemplateSandbox prefix), so the page is static;
  its categories dropped but the gadget's, which loads the GameCalculator gadget;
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
# The pages the go would write: (title, live copy, draft).
WRITES = [
    ("Module:GameTable", HERE / "Module_GameTable.live-100919.lua", HERE / "Module_GameTable.levelbox.lua"),
    ("Module:SushiStation", HERE / "Module_SushiStation.live-100312.lua", HERE / "Module_SushiStation.nobase.lua"),
]
GADGET = ("MediaWiki:Gadget-GameCalculator.js", HERE.parents[2] / "wiki" / "MediaWiki_Gadget-GameCalculator.js")


def live(wiki: Wiki, title: str) -> tuple[int, str]:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "content|ids",
                      "rvslots": "main", "formatversion": "2"})
    page = got["query"]["pages"][0]
    if "missing" in page:
        return 0, ""
    rev = page["revisions"][0]
    return rev["revid"], rev["slots"]["main"]["content"]


def expanded(wiki: Wiki, title: str, text: str) -> str:
    got = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": title, "text": text,
                      "prop": "wikitext", "templatesandboxprefix": ROOT + "/"}, post=True)
    return got["expandtemplates"]["wikitext"]


def without_categories(text: str) -> str:
    return re.sub(r"\[\[\s*Category\s*:[^\]]*\]\]", "", text, flags=re.I)


def nowiki(line: str) -> str:
    return "<code><nowiki>" + line.replace("</nowiki>", "&lt;/nowiki>") + "</nowiki></code>" if line else ""


ROW = {
    "-": 'style="background-color:rgba(220,40,40,0.22)"',
    "+": 'style="background-color:rgba(40,170,60,0.22)"',
    " ": 'style="opacity:0.6"',
}


def diff_table(title: str, old: str, new: str, note: str) -> str:
    """Every changed line of `old` -> `new` with two lines of context, as a wikitable."""
    out = [f"=== [[{title}]] ===", note, '{| class="wikitable" style="width:100%"', "! Line !! Text"]
    a, b = old.replace("\r\n", "\n").split("\n"), new.replace("\r\n", "\n").split("\n")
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


def put(wiki: Wiki, title: str, text: str, model: str = "") -> int:
    """One sandbox page written on the revision read just before (or created)."""
    revid, _ = live(wiki, title)
    payload = {"action": "edit", "title": title, "text": text, "summary": SUMMARY, "bot": "1",
               "token": wiki._token or ""}
    if revid:
        payload["baserevid"] = str(revid)
    else:
        payload["createonly"] = "1"
    if model:
        payload["contentmodel"] = model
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

    saved: dict[str, int] = {}
    # The drafts first: the article pages are expanded through them.
    for title, base, draft in WRITES:
        revid, text = live(wiki, title)
        if text.strip() != base.read_text(encoding="utf-8").replace("\r\n", "\n").strip():
            raise SystemExit(f"{title} changed since {base.name} (now {revid}); rebuild the draft on it")
        if write:
            saved[f"{ROOT}/{title}"] = put(wiki, f"{ROOT}/{title}", draft.read_text(encoding="utf-8"), "Scribunto")

    gadget_rev, gadget_live = live(wiki, GADGET[0])
    build = GADGET[1].read_text(encoding="utf-8")
    if write:
        saved[GADGET_TEST] = put(wiki, GADGET_TEST, build)

    report = []
    for article in ARTICLES:
        # Before the drafts are saved the prefix finds nothing, so a dry run draws the live modules.
        revid, text = live(wiki, article)
        body = expanded(wiki, article, text)
        boxes = body.count('class="gt-level"')
        page = (f"''W25 sandbox: [[{article}]] (revision {revid}) expanded with the drafts of "
                f"[[{ROOT}/Module:GameTable]] and [[{ROOT}/Module:SushiStation]]; static text, "
                f"nothing here is stored. Every change: [[{ROOT}/Changes]].''\n\n"
                + without_categories(body) + "\n" + GADGET_CATEGORY + "\n")
        (OUT / (article.replace("/", "__") + ".wiki")).write_text(page, encoding="utf-8")
        if write:
            saved[f"{ROOT}/{article}"] = put(wiki, f"{ROOT}/{article}", page)
        report.append((article, revid, boxes))

    changes = [
        "''W25: every line the go would change, each page's live revision against its draft. "
        "Removed lines red, added green, context grey. The articles as drawn: the pages below.''",
        "",
        "== Pages written ==",
    ]
    for title, _base, draft in WRITES:
        revid, text = live(wiki, title)
        note = {"Module:GameTable": "Level boxes: a row with a per-level fill gets a box; the gadget fills the row from it.",
                "Module:SushiStation": "Sushi: the Base Value / Level column removed."}[title]
        changes.append(diff_table(title, text, draft.read_text(encoding="utf-8"),
                                  f"Live revision {revid}; draft [[{ROOT}/{title}]]. {note}"))
    changes.append(diff_table(GADGET[0], gadget_live, build,
                              f"Installed revision {gadget_rev}; the maintainer installs it. The theme for every box "
                              f"and the room a sized box keeps. Test copy: [[{GADGET_TEST}]]."))
    changes += ["", "== The articles, drawn with the drafts ==", '{| class="wikitable"', "! Article !! Live revision !! Level boxes"]
    for article, revid, boxes in report:
        changes.append(f"|-\n| [[{ROOT}/{article}|{article}]] || {revid} || {boxes}")
    changes.append("|}")
    text = "\n".join(changes) + "\n"
    (OUT / "Changes.wiki").write_text(text, encoding="utf-8")
    if write:
        saved[f"{ROOT}/Changes"] = put(wiki, f"{ROOT}/Changes", text)

    for article, revid, boxes in report:
        print(f"{article:32} {revid:>7} boxes {boxes}")
    for title, rev in saved.items():
        print("saved", rev, title)


if __name__ == "__main__":
    main()
