"""Blank Research's Skill Mastery until the developer answers (decision 300, revised).

Two edits, each built on the live page, asserted to apply once, and guarded
by revision:

- Data:Skill Mastery Notes: the Research lines inside a comment giving the
  reason, so the module reads none of them and an editor can restore them.
- Module:SkillMastery: a skill with no lines draws a plain sentence, not an
  error.

    python .claude/scratch/skill_mastery_blank_research.py          dry run: diffs printed
    python .claude/scratch/skill_mastery_blank_research.py --go     write
"""

from __future__ import annotations

import difflib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "Research's Skill Mastery blanked until the game lists one"

NOTES = "Data:Skill Mastery Notes"
NOTES_OLD = "<!-- Research: not in the game's Rift list on build 1.22. -->\n"
RESEARCH_LINES = [
    "{{SkillMasteryNote|Research|150|display=+25% Research EXP gain}}",
    "{{SkillMasteryNote|Research|200|display=+10% Research Efficiency}}",
    "{{SkillMasteryNote|Research|300|display=+5% Total Damage}}",
    "{{SkillMasteryNote|Research|400|display=+10% All skill EXP}}",
    "{{SkillMasteryNote|Research|500|display=+5% All skill efficiency}}",
    "{{SkillMasteryNote|Research|750|display=+1% Printer output}}",
    "{{SkillMasteryNote|Research|1000|display=+25% All skill EXP}}",
]
NOTES_BLOCK = NOTES_OLD + "\n".join(RESEARCH_LINES) + "\n"
NOTES_NEW = (
    "<!-- Research: blanked. The game's Rift screen lists no Skill Mastery for\n"
    "Research (build 1.22), and the developer has been asked whether it should.\n"
    "The lines the wiki carried are kept here; remove this comment's markers to\n"
    "show them again.\n" + "\n".join(RESEARCH_LINES) + "\n-->\n"
)

MODULE = "Module:SkillMastery"
MODULE_OLD = (
    "    return '<span class=\"error\">SkillMastery has no skill named ' .. "
    "mw.text.nowiki(name) .. '</span>'\n"
)
MODULE_NEW = (
    "    return \"''The game's Rift screen lists no Skill Mastery for \" .. "
    "mw.text.nowiki(name) ..\n"
    "        ' (build ' .. data._generated.from .. \").''\"\n"
)

EDITS = [(NOTES, NOTES_BLOCK, NOTES_NEW, "Data_Skill_Mastery_Notes.wiki"),
         (MODULE, MODULE_OLD, MODULE_NEW, "Module_SkillMastery.lua")]


def main() -> None:
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)

    def revision(title: str) -> dict[str, object]:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
        return next(iter(got["query"]["pages"].values()))["revisions"][0]

    if go:
        w.log_in(*upload.credentials(None, None))
    for title, old, new, local in EDITS:
        base = revision(title)
        live = w.read(title) or ""
        count = live.count(old)
        print(f"== {title}: rev {base['revid']} by {base['user']}, target found {count} time(s)")
        if count != 1:
            raise SystemExit(f"{title}: the text to replace occurs {count} times")
        text = live.replace(old, new, 1)
        sys.stdout.writelines(difflib.unified_diff(
            live.splitlines(True), text.splitlines(True), title, title + " (new)"))
        if not go:
            continue
        if revision(title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved since it was read")
        w.edit(title, text, SUMMARY)
        saved = w.read(title) or ""
        (ROOT / "wiki" / local).write_text(saved + ("" if saved.endswith("\n") else "\n"),
                                           encoding="utf-8", newline="\n")
        print(f"   saved; local copy synced ({len(saved):,} bytes)")
    print("dry run: nothing was sent" if not go else "done")


if __name__ == "__main__":
    main()
