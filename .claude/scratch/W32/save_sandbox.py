"""Save the one sandbox page the maintainer gave a go for; refuse if it exists."""
import pathlib
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
TITLE = "User:BigCoight/sandbox/Bonuses"
text = (pathlib.Path(__file__).parent / "sandbox_Bonuses.wiki").read_text(encoding="utf-8")
w = Wiki(DEFAULT_API)
if w.read(TITLE) is not None:
    raise SystemExit(f"{TITLE} exists; not overwriting")
w.log_in(*upload.credentials(None, None))
if w.read(TITLE) is not None:
    raise SystemExit(f"{TITLE} appeared; not overwriting")
w.edit(TITLE, text, "Bonus lists drawn from the game's stat formulas: drafts for review")
got = w.revisions([TITLE])[TITLE]
print("saved", TITLE, got)
