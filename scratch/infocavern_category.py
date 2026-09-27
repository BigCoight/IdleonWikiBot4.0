"""File a cavern's page under its base page's category, and articles only.

`Template:InfoCavern` adds `[[Category:{{PAGENAME}}]]`. On a subpage such as
`The Caverns/Shallow Caverns` that names a category per subpage; `{{BASEPAGENAME}}`
names `The Caverns` on the subpage and on the page itself. The categories are
added in the main namespace only, so a sandbox copy is not filed.

    python scratch/infocavern_category.py        dry run: the diff
    python scratch/infocavern_category.py --go   write it
"""

from __future__ import annotations

import difflib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Template:InfoCavern"
OLD = "</infobox>[[Category:Caverns]][[Category:{{PAGENAME}}]]</includeonly>"
NEW = ("</infobox>{{#ifeq:{{NAMESPACE}}||[[Category:Caverns]][[Category:{{BASEPAGENAME}}]]}}"
       "</includeonly>")
SUMMARY = "Category from the base page, so a subpage is filed under The Caverns; articles only"

w = Wiki(DEFAULT_API)


def revision() -> dict[str, object]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


base = revision()
live = w.read(TITLE) or ""
assert live.count(OLD) == 1, f"{TITLE}: the category line is not there exactly once"
new = live.replace(OLD, NEW, 1)
print(f"{TITLE}: rev {base['revid']} by {base['user']}")
for line in list(difflib.unified_diff(live.split("\n"), new.split("\n"), lineterm="", n=0))[2:]:
    print("   ", line)
if "--go" not in sys.argv:
    raise SystemExit("nothing written. Pass --go to write.")
w.log_in(*upload.credentials(None, None))
if revision()["revid"] != base["revid"]:
    raise SystemExit(f"{TITLE} moved")
w.edit(TITLE, new, SUMMARY)
assert (w.read(TITLE) or "") == new
print("saved")
