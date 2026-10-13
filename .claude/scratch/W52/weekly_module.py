"""Module:WeeklyBattles: a "Digits" task's description also shows the smallest count it accepts.

    python .claude/scratch/W52/weekly_module.py [--go]

Dry: prints the diff and renders Weekly Battles with the draft (TemplateSandbox). --go saves on the
revision read.
"""

from __future__ import annotations

import argparse
import difflib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from set1 import revid  # noqa: E402

TITLE = "Module:WeeklyBattles"
OLD = """            field = 'requirement',
            fill = { ['{'] = { kind = 'amount', field = 'level' } },
        },"""
NEW = """            field = 'requirement',
            fill = { ['{'] = { kind = 'amount', field = 'level' } },
            -- A task counting digits: the smallest count the game reads as that many.
            ['then'] = { { kind = 'number', field = 'least', commas = true, empty = '', before = ' (', after = '+)' } },
        },"""
SUMMARY = "Weekly Battles: a digits task shows the smallest count it accepts, from the game's rule"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    base = revid(wiki, TITLE)
    live = wiki.read(TITLE) or ""
    assert live.count(OLD) == 1
    new = live.replace(OLD, NEW, 1)
    print(f"{TITLE} rev {base['revid']}, last {base['user']}")
    print("\n".join(difflib.unified_diff(live.splitlines(), new.splitlines(), lineterm="", n=1)))
    if not args.go:
        got = wiki._call({"action": "parse", "format": "json", "page": "Weekly Battles", "prop": "text",
                          "templatesandboxtitle": TITLE, "templatesandboxtext": new,
                          "templatesandboxcontentmodel": "Scribunto"}, post=True)["parse"]["text"]["*"]
        print("errors", len(re.findall(r'class="(?:error|scribunto-error)', got)))
        print([m for m in re.findall(r"Digits of [^<]{0,40}", got)][:8])
        return 0
    wiki.log_in(*upload.credentials(None, None))
    if revid(wiki, TITLE)["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved")
    wiki.edit(TITLE, new, SUMMARY)
    print("saved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
