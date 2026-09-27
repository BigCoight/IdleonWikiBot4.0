"""Draw the currency pictures in The Caverns' article text through {{CurrencyIcon}}.

A fixed `24px` picture of a currency becomes `{{CurrencyIcon|...}}`, which keeps
the picture's own size under a 24px cap. Items drawn by {{ItemDisplay}} keep it:
their tooltip is the item's.

    python scratch/currency_icons.py        dry run: the diff, and the render check
    python scratch/currency_icons.py --go   write the pages, each guarded by its revision
"""

from __future__ import annotations

import difflib
import re
import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

PAGES = [f"The Caverns/{name}" for name in
         ("Shallow Caverns", "Glowshroom Tunnels", "Underground Overgrowth", "Sentinel Passages")]

#: (pattern, replacement). The resources read "<picture> Name" in the prose.
RULES = [
    (re.compile(r"\{\{Icons\|Opal\|24px\|text=([^}|]+)\}\}"), r"{{CurrencyIcon|Opal|text=\1}}"),
    (re.compile(r"\[\[File:(Fractal Fly|Everlog|Trench_fish)\.png\|24px\|link=\]\] (Fractal Fly|Everlog|Trench Fish)"),
     r"{{CurrencyIcon|\1|text=\2}}"),
]
SUMMARY = "Currency pictures through {{CurrencyIcon}}: own size, capped at 24px"

w = Wiki(DEFAULT_API)


def revision(title: str) -> int:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def check(title: str, text: str) -> str:
    got = w._call({"action": "parse", "format": "json", "title": title, "text": text,
                   "contentmodel": "wikitext", "prop": "text"}, post=True)
    body = got["parse"]["text"]["*"]
    errors = body.count('class="error') + body.count("scribunto-error")
    fixed = len(re.findall(r'<img[^>]*src="[^"]*/24px-(?:Opal|Fractal_Fly|Everlog|Trench_fish)\.png', body))
    styles = "currency-icon" in body and "mw-parser-output .currency-icon" in body
    return f"errors {errors}, fixed-width currency pictures left {fixed}, stylesheet {styles}"


def main() -> None:
    go = "--go" in sys.argv
    plans = {}
    for title in PAGES:
        base = revision(title)
        live = w.read(title) or ""
        new, count = live, 0
        for pattern, replacement in RULES:
            new, n = pattern.subn(replacement, new)
            count += n
        print(f"{title}: rev {base}; {count} replaced; {check(title, new)}")
        for line in list(difflib.unified_diff(live.split("\n"), new.split("\n"), lineterm="", n=0))[2:]:
            if not line.startswith("@@"):
                print("   ", line[:220])
        plans[title] = (base, new)
    if not go:
        print("nothing written. Pass --go to write.")
        return
    w.log_in(*upload.credentials(None, None))
    for title, (base, new) in plans.items():
        if revision(title) != base:
            print(f"  skipped {title}: moved since read")
            continue
        w.edit(title, new, SUMMARY)
        assert (w.read(title) or "") == new
        print(f"  wrote {title}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
