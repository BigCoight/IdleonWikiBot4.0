"""Every colour on a card from the theme, and chips back to 12 px corners
(the maintainer, 2026-10-04). Template:GameTable/styles.css, built on the
live text at rev 100458.

TemplateStyles on this wiki takes var() only where a colour goes
(background, color, and the colour inside border or outline), with no
nested var() and no variable of the stylesheet's own; sizes cannot be
variables. So the three fixed greys left take the skin's variables:

  key line highlight     rgba grey  -> var(--accent-1)
  group heading tint     rgba grey  -> var(--base-1)
  foot field rule        rgba grey  -> var(--contrast-3)

The sandbox stylesheet, used for the TemplateStyles probes, is reset to
the saved live text.

    python .claude/scratch/W26/theme_colours.py          plan and diff
    python .claude/scratch/W26/theme_colours.py --go     write
"""

import difflib
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Template:GameTable/styles.css"
SANDBOX = "User:BigCoight/sandbox/Card Review/styles.css"
BASE = 100458
NL = chr(10)
CHANGES = [
    (NL.join(["\tborder: 1px solid var(--contrast-3);", "\tborder-radius: 3px;", "\tbackground-color: var(--base-1);"]),
     NL.join(["\tborder: 1px solid var(--contrast-3);", "\tborder-radius: 12px;", "\tbackground-color: var(--base-1);"])),
    ("\toutline: 2px solid rgba(128, 128, 128, 0.9);", "\toutline: 2px solid var(--accent-1);"),
    ("\tbackground: rgba(128, 128, 128, 0.12);", "\tbackground-color: var(--base-1);"),
    ("\tborder-top: 1px solid rgba(128, 128, 128, 0.35);", "\tborder-top: 1px solid var(--contrast-3);"),
]

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


now = rev(TITLE)
if now["revid"] != BASE or now["user"] != "BigCoight":
    raise SystemExit(f"{TITLE} is at {now}, not {BASE}; nothing written")
live = w.read(TITLE)
new = live
for old, rep in CHANGES:
    if new.count(old) != 1:
        raise SystemExit(f"expected one of {old!r}, found {new.count(old)}; nothing written")
    new = new.replace(old, rep, 1)
if "rgba(128, 128, 128" in new:
    raise SystemExit("a fixed grey is left; nothing written")
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=1)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev(TITLE)["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: chips back to 12 px corners; every card colour from the skin's theme variables",
       content_model="sanitized-css")
saved = w.read(TITLE)
(ROOT / "wiki" / "Template_GameTable_styles.css").write_text(saved, encoding="utf-8", newline=NL)
print("written", TITLE, rev(TITLE)["revid"])
w.edit(SANDBOX, saved, "W26: sandbox stylesheet reset to the live one after TemplateStyles probes",
       content_model="sanitized-css")
print("sandbox reset", rev(SANDBOX)["revid"])
