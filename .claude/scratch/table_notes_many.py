"""Module:TableNotes created and Template:TableNotes pointed at it, so an article names any number of notes pages.

The module is created with `createonly`; the template is edited only if its
latest revision is still the one this task created it at. The 24 articles are then purged and each box is checked.

    python .claude/scratch/table_notes_many.py --go
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_notes_swap import PAGES  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "TableNotes names any number of notes pages (Module:TableNotes)"
WIKI = ROOT / "wiki"

if "--go" not in sys.argv:
    raise SystemExit("pass --go to write")
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))

module = (WIKI / "Module_TableNotes.lua").read_text(encoding="utf-8")
answer = w._call({"action": "edit", "format": "json", "title": "Module:TableNotes", "text": module,
                  "summary": SUMMARY, "bot": "1", "createonly": "1", "token": w._token or ""}, post=True)
if answer.get("edit", {}).get("result") != "Success":
    raise SystemExit(f"refused: Module:TableNotes: {answer}")
print("created Module:TableNotes")

title = "Template:TableNotes"
#: The revision this task created the template at; nobody has edited it since if it is still the latest.
CREATED = 98203
got = w._call({"action": "query", "format": "json", "prop": "revisions",
               "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
base = next(iter(got["query"]["pages"].values()))["revisions"][0]
if base["revid"] != CREATED:
    raise SystemExit(f"{title} has been edited since it was created (rev {base['revid']}); refused")
new = (WIKI / "Template_TableNotes.wiki").read_text(encoding="utf-8")
got = w._call({"action": "query", "format": "json", "prop": "revisions",
               "titles": title, "rvprop": "ids", "rvlimit": "1"})
if next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"] != base["revid"]:
    raise SystemExit(f"{title} moved since it was read")
w.edit(title, new, SUMMARY)
for page, local in ((title, "Template_TableNotes.wiki"), ("Module:TableNotes", "Module_TableNotes.lua")):
    saved = w.read(page) or ""
    (WIKI / local).write_text(saved + ("" if saved.endswith("\n") else "\n"), encoding="utf-8", newline="\n")
    print(f"read back {page}: {'same' if saved.rstrip() == (new if page == title else module).rstrip() else 'DIFFERS'}")

titles = [p[0] for p in PAGES]
for at in range(0, len(titles), 20):
    w._call({"action": "purge", "format": "json", "titles": "|".join(titles[at:at + 20])}, post=True)
bad = 0
for page in titles:
    html = w._call({"action": "parse", "format": "json", "page": page, "prop": "text",
                    "disablelimitreport": "1"})["parse"]["text"]["*"]
    errors = re.findall(r'class="(?:error|scribunto-error)"[^>]*>(.*?)<', html)
    if errors or "how to add a note" not in html:
        bad += 1
        print("  PROBLEM", page, errors[:2])
print(f"{len(titles)} articles purged and rendered; {bad} with a problem")
