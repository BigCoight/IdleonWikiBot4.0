"""Publish W25's table box placement (Module:GameTable, on 101009), read it back,
write the saved text to wiki/Module_GameTable.lua, purge and check the articles
with level boxes, and scan every page that uses Module:GameTable.

    python .claude/scratch/W25/publish_step4.py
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

BASE = 101009
DRAFT = HERE / "step3" / "Module_GameTable.step4.txt"
LOCAL = HERE.parents[2] / "wiki" / "Module_GameTable.lua"
SUMMARY = "W25: a table's level box is its cell's first line, at the top right; a row with a box is top-aligned (one edit, on 101009)"
ARTICLE_LIST = ["Arcane Cultist"] + ARTICLES


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    revid, _ = live(wiki, "Module:GameTable")
    if revid != BASE:
        raise SystemExit(f"Module:GameTable is at {revid}, not {BASE}; nothing written")
    text = DRAFT.read_text(encoding="utf-8")
    got = wiki._call({"action": "edit", "title": "Module:GameTable", "text": text, "summary": SUMMARY, "bot": "1",
                      "baserevid": str(BASE), "nocreate": "1", "token": wiki._token or ""}, post=True)
    if got.get("edit", {}).get("result") != "Success":
        raise SystemExit(f"refused: {got}")
    revid, saved = live(wiki, "Module:GameTable")
    LOCAL.write_text(lf(saved), encoding="utf-8", newline="\n")
    print(f"saved Module:GameTable {revid}; read back {'identical' if lf(saved).strip() == lf(text).strip() else 'DIFFERENT'}",
          flush=True)
    for article in ARTICLE_LIST:
        # The wiki sometimes appends text after the purge's JSON; the purge itself ran.
        with contextlib.suppress(json.JSONDecodeError):
            wiki._call({"action": "purge", "titles": article, "forcelinkupdate": "1"}, post=True)
    total = 0
    for article in ARTICLE_LIST:
        html = wiki._call({"action": "parse", "page": article, "prop": "text", "formatversion": "2",
                           "disablelimitreport": "1"})["parse"]["text"]
        boxes = html.count('class="gt-level"')
        total += boxes
        errors = html.count('class="error"') + html.count("scribunto-error")
        print(f"{article:32} boxes {boxes:>4} cell boxes {html.count('justify-content:flex-end;margin:0 0 2px 0'):>3} "
              f"errors {errors}", flush=True)
    print("level boxes", total, flush=True)
    users, cont = [], {}
    while True:
        got = wiki._call({"action": "query", "list": "embeddedin", "eititle": "Module:GameTable", "eilimit": "500",
                          "formatversion": "2", **cont})
        users += [p["title"] for p in got["query"]["embeddedin"]]
        if "continue" not in got:
            break
        cont = got["continue"]
    bad = [t for t in users if "scribunto-error" in wiki._call(
        {"action": "parse", "page": t, "prop": "text", "formatversion": "2", "disablelimitreport": "1"})["parse"]["text"]]
    print(f"pages using Module:GameTable {len(users)} | with a module error {len(bad)} {bad[:20]}")


if __name__ == "__main__":
    main()
