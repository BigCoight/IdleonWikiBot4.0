"""Three fixes from the maintainer's review (2026-10-04), each built on the
live text and guarded by its revid:

  Template:GameTable/styles.css (100474)
      A picture's box has a minimum height, not a fixed one: Breeding's mob
      sprites (48 px wide, up to 82 px tall) spilled out of a 48 x 48 box.
  Module:GameTable (100361)
      A field sits at a card's foot on every card when any row's value is big,
      and an empty foot field keeps its line as a dash, so cards list the
      same lines (Alchemy vials Level 1 had two lines fewer and a gap).
  Module:Alchemy (100353, after W24's 100353)
      The sigils' cost column is headed "Points per Level": it lists all five
      levels, and its old head ("Points to Unlock<br>Points to Boost") drew
      two labels for one value.

    python .claude/scratch/W26/fields_sprites_fix.py          plan and diffs
    python .claude/scratch/W26/fields_sprites_fix.py --go     write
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
SUMMARY = "W26: picture boxes grow for tall sprites; foot fields keep their place and a dash; sigil costs headed Points per Level"

FOOT_MAP = NL.join([
    "    -- A column is a foot field when any row's value is big, so a field sits in",
    "    -- one place on every card.",
    "    local foot = {}",
    "    for _, column in ipairs(spec.columns) do",
    "        if column.id ~= title and role[column.id] ~= 'image' and role[column.id] ~= 'long' and filled[column.id] then",
    "            for _, row in ipairs(spec.rows) do",
    "                if not row.raw and not blank(row.cells[column.id]) and bigField(column, row.cells[column.id]) then",
    "                    foot[column.id] = true",
    "                    break",
    "                end",
    "            end",
    "        end",
    "    end",
    "",
])
LIST_LINE = "    out[#out + 1] = '<div class=\"gt-list' .. (folds ~= '' and ' mw-collapsible-content' or '') .. '\">'"

PAGES = {
    "Template:GameTable/styles.css": (100474, "Template_GameTable_styles.css", "sanitized-css", [
        (NL.join(["\twidth: 48px;", "\theight: 48px;", "\tmargin-right: 6px;"]),
         NL.join(["\twidth: 48px;", "\tmin-height: 48px;", "\tmargin-right: 6px;"])),
    ] + [
        (NL.join([f".gt-pic-{n} .gt-pic {{", f"\twidth: {n}px;", f"\theight: {n}px;", "}"]),
         NL.join([f".gt-pic-{n} .gt-pic {{", f"\twidth: {n}px;", f"\tmin-height: {n}px;", "}"]))
        for n in (32, 48, 64, 80)
    ] + [
        ("/* A picture in a box of the table's size (gt-pic-32 ... gt-pic-80), centred,\n"
         "   so the names beside the pictures line up. */",
         "/* A picture in a box of the table's size (gt-pic-32 ... gt-pic-80), centred,\n"
         "   so the names beside the pictures line up; a taller picture (a walking\n"
         "   sprite) makes its box taller rather than spilling out of it. */"),
    ]),
    "Module:GameTable": (100361, "Module_GameTable.lua", "", [
        (LIST_LINE, FOOT_MAP + LIST_LINE),
        (NL.join(["                elseif blank(cell) then", "                    -- no chip or line for a field with no data"]),
         NL.join(["                elseif blank(cell) and foot[column.id] then",
                  "                    -- A foot field keeps its line, a dash, so cards list the same lines.",
                  "                    costs[#costs + 1] = '<div class=\"gt-cost\"><span class=\"gt-label\">' .. headText(column.head) ..",
                  "                        '</span><span class=\"gt-value\">&mdash;</span></div>'",
                  "                elseif blank(cell) then",
                  "                    -- no chip for a field with no data"])),
        ("                elseif filled[column.id] and bigField(column, cell) then",
         "                elseif foot[column.id] then"),
    ]),
    "Module:Alchemy": (100353, "Module_Alchemy.lua", "", [
        ("{ id = 'costs', head = 'Points to Unlock<br>Points to Boost', role = 'long' }",
         "{ id = 'costs', head = 'Points per Level', role = 'long' }"),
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
