"""Two fixes from the maintainer's review (2026-10-04), each built on the
live text and guarded by its revid:

  Template:GameTable/styles.css (100917)
      A card block sits beside a page's floats (display: flow-root), so its
      pinned [Collapse] lands left of the infobox, not over it (Bamboo
      Spirit's "Master Classes' Related Info"): the block's right edge moves
      from 1135 px to 848 px, the infobox starting at 863 px.
  Module:GameTable (100529)
      A name's length is measured without an editor's note in brackets:
      Bamboo Spirit's drop table ("Bamboo Hat (Mob Cosplay Craze, and the
      Bamboo Hat found in the Ninja Castle)") stayed a table under the
      40-character limit. Tested in the console: Bamboo Spirit cards (was
      numbers), Equinox Broadbass and Green Mushroom unchanged (cards).

    python .claude/scratch/W26/flowroot_paren_fix.py          plan and diffs
    python .claude/scratch/W26/flowroot_paren_fix.py --go     write
"""

import difflib
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

NL = chr(10)
SUMMARY = "W26: card blocks sit beside floats (collapse toggle off the infobox); a name's bracketed note is not measured"
PAGES = {
    "Template:GameTable/styles.css": (100917, "Template_GameTable_styles.css", "sanitized-css", [
        (NL.join([".gt-up {", "\tposition: relative;", "\tmargin: 0.5em 0;", "}"]),
         NL.join(["/* Beside a page's floats (an infobox), so the pinned toggle is too. */",
                  ".gt-up {", "\tdisplay: flow-root;", "\tposition: relative;", "\tmargin: 0.5em 0;", "}"])),
    ]),
    "Module:GameTable": (100529, "Module_GameTable.lua", "", [
        ("                if not mw.ustring.find(s, '^%a') or mw.ustring.len(s) > 40 then return false end",
         NL.join(["                -- An editor's note in brackets beside the name does not count.",
                  "                local bare = mw.text.trim((s:gsub('%b()', '')))",
                  "                if not mw.ustring.find(bare, '^%a') or mw.ustring.len(bare) > 40 then return false end"])),
    ]),
}

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


plan = []
for title, (base, local, model, changes) in PAGES.items():
    now = rev(title)
    if now["revid"] != base or now["user"] != "BigCoight":
        raise SystemExit(f"{title} is at {now}, not {base}; nothing written")
    live = w.read(title)
    new = live
    for old, rep in changes:
        if new.count(old) != 1:
            raise SystemExit(f"{title}: expected one of {old!r}, found {new.count(old)}; nothing written")
        new = new.replace(old, rep, 1)
    plan.append((title, base, local, model, new))
    print(f"=== {title} (rev {base})")
    print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=1)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
for title, base, local, model, new in plan:
    if rev(title)["revid"] != base:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, new, SUMMARY, content_model=model)
    (ROOT / "wiki" / local).write_text(w.read(title), encoding="utf-8", newline=NL)
    print("written", title, rev(title)["revid"])
