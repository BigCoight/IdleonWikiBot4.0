"""The batch 2 sandbox page: Sailing's and The Caverns' live tables beside their replacements.

    python .claude/scratch/batch2_sandbox.py OUT.wiki

Reads the live articles; writes nothing to the wiki.
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from caverns_migrate import TABLES  # noqa: E402
from sailing_migrate import which  # noqa: E402
from skill_mastery_migrate import spans  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402


def section(title: str, table: str, call: str) -> list[str]:
    return [
        f"== [[{title}]] ==",
        '{| style="width:100%"',
        '! style="width:50%" | Live !! New: <code><nowiki>' + call + "</nowiki></code>",
        "|-",
        '| style="vertical-align:top" |',
        table,
        '| style="vertical-align:top" |',
        call,
        "|}",
        "",
    ]


def main() -> None:
    w = Wiki(DEFAULT_API)
    out = ["Each table as the article types it today (left) beside the call that "
           "replaces it (right). Sailing from [[Module:SailingShips/data.json]] and "
           "[[Data:Sailing Notes]]; The Caverns from [[Module:Caverns/data.json]] and "
           "[[Data:Caverns Notes]].", ""]
    sailing = w.read("Sailing") or ""
    for s, e in spans(sailing):
        arg = which(sailing[s:e])
        if arg:
            out += section("Sailing", sailing[s:e], f"{{{{#invoke:SailingShips|{arg}}}}}")
    for title, marker, call in TABLES:
        text = w.read(title) or ""
        found = [(s, e) for s, e in spans(text) if marker in text[s:e]]
        s, e = min(found, key=lambda span: span[1] - span[0])
        out += section(title, text[s:e], call)
    pathlib.Path(sys.argv[1]).write_text("\n".join(out), encoding="utf-8")
    print(f"{sum(1 for line in out if line.startswith('== '))} tables, {len(chr(10).join(out)):,} bytes")


if __name__ == "__main__":
    main()
