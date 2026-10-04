"""W25 step 3's sandbox pass: the drafts of step3_drafts.py drawn on their articles.

Writes, under `User:BigCoight/sandbox/W25/Step 3/`:

- `Tesseract Notes`: the notes draft (a module reads it from there for the render);
- one page per article: its live text expanded with the drafts (TemplateSandbox
  takes one page, and the wiki allows no module in user space, so each article's
  module draft is sent with Module:GameTable's draft inline, and Module:Tesseract's
  with the notes page swapped for the sandbox copy); categories dropped but the
  gadget's;
- `Changes`: every changed line of each page the go would write.

Also renders the 19 articles that print a fill with Module:GameTable's draft and
compares their level boxes with the published counts. Without --write nothing is
written; the pages land in .claude/scratch/W25/sandbox/step3/.

    python .claude/scratch/W25/sandbox_step3.py [--write]
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sandbox_levelboxes import (  # noqa: E402
    ARTICLES,
    GADGET_CATEGORY,
    diff_table,
    expanded,
    live,
    put,
    without_categories,
)

DRAFTS = HERE / "step3"
OUT = HERE / "sandbox" / "step3"
ROOT = "User:BigCoight/sandbox/W25/Step 3"
NOTES_COPY = f"{ROOT}/Tesseract Notes"
# The pages the go would write: (title, stem of the copies in step3/, what changes).
WRITES = [
    ("Module:GameTable", "Module_GameTable",
     "A row also gets its level box when a cell's calculator formula names the box (lvl<key>)."),
    ("Module:Tesseract", "Module_Tesseract", "Each row's level box is capped at the upgrade's max level."),
    ("Data:Tesseract Notes", "Data_Tesseract_Notes",
     "Wand Drops, Ring Drops and Fractal Tesseract read their rows' level boxes (GameCalculator); their own "
     "level inputs go."),
    ("Module:CoralReef", "Module_CoralReef",
     "A coral's Level Cost is the next level's cost at the coral's level box; its own level input goes."),
    ("Module:Farming", "Module_Farming",
     "The Exotic Market's bonuses are Module:PerLevel fills; the row's level box computes them."),
]
# Each article: the module drafted for it.
PAGES = {
    "Arcane Cultist": "Module:Tesseract",
    "Coral Reef": "Module:CoralReef",
    "Coral Kid": "Module:CoralReef",
    "Dancing Coral": "Module:CoralReef",
    "Farming": "Module:Farming",
}
REQUIRE = "local T = require('Module:GameTable')"
# Published 2026-10-04 (decision 33): the level boxes on the 19 articles.
PUBLISHED = {
    "Alchemy/High-IQ Cauldron": 32, "Alchemy/Kazam Cauldron": 32, "Alchemy/Power Cauldron": 33,
    "Alchemy/Quicc Cauldron": 32, "Coral Kid": 4, "Coral Reef": 2, "Dancing Coral": 9, "Drop Rate": 0,
    "Farming": 18, "Guilds": 18, "Jelly": 24, "Legend Talents": 37, "Mr Minehead's Depth Charge": 22,
    "Obols": 0, "Sushi Station": 92, "The Caverns/Bolaia": 18, "The Caverns/Cosmo": 15,
    "The Caverns/Sentinel Passages": 67, "Wind Walker": 147,
}


def draft(stem: str) -> str:
    return (DRAFTS / f"{stem}.step3.txt").read_text(encoding="utf-8")


def base(wiki: Wiki, title: str, stem: str) -> tuple[int, str]:
    """The live page, which must still be the copy the draft was built on."""
    copies = sorted(DRAFTS.glob(f"{stem}.live-*.txt"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
    revid, text = live(wiki, title)
    if text.replace("\r\n", "\n").strip() != copies[-1].read_text(encoding="utf-8").replace("\r\n", "\n").strip():
        raise SystemExit(f"{title} changed since {copies[-1].name} (now {revid}); rebuild the draft on it")
    return revid, text


def module_for_render(title: str, gametable: str) -> str:
    """The module's draft with Module:GameTable's draft inline (and the notes copy, for Tesseract)."""
    text = draft({t: s for t, s, _ in WRITES}[title])
    if text.count(REQUIRE) != 1:
        raise SystemExit(f"{title} no longer requires Module:GameTable as T")
    text = text.replace(REQUIRE, "local T = (function()\n" + gametable + "\nend)()")
    if title == "Module:Tesseract":
        text = text.replace("T.notes('Data:Tesseract Notes')", f"T.notes('{NOTES_COPY}')")
    return text


def main() -> None:
    write = "--write" in sys.argv
    wiki = Wiki(DEFAULT_API)
    OUT.mkdir(parents=True, exist_ok=True)
    if write:
        wiki.log_in(*upload.credentials(None, None))
    lives = {title: base(wiki, title, stem) for title, stem, _ in WRITES}
    gametable = draft("Module_GameTable")
    saved: dict[str, int] = {}
    if write:
        saved[NOTES_COPY] = put(wiki, NOTES_COPY, draft("Data_Tesseract_Notes"))

    report = []
    for article, module in PAGES.items():
        revid, text = live(wiki, article)
        body = expanded(wiki, article, text, module, module_for_render(module, gametable))
        boxes = body.count('class="gt-level"')
        errors = body.count('class="error"') + body.count("scribunto-error")
        old = body.count("calculator-field")
        page = (f"''W25 sandbox, step 3: [[{article}]] (revision {revid}) expanded with the drafts of {module} and "
                f"Module:GameTable; static text, nothing here is stored. Every change: [[{ROOT}/Changes]].''\n\n"
                + without_categories(body) + "\n" + GADGET_CATEGORY + "\n")
        (OUT / (article.replace("/", "__") + ".wiki")).write_text(page, encoding="utf-8")
        if write:
            saved[f"{ROOT}/{article}"] = put(wiki, f"{ROOT}/{article}", page)
        report.append((article, revid, boxes, errors, old))

    others = []
    for article in ARTICLES:
        if article in PAGES:
            continue
        revid, text = live(wiki, article)
        body = expanded(wiki, article, text, "Module:GameTable", gametable)
        others.append((article, body.count('class="gt-level"'), PUBLISHED[article]))

    changes = [
        "''W25 step 3: every line the go would change, each page's live revision against its draft. "
        "Removed lines red, added green, context grey. The articles as drawn: the pages below.''",
        "", "== Pages written ==",
    ]
    for title, stem, note in WRITES:
        revid, text = lives[title]
        changes.append(diff_table(title, text, draft(stem), f"Live revision {revid}; the draft is the green lines. {note}"))
    changes += ["", "== The articles, drawn with the drafts ==", '{| class="wikitable"',
                "! Article !! Live revision !! Level boxes !! Errors !! Calculator-gadget fields left"]
    for article, revid, boxes, errors, old in report:
        changes.append(f"|-\n| [[{ROOT}/{article}|{article}]] || {revid} || {boxes} || {errors} || {old}")
    changes += ["|}", "", "== The other articles with level boxes, drawn with Module:GameTable's draft ==",
                '{| class="wikitable"', "! Article !! Level boxes !! Published"]
    for article, boxes, published in others:
        changes.append(f"|-\n| [[{article}]] || {boxes} || {published}")
    changes.append("|}")
    text = "\n".join(changes) + "\n"
    (OUT / "Changes.wiki").write_text(text, encoding="utf-8")
    if write:
        saved[f"{ROOT}/Changes"] = put(wiki, f"{ROOT}/Changes", text)

    for article, revid, boxes, errors, old in report:
        print(f"{article:20} {revid:>7} boxes {boxes:>4} errors {errors} old fields {old}")
    print("others changed:", [(a, b, p) for a, b, p in others if b != p])
    for title, rev in saved.items():
        print("saved", rev, title)


if __name__ == "__main__":
    main()
