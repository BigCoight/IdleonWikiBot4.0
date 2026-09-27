"""Take the braces off every store template a bot module names in a Lua comment.

Cargo parses a module page's text as wikitext when the page is saved, so a
`{{ItemDataStore}}` written in a comment is a call, and it stores one blank row
under the module's own title. Written without braces the name is plain text.

Only comment lines change. Every replacement is asserted against the live text,
the revision is guarded, and each module is null-edited afterwards so Cargo
drops the row. The saved text is written back to the local copy under `wiki/`.

    python scratch/store_comments.py        dry run: the diff and the row counts
    python scratch/store_comments.py --go   write, null-edit, count again
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "Store template named without braces in comments, so Cargo stores no blank row"

#: Module -> the Cargo tables its store templates fill.
MODULES = {
    "Module:Arcade": ["ArcadeShop"],
    "Module:Autolink": ["AutolinkTerms"],
    "Module:Companion": ["Companions"],
    "Module:Gemshop": ["GemShop"],
    "Module:Item": ["ItemData"],
    "Module:ItemRecipe": ["ItemRecipes", "ItemRecipeSteps"],
    "Module:ItemSource": ["ItemSourceData"],
    "Module:ItemUses": ["ItemUses"],
    "Module:Spelunking": ["SpelunkingRocks", "SpelunkingTunnels"],
    "Module:Talent": ["Talents"],
    "Module:TalentTab": ["TalentTabs"],
    "Module:Tome": ["Tome"],
}

#: A store call in a comment: the name, and any arguments, which are dropped.
CALL = re.compile(r"\{\{(\w*?(?:Store|AutolinkTerm))(\|[^{}]*)?\}\}")
#: Where dropping the arguments leaves the sentence short of a noun.
WORDED = {"{{AutolinkTerm|...}}": "AutolinkTerm calls"}

w = Wiki(DEFAULT_API)
pages = {p["title"]: p["file"] for p in json.loads(pathlib.Path("wiki/_pages.json").read_text("utf-8"))}


def revision(title: str) -> dict[str, object]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def uncomment(text: str) -> tuple[str, int]:
    """The text with every store call in a comment line unbraced, and how many."""
    lines, count = text.split("\n"), 0
    for at, line in enumerate(lines):
        if not line.lstrip().startswith("--"):
            continue
        fixed = line
        for old, new in WORDED.items():
            fixed = fixed.replace(old, new)
        fixed = CALL.sub(lambda m: m[1], fixed)
        if fixed != line:
            count += len(CALL.findall(line))
            lines[at] = fixed
    return "\n".join(lines), count


def blank_rows(table: str, title: str) -> int:
    got = w._call({"action": "cargoquery", "format": "json", "tables": table,
                   "fields": "_pageName=page", "where": f"_pageName = '{title}'", "limit": "50"})
    return len(got["cargoquery"])


go = "--go" in sys.argv
if go:
    w.log_in(*upload.credentials(None, None))
for title, tables in MODULES.items():
    base = revision(title)
    live = w.read(title) or ""
    new, count = uncomment(live)
    left = [ln for ln in new.split("\n") if ln.lstrip().startswith("--") and CALL.search(ln)]
    assert not left, f"{title}: a store call is still in a comment: {left}"
    assert new.replace("\n", "") != "" and len(new.split("\n")) == len(live.split("\n"))
    before = {t: blank_rows(t, title) for t in tables}
    print(f"{title}  rev {base['revid']} by {base['user']}  calls unbraced: {count}  rows: {before}")
    diff = difflib.unified_diff(live.split("\n"), new.split("\n"), lineterm="", n=0)
    for line in list(diff)[2:]:
        print("   ", line)
    if not go:
        continue
    if revision(title)["revid"] != base["revid"]:
        raise SystemExit(f"{title} moved")
    if new != live:
        w.edit(title, new, SUMMARY)
    w.null_edit(title, SUMMARY)
    saved = w.read(title) or ""
    assert saved == new, f"{title}: the saved text is not the text sent"
    # A local copy can hold a change not yet published; the same comment fix is
    # applied to it rather than overwriting it with the saved text.
    local_path = pathlib.Path("wiki", pages[title])
    local = local_path.read_text("utf-8")
    fixed_local = uncomment(local)[0]
    if local.rstrip("\n") == live.rstrip("\n"):
        assert fixed_local.rstrip("\n") == saved.rstrip("\n"), f"{title}: local copy disagrees"
    local_path.write_text(fixed_local, encoding="utf-8", newline="\n")
    print(f"    saved; rows now: { {t: blank_rows(t, title) for t in tables} }")
if not go:
    print("nothing written. Pass --go to write.")
