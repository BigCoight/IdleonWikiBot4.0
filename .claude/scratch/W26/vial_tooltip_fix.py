"""Two fixes from the maintainer's review (2026-10-04), each built on the
live text and guarded by its revid:

  Template:GameTable/styles.css (100525)
      A chip's inline-flex reaches only the value's own pieces (direct
      children): it reached the hidden "text-only" copy inside a
      {{Chancedisplay}} tooltip ("1 in 3.34 K" showed "0.03%" beside it).
      A foot line with no label gives its value the whole width.
  Module:GameTable (100526)
      A foot field whose column has no head draws its value alone, with no
      empty label.
  Module:Alchemy (100527)
      Vials by level: the colour field has no head and its picture is not
      centred, so a card shows the vial with its colour's name to the right
      (no "Vial Color" label).

    python .claude/scratch/W26/vial_tooltip_fix.py          plan and diffs
    python .claude/scratch/W26/vial_tooltip_fix.py --go     write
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
SUMMARY = "W26: chip values no longer show a tooltip's hidden text; an unlabelled foot field; vials show the sprite with its colour"

PAGES = {
    "Template:GameTable/styles.css": (100525, "Template_GameTable_styles.css", "sanitized-css", [
        (NL.join([".gt-chip .gt-value span,", ".gt-chip .gt-value a {"]),
         NL.join(["/* The value's own pieces only: a tooltip's hidden copy ({{Chancedisplay}}'s",
                  "   text-only percentage) stays hidden. */",
                  ".gt-chip .gt-value > span,", ".gt-chip .gt-value > a {"])),
        (NL.join([".gt-cost {", "\tdisplay: grid;", "\tgrid-template-columns: minmax(5.5em, max-content) minmax(0, 1fr);",
                  "\tgap: 2px 10px;", "\talign-items: baseline;", "}"]),
         NL.join([".gt-cost {", "\tdisplay: grid;", "\tgrid-template-columns: minmax(5.5em, max-content) minmax(0, 1fr);",
                  "\tgap: 2px 10px;", "\talign-items: baseline;", "}", "",
                  "/* A foot field with no label: its value takes the line. */",
                  ".gt-cost.gt-unlabelled {", "\tgrid-template-columns: minmax(0, 1fr);", "}"])),
    ]),
    "Module:GameTable": (100526, "Module_GameTable.lua", "", [
        (NL.join(["                elseif foot[column.id] then",
                  "                    costs[#costs + 1] = '<div class=\"gt-cost\"><span class=\"gt-label\">' .. headText(column.head) ..",
                  "                        '</span><span class=\"gt-value\">' .. cell .. '</span></div>'"]),
         NL.join(["                elseif foot[column.id] then",
                  "                    -- A column with no head draws its value alone.",
                  "                    local label = headText(column.head)",
                  "                    costs[#costs + 1] = '<div class=\"gt-cost' .. (label == '' and ' gt-unlabelled' or '') .. '\">' ..",
                  "                        (label ~= '' and ('<span class=\"gt-label\">' .. label .. '</span>') or '') ..",
                  "                        '<span class=\"gt-value\">' .. cell .. '</span></div>'"])),
    ]),
    "Module:Alchemy": (100527, "Module_Alchemy.lua", "", [
        ("color = '[[File:Vial-level-' .. key .. '.png|center|52px|link=]]' ..",
         "color = '[[File:Vial-level-' .. key .. '.png|52px|link=]]' .."),
        ("{ id = 'color', head = 'Vial Color', align = 'center' },",
         "{ id = 'color', head = '', align = 'center' },"),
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
if "--check" in sys.argv:
    w.log_in(*upload.credentials(None, None))
    token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
    for title, _, _, model, new in plan:
        if model:
            continue
        got = w._call({"action": "scribunto-console", "title": title + "/sandbox", "content": new,
                       "question": "=type(p)", "token": token, "clear": "1"}, post=True)
        print("compile", title, got.get("type"), got.get("return"), got.get("message"))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
for title, base, local, model, new in plan:
    if rev(title)["revid"] != base:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, new, SUMMARY, content_model=model)
    (ROOT / "wiki" / local).write_text(w.read(title), encoding="utf-8", newline=NL)
    print("written", title, rev(title)["revid"])
