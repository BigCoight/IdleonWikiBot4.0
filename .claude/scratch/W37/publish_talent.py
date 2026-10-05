"""Publish Module:Talent's draft on the revision the last publish saved, then purge and check.

The live text must still be what this branch saved at ``BASE``; the draft is
`wiki/Module_Talent.lua`. Afterwards every page calling `Template:TalentTable`
is purged and parsed. Without --write it prints the plan and writes nothing.

    python .claude/scratch/W37/publish_talent.py [--write]
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from publish import after, norm  # noqa: E402

TITLE = "Module:Talent"
#: The revision the last publish saved, and the commit whose copy it saved.
BASE, SAVED_AT = 102653, "9190fc9a"
SUMMARY = "Talents whose value rises by more each level, or falls each level, drawn as cards; the icon grid shows each talent's picture"


def main() -> int:
    w = Wiki(DEFAULT_API)
    got = w.revisions([TITLE])[TITLE]
    assert got is not None
    live = norm(w.read(TITLE) or "")
    saved = norm(subprocess.run(["git", "show", f"{SAVED_AT}:wiki/Module_Talent.lua"], capture_output=True,
                                text=True, encoding="utf-8", cwd=ROOT, check=True).stdout)
    draft = (ROOT / "wiki" / "Module_Talent.lua").read_text(encoding="utf-8")
    if got.revid != BASE or live != saved:
        raise SystemExit(f"{TITLE} moved: revid {got.revid} by {got.user}, built on {BASE}")
    print(f"{TITLE}: revid {got.revid} by {got.user}; {len(norm(draft)):,} characters to save")
    if "--write" not in sys.argv:
        print("plan only")
        return 0
    w.log_in(*upload.credentials(None, None))
    if w.revisions([TITLE])[TITLE].revid != BASE:
        raise SystemExit(f"{TITLE} moved since it was read")
    w.edit(TITLE, draft, SUMMARY)
    if norm(w.read(TITLE) or "") != norm(draft):
        raise SystemExit(f"{TITLE} saved text differs from the draft")
    print(f"wrote {TITLE}: revid {w.revisions([TITLE])[TITLE].revid}")
    after(w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
