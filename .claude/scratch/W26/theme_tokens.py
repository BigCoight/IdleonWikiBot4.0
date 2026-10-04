"""Card styling read from theme variables (the maintainer, 2026-10-04): each
value that sets the cards' look is a --gt-* variable with today's value as
its fallback, so a theme (MediaWiki:Timeless.css's light and dark blocks,
or any other) can set it. Chip corners back to 12 px.

  --gt-card-border       card border colour        (the skin's --accent-1)
  --gt-card-background   card background           (the skin's --base-2)
  --gt-card-hover        card tint on hover        (the skin's --accent-3)
  --gt-card-radius       card and picture corners  (3px)
  --gt-picture-background the picture's square     (the skin's --accent-2)
  --gt-chip-border       chip border colour        (the skin's --contrast-3)
  --gt-chip-background   chip background           (the skin's --base-1)
  --gt-chip-radius       chip corners              (12px)

Built on Template:GameTable/styles.css's live text at rev 100458.

    python .claude/scratch/W26/theme_tokens.py             plan and diff
    python .claude/scratch/W26/theme_tokens.py --sandbox   save to the sandbox
                                                           stylesheet (TemplateStyles
                                                           validates on save)
    python .claude/scratch/W26/theme_tokens.py --go        write the live page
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

CARD = (NL.join(["border: 1px solid var(--accent-1);", "{i}border-radius: 3px;", "{i}background-color: var(--base-2);"]),
        NL.join(["border: 1px solid var(--gt-card-border, var(--accent-1));",
                 "{i}border-radius: var(--gt-card-radius, 3px);",
                 "{i}background-color: var(--gt-card-background, var(--base-2));"]))
CHANGES = [
    # The four framed blocks: board cards, key lines, upgrade cards (one tab
    # in), number cards (two tabs in).
    (CARD[0].format(i="\t"), CARD[1].format(i="\t"), 3),
    (CARD[0].format(i="\t\t"), CARD[1].format(i="\t\t"), 1),
    ("background-image: linear-gradient(var(--accent-3), var(--accent-3));",
     "background-image: linear-gradient(var(--gt-card-hover, var(--accent-3)), var(--gt-card-hover, var(--accent-3)));", 1),
    (NL.join(["\tborder-radius: 3px;", "\tbackground-color: var(--accent-2);"]),
     NL.join(["\tborder-radius: var(--gt-card-radius, 3px);",
              "\tbackground-color: var(--gt-picture-background, var(--accent-2));"]), 1),
    (NL.join(["\tborder: 1px solid var(--contrast-3);", "\tborder-radius: 3px;", "\tbackground-color: var(--base-1);"]),
     NL.join(["\tborder: 1px solid var(--gt-chip-border, var(--contrast-3));",
              "\tborder-radius: var(--gt-chip-radius, 12px);",
              "\tbackground-color: var(--gt-chip-background, var(--base-1));"]), 1),
    ("/* The forms Module:GameTable's p.draw gives a table.",
     "/* Theme variables: a theme sets --gt-card-border, --gt-card-background,\n"
     "   --gt-card-hover, --gt-card-radius, --gt-picture-background,\n"
     "   --gt-chip-border, --gt-chip-background and --gt-chip-radius; each falls\n"
     "   back to the skin's own variable or today's size. */\n\n"
     "/* The forms Module:GameTable's p.draw gives a table.", 1),
]

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


now = rev(TITLE)
if now["revid"] != BASE or now["user"] != "BigCoight":
    raise SystemExit(f"{TITLE} is at {now}, not {BASE}; nothing written")
live = w.read(TITLE)
new = live
for old, rep, count in CHANGES:
    if new.count(old) != count:
        raise SystemExit(f"expected {count} of {old!r}, found {new.count(old)}; nothing written")
    new = new.replace(old, rep)
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=1)))
if "--sandbox" in sys.argv:
    w.log_in(*upload.credentials(None, None))
    w.edit(SANDBOX, new, "W26: theme variables for the card styling (validation)", content_model="sanitized-css")
    print("sandbox saved", rev(SANDBOX)["revid"])
elif "--go" in sys.argv:
    w.log_in(*upload.credentials(None, None))
    if rev(TITLE)["revid"] != BASE:
        raise SystemExit(f"{TITLE} moved; nothing written")
    w.edit(TITLE, new, "W26: card styling from theme variables (--gt-*), each falling back to the skin; chips 12 px",
           content_model="sanitized-css")
    (ROOT / "wiki" / "Template_GameTable_styles.css").write_text(w.read(TITLE), encoding="utf-8", newline=NL)
    print("written", TITLE, rev(TITLE)["revid"])
else:
    print("dry run: nothing written")
