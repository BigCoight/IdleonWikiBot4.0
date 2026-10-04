"""Publish W25's step 3 (decision 34): five pages, each only on the revision its
draft was built on, read back, and its saved text written to its local copy in
wiki/. Then the articles they draw are purged and checked, every article with a
level box is checked, and every page that uses Module:GameTable is rendered and
scanned for module errors.

    python .claude/scratch/W25/publish_step3.py
"""

from __future__ import annotations

import contextlib
import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sandbox_levelboxes import ARTICLES, lf, live  # noqa: E402

DRAFTS = HERE / "step3"
WIKI = HERE.parents[2] / "wiki"
PAGES = [
    ("Module:GameTable", 100980, "Module_GameTable", "Module_GameTable.lua",
     "W25: a row also gets its level box when a calculator formula names it; a card's box is pinned top right "
     "(one edit, on 100980)"),
    ("Module:Tesseract", 99964, "Module_Tesseract", "Module_Tesseract.lua",
     "W25: each upgrade's level box is capped at its max level (one edit, on 99964)"),
    ("Data:Tesseract Notes", 98413, "Data_Tesseract_Notes", "Data_Tesseract_Notes.wiki",
     "W25: the three calculator notes on GameCalculator, reading their rows' level boxes; formulas unchanged "
     "(one-off edit with the maintainer's go, on 98413)"),
    ("Module:CoralReef", 100984, "Module_CoralReef", "Module_CoralReef.lua",
     "W25: Level Cost is the next level's cost at the coral's level box (one edit, on 100984)"),
    ("Module:Farming", 100376, "Module_Farming", "Module_Farming.lua",
     "W25: the Exotic Market's bonuses as Module:PerLevel fills; the row's level box computes them "
     "(one edit, on 100376)"),
]
DRAWN = ["Arcane Cultist", "Coral Reef", "Coral Kid", "Dancing Coral", "Farming"]
CATEGORY = "Pages_using_gadget_GameCalculator"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    for title, base, *_ in PAGES:
        revid, _ = live(wiki, title)
        if revid != base:
            raise SystemExit(f"{title} is at {revid}, not {base}; nothing written")
    for title, base, stem, local, summary in PAGES:
        text = (DRAFTS / f"{stem}.step3.txt").read_text(encoding="utf-8")
        got = wiki._call({"action": "edit", "title": title, "text": text, "summary": summary, "bot": "1",
                          "baserevid": str(base), "nocreate": "1", "token": wiki._token or ""}, post=True)
        if got.get("edit", {}).get("result") != "Success":
            raise SystemExit(f"refused: {title}: {got}")
        revid, saved = live(wiki, title)
        same = lf(saved).strip() == lf(text).strip()
        (WIKI / local).write_text(lf(saved), encoding="utf-8", newline="\n")
        print(f"saved {title} {revid} (was {base}); read back {'identical' if same else 'DIFFERENT'}", flush=True)

    articles = DRAWN + [a for a in ARTICLES if a not in DRAWN]
    for article in articles:
        # The wiki sometimes appends text after the purge's JSON; the purge itself ran.
        with contextlib.suppress(json.JSONDecodeError):
            wiki._call({"action": "purge", "titles": article, "forcelinkupdate": "1"}, post=True)
    total = 0
    for article in articles:
        got = wiki._call({"action": "parse", "page": article, "prop": "text|categories", "formatversion": "2",
                          "disablelimitreport": "1"})["parse"]
        html = got["text"]
        boxes = html.count('class="gt-level"')
        total += boxes
        errors = html.count('class="error"') + html.count("scribunto-error")
        old = html.count("calculator-field")
        in_cat = any(c["category"] == CATEGORY for c in got["categories"])
        print(f"{article:32} boxes {boxes:>4} errors {errors} old fields {old} category {in_cat}", flush=True)
    print("level boxes", total, flush=True)

    got = wiki._call({"action": "query", "list": "embeddedin", "eititle": "Template:Calculator", "eilimit": "500",
                      "formatversion": "2"})
    print("Template:Calculator used on:", [p["title"] for p in got["query"]["embeddedin"]], flush=True)

    users, cont = [], {}
    while True:
        got = wiki._call({"action": "query", "list": "embeddedin", "eititle": "Module:GameTable", "eilimit": "500",
                          "formatversion": "2", **cont})
        users += [p["title"] for p in got["query"]["embeddedin"]]
        if "continue" not in got:
            break
        cont = got["continue"]
    bad = []
    for title in users:
        html = wiki._call({"action": "parse", "page": title, "prop": "text", "formatversion": "2",
                           "disablelimitreport": "1"})["parse"]["text"]
        if "scribunto-error" in html:
            bad.append(title)
    print(f"pages using Module:GameTable {len(users)} | with a module error {len(bad)} {bad[:20]}")


if __name__ == "__main__":
    main()
