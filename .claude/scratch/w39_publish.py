"""Trap Data live: Module:Trapping as cards, and the nine hand tables replaced by {{ItemSections}}.

    python .claude/scratch/w39_publish.py          dry run: every page, its revision and the diff size
    python .claude/scratch/w39_publish.py --go     publish, in order, stopping at the first failure

Each page is read live with its revision; its edit is built on that text, and the revision is
read again just before saving and the save refused if it moved. The module must be the text
it was when the cards were drafted (revision 99490), else nothing is sent.
"""

from __future__ import annotations

import pathlib
import sys

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
from typing import Any  # noqa: E402

from w39_render import HAND, HAND_PAGES, converted, live, log_in  # noqa: E402

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

MODULE = "Module:Trapping"
MODULE_REVID = 99490
LUA = pathlib.Path("wiki/Module_Trapping.lua").read_text(encoding="utf-8")
MODULE_SUMMARY = "Trap boxes drawn as cards: a slider over each box's tiers, its time, multipliers and rates an hour"
ARTICLE_SUMMARY = "Trap Data drawn from the game's trap box tiers"

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict[str, Any]:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    found: dict[str, Any] = next(iter(got["query"]["pages"].values()))["revisions"][0]
    return found


plan: list[tuple[str, int, str]] = []
base = revision(MODULE)
if base["revid"] != MODULE_REVID:
    raise SystemExit(f"{MODULE} is at {base['revid']} by {base['user']}, not {MODULE_REVID}: nothing was sent")
plan.append((MODULE, base["revid"], LUA))
for title in HAND_PAGES:
    base = revision(title)
    text = live(title)
    assert len(HAND.findall(text)) == 1, f"{title}: the hand table is not there once"
    if base["user"] != "BigCoight":
        raise SystemExit(f"{title} was last edited by {base['user']}: nothing was sent")
    plan.append((title, base["revid"], converted(title, text)))

for title, revid, text in plan:
    print(f"  {title} (revision {revid}): {len(text):,} bytes")
if not go:
    print("\nnothing was sent. Pass --go to send it.")
    raise SystemExit(0)

log_in()
for title, revid, text in plan:
    if revision(title)["revid"] != revid:
        raise SystemExit(f"{title} moved since it was read: stopped here")
    w.edit(title, text, MODULE_SUMMARY if title == MODULE else ARTICLE_SUMMARY)
    print("  saved", title, revision(title)["revid"])
