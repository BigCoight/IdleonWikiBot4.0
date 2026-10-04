"""Publish W25's level boxes (Module:GameTable) and Sushi's base column (Module:SushiStation).

Each page is written only on the revision its draft was built on, read back,
and its saved text written to the local copy in wiki/. Then the articles that
print a per-level fill are purged and checked, and every page that uses
Module:GameTable is rendered and scanned for errors.

    python .claude/scratch/W25/publish_levelboxes.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sandbox_levelboxes import ARTICLES, lf, live  # noqa: E402

WIKI = HERE.parents[2] / "wiki"
PAGES = [
    ("Module:GameTable", 100919, HERE / "Module_GameTable.levelbox.lua", WIKI / "Module_GameTable.lua",
     "W25: a row with a per-level fill gets a level box; the GameCalculator gadget fills the row from it "
     "(one edit, on 100919)"),
    ("Module:SushiStation", 100312, HERE / "Module_SushiStation.nobase.lua", WIKI / "Module_SushiStation.lua",
     "W25: the sushi table drops Base Value / Level; the knowledge fill's level box carries it (one edit, on 100312)"),
]
CATEGORY = "Pages_using_gadget_GameCalculator"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    for title, base, *_ in PAGES:
        revid, _ = live(wiki, title)
        if revid != base:
            raise SystemExit(f"{title} is at {revid}, not {base}; nothing written")
    for title, base, draft, local, summary in PAGES:
        text = draft.read_text(encoding="utf-8")
        got = wiki._call({"action": "edit", "title": title, "text": text, "summary": summary, "bot": "1",
                          "baserevid": str(base), "nocreate": "1", "token": wiki._token or ""}, post=True)
        if got.get("edit", {}).get("result") != "Success":
            raise SystemExit(f"refused: {title}: {got}")
        revid, saved = live(wiki, title)
        same = lf(saved).strip() == lf(text).strip()
        local.write_text(lf(saved), encoding="utf-8", newline="\n")
        print(f"saved {title} {revid} (was {base}); read back {'identical' if same else 'DIFFERENT'}")

    for at in range(0, len(ARTICLES), 20):
        wiki._call({"action": "purge", "titles": "|".join(ARTICLES[at:at + 20]), "forcelinkupdate": "1"}, post=True)
    total = 0
    for article in ARTICLES:
        got = wiki._call({"action": "parse", "page": article, "prop": "text|categories", "formatversion": "2",
                          "disablelimitreport": "1"})["parse"]
        html = got["text"]
        boxes = html.count('class="gt-level"')
        total += boxes
        errors = html.count('class="error"') + html.count("scribunto-error")
        in_cat = any(c["category"] == CATEGORY for c in got["categories"])
        print(f"{article:32} boxes {boxes:>4} errors {errors} category {in_cat} "
              f"base column {'Base Value / Level' in html}")
    print("level boxes", total)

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
