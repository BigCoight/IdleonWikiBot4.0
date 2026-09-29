"""Replace the notes comment at the top of each migrated article with {{TableNotes}}.

Batches 1 and 2 put a hidden comment naming the notes page at the top of each
article whose tables read one. `Template:TableNotes` says the same to every
reader and editor; this swaps each comment (both, on Sailing) for one call.
Nothing else on the page is touched.

A page is refused if its top does not hold exactly the comments this task
added, or if its revision moved between the read and the save.

    python .claude/scratch/table_notes_swap.py          dry run; diffs under .claude/scratch/table_notes_diffs/
    python .claude/scratch/table_notes_swap.py --go     write
"""

from __future__ import annotations

import difflib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from caverns_migrate import COMMENT as CAVERNS  # noqa: E402
from sailing_migrate import COMMENT as SAILING  # noqa: E402
from skill_mastery_migrate import ARTICLES  # noqa: E402
from skill_mastery_migrate import COMMENT as MASTERY  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "Notes pointer: the hidden comment becomes {{TableNotes}}"
DIFFS = ROOT / ".claude" / "scratch" / "table_notes_diffs"

#: Each article: the comments at its top, in order, and the call replacing them.
PAGES: list[tuple[str, str, str]] = [
    (title, MASTERY, "{{TableNotes|Skill Mastery}}\n") for title in ARTICLES if title != "Sailing"
] + [
    ("Sailing", SAILING + MASTERY, "{{TableNotes|Skill Mastery|Sailing}}\n"),
    ("The Caverns/Shallow Caverns", CAVERNS, "{{TableNotes|Caverns}}\n"),
    ("The Caverns/Glowshroom Tunnels", CAVERNS, "{{TableNotes|Caverns}}\n"),
    ("The Caverns/Underground Overgrowth", CAVERNS, "{{TableNotes|Caverns}}\n"),
]


def main() -> None:
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    DIFFS.mkdir(parents=True, exist_ok=True)
    if go:
        w.log_in(*upload.credentials(None, None))

    def revision(title: str) -> dict[str, object]:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
        return next(iter(got["query"]["pages"].values()))["revisions"][0]

    written = refused = 0
    for title, top, call in PAGES:
        base = revision(title)
        live = w.read(title) or ""
        if not live.startswith(top) or live.count(top) != 1:
            print(f"  REFUSED  {title}: its top is not the comment(s) this task added")
            refused += 1
            continue
        new = call + live[len(top):]
        diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), title, title + " (new)"))
        (DIFFS / (title.replace("/", "_").replace(" ", "_") + ".diff")).write_text(diff, encoding="utf-8")
        print(f"  {title:36} rev {base['revid']} by {base['user']:14} {call.strip()}")
        if not go:
            continue
        if revision(title)["revid"] != base["revid"]:
            print(f"  REFUSED  {title}: the page moved since it was read")
            refused += 1
            continue
        w.edit(title, new, SUMMARY)
        written += 1
    print(f"written {written}, refused {refused}, dry run {not go}")


if __name__ == "__main__":
    main()
