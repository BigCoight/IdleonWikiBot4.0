"""Module:Gaming: the Mutation upgrade's card, typed a level: chance to evolve, and bits per level.

    python .claude/scratch/W52/mutate_module.py [--go]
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

TITLE = "Module:Gaming"
ANCHOR = "layout.bogLog = {"
NEW = """layout.mutate = {
    caption = 'Mutation Upgrade',
    columns = {
        { kind = 'plain', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'costs',
            head = 'Chance To Evolve',
            id = 'effect',
            formula = { field = 'effect_formula' },
            lines = { { 'Each Growth Cycle', 'next' } },
            format = { field = 'effect_format' },
            unit = { field = 'effect_unit' },
        },
        {
            kind = 'costs',
            head = 'Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'bits',
            today = { kind = 'bits', field = 'first_cost', before = "'''Level 0:''' " },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

"""
SUMMARY = "Gaming: the Mutation upgrade's card, its chance to evolve and bit cost by level, from the game's rules"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    base = revid(wiki, TITLE)
    live = wiki.read(TITLE) or ""
    assert live.count(ANCHOR) == 1 and "layout.mutate" not in live
    new = live.replace(ANCHOR, NEW + ANCHOR, 1)
    print(f"{TITLE} rev {base['revid']}, last {base['user']}")
    print("\n".join(line for line in difflib.unified_diff(live.splitlines(), new.splitlines(), lineterm="", n=0)
                    if line[:1] == "+" and not line.startswith("+++")))
    got = wiki._call({"action": "parse", "format": "json", "title": "Gaming", "text": "{{#invoke:Gaming|mutate}}",
                      "prop": "text", "templatesandboxtitle": TITLE, "templatesandboxtext": new,
                      "templatesandboxcontentmodel": "Scribunto"}, post=True)["parse"]["text"]["*"]
    print("errors", len(re.findall(r'class="(?:error|scribunto-error)', got)),
          re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", got))[:400])
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    if revid(wiki, TITLE)["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved")
    wiki.edit(TITLE, new, SUMMARY)
    print("saved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
