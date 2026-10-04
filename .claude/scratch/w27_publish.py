"""Publish the Bestiary: the tile template, the Bestiary article and Bestiary/Table, on the live text.

    python .claude/scratch/w27_publish.py          dry run: the diffs, nothing sent
    python .claude/scratch/w27_publish.py --go     save, purge and check

Each page is read, the change applied as a replacement that must match exactly once, and the
revision checked again immediately before saving. `Module:Bestiary` is already on the wiki.
"""

from __future__ import annotations

import difflib
import re
import sys

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
OLD_TOOLTIP = "{{#invoke:Area|getAreaTooltipHtml|{{{Area}}}}}"
NEW_TOOLTIP = "{{{Tooltip|{{#invoke:Area|getAreaTooltipHtml|{{{Area|}}}}}}}}"
OLD_TILE = '<div class="tile-halves">'
NEW_TILE = '<div class="tile-halves"{{#if:{{{Flat|}}}| style="background: none;"}}>'

ENTRY, ARTICLE, TABLE = "Template:Bestiary/entry", "Bestiary", "Bestiary/Table"
SUMMARIES = {
    ENTRY: "Bestiary tile: a hover infobox can be given, and a tile can have no background of its own",
    ARTICLE: "Bestiary: tiles drawn from the enemy data",
    TABLE: "Bestiary/Table: one card per enemy, drawn from the enemy data",
}


def revision(title: str):
    return w.revisions([title])[title]


base = {t: revision(t) for t in SUMMARIES}
live = {t: w.read(t) or "" for t in SUMMARIES}
if NEW_TOOLTIP in live[ENTRY] and NEW_TILE in live[ENTRY]:
    new = {ENTRY: live[ENTRY]}   # already saved
else:
    assert live[ENTRY].count(OLD_TOOLTIP) == 1 and live[ENTRY].count(OLD_TILE) == 1
    new = {ENTRY: live[ENTRY].replace(OLD_TOOLTIP, NEW_TOOLTIP, 1).replace(OLD_TILE, NEW_TILE, 1)}
assert live[ARTICLE].count("{{Special/FeaturesBox") == 11
new[ARTICLE] = live[ARTICLE].split("{{Special/FeaturesBox", 1)[0] + "{{#invoke:Bestiary|boxes}}\n"
assert live[TABLE].count("[[Category:Enemies]]") == 1
new[TABLE] = "{{#invoke:Bestiary|table}}\n\n[[Category:Enemies]]\n"

for t in SUMMARIES:
    print(f"== {t}: revision {base[t].revid} by {base[t].user}; {len(live[t])} -> {len(new[t])} bytes")
    if t == ENTRY:
        print("".join(difflib.unified_diff(live[t].splitlines(True), new[t].splitlines(True), t, t + " (new)", n=0)))
if not go:
    print("nothing was sent. Pass --go to send it.")
    raise SystemExit(0)

w.log_in(*upload.credentials(None, None))
for t in (ENTRY, ARTICLE, TABLE):
    if new[t] == live[t]:
        print("  already saved", t)
        continue
    if revision(t).revid != base[t].revid or w.read(t) != live[t]:
        raise SystemExit(f"{t} moved since it was read: nothing further was written")
    w.edit(t, new[t], SUMMARIES[t])
    print("  saved", t)
