"""The coins kind's format read where the price kind calls it without a part. Dry run without --go.

Built on live Module:GameTable at the base revision named, revision-guarded,
one line changed; Divinity purged and its tables checked for errors after.
"""
import re
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE, BASE, ACCOUNT = "Module:GameTable", 103038, "BigCoight"
OLD = "    return '{{Coindisplay|' .. string.format(part.format or '%.17g', value) .. '}}'"
NEW = "    return '{{Coindisplay|' .. string.format((part and part.format) or '%.17g', value) .. '}}'"
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
live = w.revisions([TITLE])[TITLE]
if live.revid != BASE or live.user != ACCOUNT:
    raise SystemExit(f"STOPPED: {TITLE} is rev {live.revid} by {live.user}, planned on {BASE}")
assert live.text.count(OLD) == 1
text = live.text.replace(OLD, NEW)
print(f"{TITLE} rev {live.revid}: one line changed")
if not go:
    print("dry run; nothing written")
    raise SystemExit(0)
w.log_in(*upload.credentials(None, None))
now = w.revisions([TITLE])[TITLE]
if now.revid != BASE:
    raise SystemExit(f"STOPPED: {TITLE} moved to rev {now.revid}")
w.edit(TITLE, text, "Coins: the number format read only where a part is given (a price in coins gives none)")
after = w.revisions([TITLE])[TITLE]
assert after.text.strip() == text.strip()
print(f"  saved {TITLE} rev {after.revid}")
print("purged", w.purge(["Divinity"]))
html = w._call({"action": "parse", "page": "Divinity", "prop": "text", "disablelimitreport": "1"}, post=True)
errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', html["parse"]["text"]["*"]))
print("Divinity errors:", errors)
