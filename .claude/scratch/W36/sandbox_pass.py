"""The sandbox pass: the Gaming article with the drafts, a change list, the test gadget.

Writes, under `User:BigCoight/`:

- `sandbox/Gaming Bits`: the Gaming article expanded with the drafts
  (`render_drafts.py`'s `sandbox/Gaming.wiki`), with every category dropped --
  the gadget's too, so the installed GameCalculator, which has no bits format,
  does not take the fields before the test copy is loaded by hand;
- `sandbox/Gaming Bits/Changes`: every changed line of each page a later go
  would write, red and green, and the fields the data page gains;
- `Calculator.js`: the gadget build with the bits format, loaded from the
  console through `api.php` and `$.globalEval`.

Every page is created only if it does not exist, or written on the revision read
just before. Without --write it prints the plan and writes nothing.

    python .claude/scratch/W36/sandbox_pass.py [--write] [--no-gadget]

``--no-gadget`` leaves `Calculator.js` as it is; the change list then says the
build is handed over without a test copy. ``--draft-only`` writes the draft
alone, and ``--gadget-category`` keeps the gadget's category on it, so the
installed GameCalculator loads there.
"""

from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.gaming import gaming_data
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DRAFT = "User:BigCoight/sandbox/Gaming Bits"
CHANGES = DRAFT + "/Changes"
GADGET_PAGE = "User:BigCoight/Calculator.js"
GADGET = ROOT / ".claude" / "context" / "state" / "mediawiki" / "Gadget-GameCalculator.js"
SECTIONS = ROOT / "generated" / "sections"
SUMMARY = "Sandbox: Gaming's Fertilizer upgrades and bits as the game writes them (drafts; nothing live changes)"
SUMMARY_GADGET = "Sandbox: the calculator gadget loads on the draft (nothing live changes)"
ROW = {
    "-": 'style="background-color:rgba(220,40,40,0.22)"',
    "+": 'style="background-color:rgba(40,170,60,0.22)"',
    " ": 'style="opacity:0.6"',
}
#: The pages a later go would write: (title, the draft's text, what changes).
PAGES = [
    ("Module:BitDisplay", (ROOT / "wiki" / "Module_BitDisplay.lua"),
     "New. An amount of bits as the game writes it: the colour it is counted in, the figure floored on the "
     "game's ladder, gold past 1e18 in e notation, the full amount on hover."),
    ("Module:BitDisplay/bits.json", (ROOT / "wiki" / "Module_BitDisplay_bits.json"),
     "New. The one list of bit colours: each one's picture name and the power of ten it is worth."),
    ("Module:Gaming", (ROOT / "wiki" / "Module_Gaming.lua"),
     "p.fertilizer (new); a box for any rank past the Seashell table; Superbit prices through Module:BitDisplay."),
    ("Template:Bitsdisplay", (HERE / "Template_Bitsdisplay.txt"),
     "One-off edit of an editor's template: its six #ifexpr branches become one #invoke of Module:BitDisplay."),
]
#: The article edit a later go would make: the line the table goes under.
ARTICLE = "Gaming"
FERTILIZER_AT = "[[File:Gaming Fertilizer 3.png|32px]]Maximum amount of Sprouts the garden can have.\n"
FERTILIZER_CALL = "{{#invoke:Gaming|fertilizer}}\n"


def nowiki(line: str) -> str:
    return "<code><nowiki>" + line.replace("</nowiki>", "&lt;/nowiki>") + "</nowiki></code>" if line else ""


