"""Patch live wiki pages by exact replacements, each guarded on its revision.

Each patch is a page and a list of (old, new) pairs; every `old` must occur in
the live text exactly once, or the page is refused. Diffs go to removals/.

    python patch_live.py patches.json          dry run
    python patch_live.py patches.json --go     the chain stops at the first refusal

patches.json: {"summary": "...", "name": "diff file name", "pages": {"Title": [[old, new], ...]}}
"""
import difflib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[3]))
sys.path.insert(0, str(HERE.parent))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from retire_datarow import revision, save  # noqa: E402

spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
if go:
    w.log_in(*upload.credentials(None, None))
diffs, done = [], 0
for title, pairs in spec["pages"].items():
    got = revision(w, title)
    if got is None:
        sys.exit(f"{title}: missing; stopped")
    revid, text = got
    new = text
    for old, rep in pairs:
        if new.count(old) != 1:
            sys.exit(f"{title}: {old[:70]!r} found {new.count(old)} times; stopped")
        new = new.replace(old, rep)
    diffs += difflib.unified_diff(text.splitlines(), new.splitlines(), title, title, n=1, lineterm="")
    if go:
        if not save(w, title, revid, new, spec["summary"]):
            sys.exit(f"{title}: moved before the save; stopped")
        done += 1
    print(f"{title}: {'saved' if go else 'ready'}")
(HERE.parent / "removals" / f"{spec['name']}.diff").write_text("\n".join(diffs), encoding="utf-8")
print(f"{len(spec['pages'])} pages" + (f", {done} saved" if go else " (dry run)"))
