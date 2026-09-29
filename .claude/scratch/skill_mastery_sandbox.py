"""The Skill Mastery sandbox page: every live mastery table beside the table that replaces it.

    python .claude/scratch/skill_mastery_sandbox.py OUT.wiki

Reads the live articles; writes nothing to the wiki. The page it builds is
saved to User:<account>/sandbox/SkillMastery only with the maintainer's go.
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from skill_mastery_migrate import ARTICLES, innermost  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402


def main() -> None:
    w = Wiki(DEFAULT_API)
    out = [
        "Each mastery table as the article types it today (left) beside the "
        "{{tl|SkillMasteryTable}} call that replaces it (right). Drawn from "
        "[[Module:SkillMastery/data.json]]; notes from [[Data:Skill Mastery Notes]].",
        "",
    ]
    count = 0
    for title in ARTICLES:
        text = w.read(title) or ""
        for s, e, arg in innermost(text, title):
            table = text[s:e]
            call = f"{{{{SkillMasteryTable|{arg}}}}}"
            count += 1
            out += [
                f"== [[{title}]]: {arg} ==",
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
    pathlib.Path(sys.argv[1]).write_text("\n".join(out), encoding="utf-8")
    print(f"{count} tables, {len(chr(10).join(out)):,} bytes")


if __name__ == "__main__":
    main()