def diff_table(title: str, old: str, new: str, note: str) -> str:
    """Every changed line of `old` -> `new` with two lines of context, as a wikitable."""
    out = [f"=== [[{title}]] ===", note, '{| class="wikitable" style="width:100%"', "! Line !! Text"]
    a, b = old.split("\n") if old else [], new.split("\n")
    for group in difflib.SequenceMatcher(None, a, b, autojunk=False).get_grouped_opcodes(2):
        out.append('|-\n| colspan="2" style="opacity:0.6" | …')
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                out += [f"|- {ROW[' ']}\n| {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
                continue
            out += [f"|- {ROW['-']}\n| − {i1 + k + 1} || {nowiki(a[i1 + k])}" for k in range(i2 - i1)]
            out += [f"|- {ROW['+']}\n| + {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
    out.append("|}")
    return "\n".join(out)


def live(w: Wiki, title: str) -> str:
    """The page's text, empty for a page that does not exist yet."""
    return (w.read(title) or "").replace("\r\n", "\n")


def changes(w: Wiki, gadget: bool) -> str:
    out = ["Gaming's Fertilizer upgrades and bits as the game writes them: what a later go would write. "
           "Nothing here changes a live page.", "", "== Modules and templates =="]
    for title, path, note in PAGES:
        out.append(diff_table(title, live(w, title), path.read_text(encoding="utf-8").replace("\r\n", "\n"), note))
    article = live(w, ARTICLE)
    out.append("== Article ==")
    out.append(diff_table(ARTICLE, article, article.replace(FERTILIZER_AT, FERTILIZER_AT + FERTILIZER_CALL, 1),
                          "One line: the Fertilizer table under the section's text."))
    payload = json.loads(gaming_data(Source.for_version(Version("1.22", SECTIONS)), "1.22").text)
    out.append("== Data page ==\n[[Module:Gaming/data.json]], regenerated by `wiki-data --only gaming` on 1.22. "
               "Only these fields are new; every other field is unchanged.")
    for key in ("fertilizer", "fertilizerServer", "shellRankFormula"):
        value = payload[key][0] if key == "fertilizer" else payload[key]
        out.append(f"* <code>{key}</code>{' (first of 3)' if key == 'fertilizer' else ''}: "
                   f"{nowiki(json.dumps(value, ensure_ascii=False))}")
    out.append("== Gadget ==\n`MediaWiki:Gadget-GameCalculator.js`, installed by the maintainer: the current build "
               "with a `bits` format reading [[Module:BitDisplay/bits.json]]. "
               + (f"Test copy: [[{GADGET_PAGE}]]." if gadget else
                  "Handed over as a build; no test copy is on the wiki."))
    out.append(f"== Draft ==\n* [[{DRAFT}]]")
    return "\n\n".join(out)


def without_categories(text: str) -> str:
    return re.sub(r"\[\[\s*Category\s*:[^\]]*\]\]", "", text, flags=re.I)


#: Holds the gadget's category while every other category is dropped.
MARK = "<<gadget category>>"


def without_categories_but_the_gadgets(text: str) -> str:
    """Every category dropped but the one that loads the GameCalculator gadget."""
    kept = "[[Category:Pages using gadget GameCalculator]]"
    return without_categories(text.replace(kept, MARK)).replace(MARK, kept)


def revision(w: Wiki, title: str) -> dict[str, object] | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return None if "missing" in page else page["revisions"][0]


def main() -> int:
    w = Wiki(DEFAULT_API)
    expanded = (HERE / "sandbox" / "Gaming.wiki").read_text(encoding="utf-8")
    keep = "--gadget-category" in sys.argv
    draft = without_categories_but_the_gadgets(expanded) if keep else without_categories(expanded)
    gadget = "--no-gadget" not in sys.argv
    pages = [(DRAFT, draft)]
    if "--draft-only" not in sys.argv:
        pages.append((CHANGES, changes(w, gadget)))
        if gadget:
            pages.append((GADGET_PAGE, GADGET.read_text(encoding="utf-8")))
    before = {title: revision(w, title) for title, _ in pages}
    for title, text in pages:
        print(f"{title}: {len(text):,} characters, now {before[title] or 'missing'}")
    if "--write" not in sys.argv:
        if len(pages) > 1:
            (HERE / "sandbox" / "Changes.txt").write_text(pages[1][1], encoding="utf-8")
        print(f"plan only; gadget categories on the draft: {draft.count('Pages using gadget GameCalculator')}")
        return 0
    w.log_in(*upload.credentials(None, None))
    for title, text in pages:
        if revision(w, title) != before[title]:
            raise SystemExit(f"{title} moved since it was read")
        w.edit(title, text, SUMMARY_GADGET if keep and title == DRAFT else SUMMARY)
        print(f"wrote {title}: {revision(w, title)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
