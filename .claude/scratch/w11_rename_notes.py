"""Move Module:Area/notes to Module:Area/Notes and point Module:Area at it.

The move leaves no redirect. Module:Area's mw.loadData line is replaced on its
live text (asserted once, revision guarded) straight after, and the pages that
use Module:Area are purged by purge_embedding.py.

    python .claude/scratch/w11_rename_notes.py          dry run
    python .claude/scratch/w11_rename_notes.py --go     write
"""

from __future__ import annotations

import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OLD, NEW = "Module:Area/notes", "Module:Area/Notes"
LINE = "mw.loadData('Module:Area/notes')"
w = Wiki(DEFAULT_API)


def revision(title: str) -> dict | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return None if "missing" in page else page["revisions"][0]


def main() -> None:
    old, new, module = revision(OLD), revision(NEW), revision("Module:Area")
    live = w.read("Module:Area") or ""
    if old is None or new is not None or live.count(LINE) != 1:
        raise SystemExit(f"refused: {OLD} {old}, {NEW} {new}, the line occurs {live.count(LINE)} times")
    print(f"move {OLD} (revision {old['revid']}) -> {NEW}; Module:Area revision {module['revid']}")
    if "--go" not in sys.argv:
        return
    w.log_in(*upload.credentials(None, None))
    w._call({"action": "move", "format": "json", "from": OLD, "to": NEW, "noredirect": "1",
             "reason": "W11: new pages are named in Title Case", "token": w._token}, post=True)
    if revision("Module:Area")["revid"] != module["revid"]:
        raise SystemExit("Module:Area moved since it was read; its line still names the old title")
    w.edit("Module:Area", live.replace(LINE, "mw.loadData('Module:Area/Notes')"),
           "W11: the notes module is Module:Area/Notes")
    print(f"moved; {OLD} {'gone' if revision(OLD) is None else 'STILL THERE'}; Module:Area saved")


if __name__ == "__main__":
    main()
