"""Write Module:GameTable/sandbox: the draft (live Module:GameTable plus the
declared-table entry), guarded on both revisions. With --go it saves."""
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

LIVE, SANDBOX, LIVE_REV, SANDBOX_REV = "Module:GameTable", "Module:GameTable/sandbox", 102965, 100324
w = Wiki(DEFAULT_API)
draft = Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8")
revs = w.revisions([LIVE, SANDBOX])
assert revs[LIVE].revid == LIVE_REV, f"{LIVE} moved to {revs[LIVE].revid}: rebuild the draft on it"
assert revs[SANDBOX].revid == SANDBOX_REV, f"{SANDBOX} moved to {revs[SANDBOX].revid}"
assert revs[SANDBOX].user == "BigCoight", revs[SANDBOX].user
assert draft.startswith(revs[LIVE].text.split("\nlocal function defaultTitle")[0]), "draft does not start from live"
print(f"{SANDBOX}: {len(revs[SANDBOX].text)} -> {len(draft)} bytes; live {LIVE} rev {LIVE_REV}")
if "--go" not in sys.argv:
    raise SystemExit("dry run; nothing written")
w.log_in(*upload.credentials(None, None))
now = w.revisions([SANDBOX])[SANDBOX]
if now.revid != SANDBOX_REV:
    raise SystemExit(f"{SANDBOX} moved")
w.edit(SANDBOX, draft, "Draft: tables declared on a subject's data page, drawn by one function")
after = w.revisions([SANDBOX])[SANDBOX]
assert after.text.strip() == draft.strip(), "saved text differs from the draft"
print(f"saved {SANDBOX} rev {after.revid}")
