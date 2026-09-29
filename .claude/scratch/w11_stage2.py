"""W11 stage 2: the sandbox fixes, then the switch to the area data.

    python .claude/scratch/w11_stage2.py fix             dry run of the sandbox fixes
    python .claude/scratch/w11_stage2.py fix --go        write them
    python .claude/scratch/w11_stage2.py live            dry run of the switch
    python .claude/scratch/w11_stage2.py live --go       write it

`fix` creates Module:Area/notes and rewrites Module:Area/sandbox and
Module:AreaMapDisplay/sandbox from the drafts; saving the latter removes the
AreaData row its old comment stored. `live` replaces Module:Area,
Module:AreaMapDisplay, Template:AreaSection and Template:Worldtable/row with the
drafts, and points Data:Area Notes' problems line at Module:Area. The Worlds page
is migrated by area_migrate.py; the transcluding pages are purged by
purge_embedding.py.

Every page is built on its live text: a page is replaced whole only when its live
text is still the one read at the start of W11 (the revision named below), and
refused if it has moved. Diffs go to .claude/scratch/area_diffs/.
"""

from __future__ import annotations

import difflib
import pathlib
import sys

sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
import w11_stage1  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = pathlib.Path("wiki")
DIFFS = pathlib.Path(".claude/scratch/area_diffs")
w = Wiki(DEFAULT_API)


def draft(name: str) -> str:
    return (WIKI / name).read_text(encoding="utf-8")


def fix_pages() -> list[tuple[str, str, int | None, str]]:
    """(title, new text, the revision it must still be at or None for a new page, summary)."""
    summary = "W11: comments name templates without braces; notes read once per page; white-on-dark labels"
    return [
        ("Module:Area/notes", draft("Module_Area_notes.lua"), None,
         "W11: Data:Area Notes, parsed once per page for Module:Area"),
        ("Module:Area/sandbox", draft("Module_Area.lua"), revid("Module:Area/sandbox"), summary),
        ("Module:AreaMapDisplay/sandbox", w11_stage1.sandboxed(draft("Module_AreaMapDisplay.lua")),
         revid("Module:AreaMapDisplay/sandbox"), summary),
    ]


#: The live pages and the revisions W11 read them at (2026-09-29).
LIVE = {
    "Module:Area": ("Module_Area.lua", 84191),
    "Module:AreaMapDisplay": ("Module_AreaMapDisplay.lua", 91793),
    "Template:AreaSection": ("Template_AreaSection.wiki", 91268),
    "Template:Worldtable/row": ("Template_Worldtable_row.wiki", 78198),
}
LIVE_SUMMARY = ("W11: areas drawn from the game's data (Module:Area/data.json) and the wiki's notes "
                "(Data:Area Notes); the world maps are the game's pictures with its nodes")


def live_pages() -> list[tuple[str, str, int | None, str]]:
    out = [(title, draft(name), rev, LIVE_SUMMARY) for title, (name, rev) in LIVE.items()]
    notes = w.read("Data:Area Notes") or ""
    old = "{{#invoke:Area/sandbox|problems}}"
    if notes.count(old) != 1:
        raise SystemExit("Data:Area Notes' problems line is not where it was")
    out.append(("Data:Area Notes", notes.replace(old, "{{#invoke:Area|problems}}"),
                revid("Data:Area Notes"), "W11: the notes' problems from Module:Area"))
    return out


def revid(title: str) -> int | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return None if "missing" in page else int(page["revisions"][0]["revid"])


def main() -> None:
    step = sys.argv[1]
    pages = fix_pages() if step == "fix" else live_pages()
    DIFFS.mkdir(parents=True, exist_ok=True)
    out = []
    for title, text, rev, _ in pages:
        now = revid(title)
        live = w.read(title) or "" if now else ""
        state = "new" if rev is None else f"revision {rev}"
        if now != rev:
            state += f" -- REFUSED, the page is at {now}"
        out += difflib.unified_diff(live.splitlines(True), text.splitlines(True), f"{title} (live)", f"{title} (new)")
        print(f"{title}: {state}, {len(text.encode()):,} bytes")
    (DIFFS / f"stage2_{step}.diff").write_text("".join(out), encoding="utf-8")
    print(f"diff: {DIFFS / f'stage2_{step}.diff'}")
    if "--go" not in sys.argv:
        return
    if any(revid(title) != rev for title, _, rev, _ in pages):
        raise SystemExit("refused: a page has moved since it was read")
    w.log_in(*upload.credentials(None, None))
    for title, text, rev, summary in pages:
        if revid(title) != rev:
            raise SystemExit(f"{title} moved; stopped")
        w.edit(title, text, summary, content_model="" if rev else "Scribunto" if title.startswith("Module:") else "")
        print(f"saved {title}")


if __name__ == "__main__":
    main()
