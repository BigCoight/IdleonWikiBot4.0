"""The sandbox pass: talent tabs as cards beside today's blocks, and a change list.

Writes, each only if missing or on the revision read just before:

- `Module:Talent/sandbox`: the draft `Module:Talent` without `p.store` (the
  sandbox stores nothing), drawing with the two sandbox copies below;
- `Module:GameTable/sandbox/Across`: the draft `Module:GameTable` (`across` of
  any count), reading the sandbox stylesheet;
- `Template:GameTable/sandbox/Across.css`: the draft stylesheet (five across);
- `User:BigCoight/sandbox/Talent Cards`: four tabs, each as cards (the
  sandbox module's call) and as today (`TalentTable`'s call);
- `User:BigCoight/sandbox/Talent Cards/Changes`: every changed line of each
  live page a later go would write, red and green.

Without --write it prints the plan and writes nothing. ``--only <title>``
(repeatable) writes only the pages named.

    python .claude/scratch/W37/sandbox_pass.py [--write] [--only <title>]...
"""

from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
WIKI = ROOT / "wiki"
DRAFT = "User:BigCoight/sandbox/Talent Cards"
CHANGES = DRAFT + "/Changes"
TALENT_SANDBOX = "Module:Talent/sandbox"
TABLE_SANDBOX = "Module:GameTable/sandbox/Across"
STYLES_SANDBOX = "Template:GameTable/sandbox/Across.css"
SUMMARY = "Sandbox: talent tabs as cards, five to a row (drafts; nothing live changes)"
#: The tabs drawn: the page each sits on and its call's parameters.
TABS = [
    ("Barbarian", "class=Barbarian"),
    ("Bowman", "class=Bowman"),
    ("Elemental Sorcerer", "class=Elemental Sorcerer"),
    ("Special Talents", "class=Special Talent 2"),
]
ROW = {
    "-": 'style="background-color:rgba(220,40,40,0.22)"',
    "+": 'style="background-color:rgba(40,170,60,0.22)"',
    " ": 'style="opacity:0.6"',
}
#: The live pages a later go would write: title, local draft, what changes.
PAGES = [
    ("Module:Talent", WIKI / "Module_Talent.lua",
     "p.tab (new): a talent tab's heading, icon grid and cards. p.store, p.note and p.talents are unchanged."),
    ("Module:GameTable", WIKI / "Module_GameTable.lua",
     "across takes any count (3 draws exactly as before; 5 is a talent tab)."),
    ("Template:GameTable/styles.css", WIKI / "Template_GameTable_styles.css",
     "Five cards to a row for across = 5, at 851 px and wider, beside the three-across rule."),
    ("Template:TalentTable", WIKI / "Template_TalentTable.wiki",
     "One #invoke of Module:Talent's tab with the same parameters; the documentation says what it draws. "
     "Every article calling it changes with this one write; no article is edited."),
]


def replaced(text: str, pairs: list[tuple[str, str]]) -> str:
    for old, new in pairs:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


def talent_sandbox() -> str:
    """The draft Module:Talent with no store, drawing with the sandbox copies."""
    text = (WIKI / "Module_Talent.lua").read_text(encoding="utf-8")
    store = re.search(r"\nfunction p\.store\(frame\)\n.*?\nend\n", text, flags=re.S)
    assert store and text.count("function p.store(frame)") == 1
    text = text[: store.start()] + "\n" + text[store.end():]
    return replaced(text, [
        ("    table = 'Module:GameTable',", f"    table = '{TABLE_SANDBOX}',"),
        # The special tabs turn into cards together; the sandbox draws Special Talent 2 as cards to show one.
        ("    if special then\n        talents = {}", "    if false then\n        talents = {}"),
        ("-- Stores the Talents Cargo table from Module:Talent/data.json.\n",
         "-- Sandbox copy of Module:Talent's tab, drawing with Module:GameTable/sandbox/Across.\n"
         "-- It stores nothing. Safe to edit or delete.\n"),
    ])


def table_sandbox() -> str:
    text = (WIKI / "Module_GameTable.lua").read_text(encoding="utf-8")
    old = "src = 'Template:GameTable/styles.css'"
    count = text.count(old)
    assert count >= 1
    return text.replace(old, f"src = '{STYLES_SANDBOX}'")


def draft_page() -> str:
    out = ["Talent tabs drawn as cards by the draft [[Module:Talent/sandbox]], each above the same tab as the "
           "live [[Template:TalentTable]] draws it today. A note naming one article is not shown here, "
           "since this page is not that article. Special Talent 2 is drawn as cards here to show one; on "
           "[[Special Talents]] the four tabs turn into cards together, once every one of them can.", "__NOTOC__"]
    for page, params in TABS:
        name = params.split("=", 1)[1]
        out.append(f"== {name} (on [[{page}]]) ==")
        out.append("=== Cards ===")
        out.append(f"{{{{#invoke:Talent/sandbox|tab|{params}}}}}")
        out.append("=== Today ===")
        out.append(f"{{{{TalentTable|{params}}}}}")
    return "\n\n".join(out) + "\n"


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
    return (w.read(title) or "").replace("\r\n", "\n")


def changes(w: Wiki) -> str:
    out = ["Talent tabs as cards: what a later go would write on the live wiki. Nothing here changes a live "
           "page. The draft: [[" + DRAFT + "]].", "== Modules and templates =="]
    for title, path, note in PAGES:
        new = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        out.append(diff_table(title, live(w, title), new, note))
    return "\n\n".join(out) + "\n"


def revision(w: Wiki, title: str) -> dict[str, object] | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return None if "missing" in page else page["revisions"][0]


def main() -> int:
    w = Wiki(DEFAULT_API)
    for title, path, _ in PAGES:
        local = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        base = (ROOT / "wiki" / path.name).read_text(encoding="utf-8")
        assert base, title
        print(f"{title}: live {revision(w, title)}, draft {len(local):,} characters")
    pages = [
        (STYLES_SANDBOX, (WIKI / "Template_GameTable_styles.css").read_text(encoding="utf-8"), "sanitized-css"),
        (TABLE_SANDBOX, table_sandbox(), "Scribunto"),
        (TALENT_SANDBOX, talent_sandbox(), "Scribunto"),
        (DRAFT, draft_page(), ""),
        (CHANGES, changes(w), ""),
    ]
    before = {title: revision(w, title) for title, _, _ in pages}
    for title, text, _ in pages:
        print(f"{title}: {len(text):,} characters, now {before[title] or 'missing'}")
    out = HERE / "sandbox"
    out.mkdir(exist_ok=True)
    for title, text, _ in pages:
        (out / (re.sub(r"[^\w]+", "_", title) + ".txt")).write_text(text, encoding="utf-8")
    if "--write" not in sys.argv:
        print("plan only; the texts are under sandbox/")
        return 0
    only = [sys.argv[at + 1] for at, arg in enumerate(sys.argv) if arg == "--only"]
    if only:
        unknown = set(only) - {title for title, _, _ in pages}
        assert not unknown, unknown
        pages = [page for page in pages if page[0] in only]
    w.log_in(*upload.credentials(None, None))
    for title, text, model in pages:
        if revision(w, title) != before[title]:
            raise SystemExit(f"{title} moved since it was read")
        w.edit(title, text, SUMMARY, content_model=model if before[title] is None else "")
        print(f"wrote {title}: {revision(w, title)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
