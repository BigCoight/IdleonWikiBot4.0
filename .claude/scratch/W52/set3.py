"""Page set 3: CavernsNote, SkillMasteryNote and SailingNote calls become TableNote calls.

    python .claude/scratch/W52/set3.py [--go]

Each subject's notes page has its calls renamed and its module reads ``TableNote``; nothing else
changes. Dry: the diffs, a check that every renamed call parses to the same arguments, and each
reading article's render saved. --go saves the notes page, then the module, each on its read
revision, and compares every article's render with the saved one.
"""

from __future__ import annotations

import argparse
import difflib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.notes import note_calls  # noqa: E402
from render_diff import lines  # noqa: E402
from set1 import revid  # noqa: E402

#: Subject: (notes page, old template, module, the module's replacements).
SETS = {
    "Caverns": ("Data:Caverns Notes", "CavernsNote", "Module:Caverns", [
        ("local NOTE_TEMPLATE = 'CavernsNote'", "local NOTE_TEMPLATE = 'TableNote'", 1),
        ("--   CavernsNote|", "--   TableNote|", 4),
        ("one CavernsNote call per note", "one TableNote call per note", 1),
    ]),
    "SkillMastery": ("Data:Skill Mastery Notes", "SkillMasteryNote", "Module:SkillMastery", [
        ("local NOTE_TEMPLATE = 'SkillMasteryNote'", "local NOTE_TEMPLATE = 'TableNote'", 1),
        ("one SkillMasteryNote call", "one TableNote call", 1),
    ]),
    "Sailing": ("Data:Sailing Notes", "SailingNote", "Module:SailingShips", [
        ("template = 'SailingNote'", "template = 'TableNote'", 5),
    ]),
}
SUMMARY_NOTES = "Notes written as TableNote calls, the form every table's notes take"
SUMMARY_MODULE = "Notes read as TableNote calls"
SAVED = HERE / "set3_before.json"


def rename(text: str, old: str) -> str:
    return re.sub(r"\{\{\s*" + old + r"\s*\|", "{{TableNote|", text).replace("{{tl|" + old + "}}", "{{tl|TableNote}}") \
        .replace("[[Template:" + old + "]]", "[[Template:TableNote]]")


def render(wiki: Wiki, page: str) -> list[str]:
    got = wiki._call({"action": "parse", "format": "json", "page": page, "prop": "text"})["parse"]["text"]["*"]
    return lines(str(got))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    drafts, articles = {}, {}
    for subject, (page, old, module, swaps) in SETS.items():
        nbase, mbase = revid(wiki, page), revid(wiki, module)
        ntext, mtext = wiki.read(page) or "", wiki.read(module) or ""
        nnew = rename(ntext, old)
        mnew = mtext
        for a, b, count in swaps:
            assert mnew.count(a) == count, (module, a, mnew.count(a))
            mnew = mnew.replace(a, b)
        before = [(c.args, c.named) for c in note_calls(ntext, old)[0]]
        after = [(c.args, c.named) for c in note_calls(nnew, "TableNote")[0]]
        tablenotes = [(c.args, c.named) for c in note_calls(ntext, "TableNote")[0]]
        assert after == tablenotes + before or sorted(map(repr, after)) == sorted(map(repr, tablenotes + before)), subject
        assert not re.search(r"\{\{\s*" + old + r"\s*\|", nnew)
        print(f"== {subject}: {page} (rev {nbase['revid']}, last {nbase['user']}) {len(before)} calls renamed, "
              f"same arguments; {module} (rev {mbase['revid']}, last {mbase['user']})")
        for line in difflib.unified_diff(ntext.splitlines(), nnew.splitlines(), lineterm="", n=0):
            if line[:1] in "+-" and not line.startswith(("+++", "---")):
                print("   " + line[:170])
        for line in difflib.unified_diff(mtext.splitlines(), mnew.splitlines(), lineterm="", n=0):
            if line[:1] in "+-" and not line.startswith(("+++", "---")):
                print("   " + line[:170])
        drafts[subject] = (page, nbase, nnew, module, mbase, mnew)
        articles[subject] = [one for one in {*wiki.embedded_in(page), *wiki.embedded_in(module)} if ":" not in one]
    if not args.go:
        SAVED.write_text(json.dumps({s: {a: render(wiki, a) for a in arts} for s, arts in articles.items()},
                                    ensure_ascii=False), encoding="utf-8")
        print({s: len(a) for s, a in articles.items()}, "articles' renders saved")
        return 0
    saved = json.loads(SAVED.read_text(encoding="utf-8"))
    wiki.log_in(*upload.credentials(None, None))
    for subject, (page, nbase, nnew, module, mbase, mnew) in drafts.items():
        for title, base, text, summary in ((page, nbase, nnew, SUMMARY_NOTES), (module, mbase, mnew, SUMMARY_MODULE)):
            if revid(wiki, title)["revid"] != base["revid"]:
                raise SystemExit(f"{title} moved")
            wiki.edit(title, text, summary)
            print(f"saved {title}")
        wiki._call({"action": "purge", "format": "json", "titles": "|".join(articles[subject])}, post=True)
        for article in articles[subject]:
            now = render(wiki, article)
            diff = [line for line in difflib.ndiff(saved[subject].get(article, []), now) if line[:1] in "-+"]
            print(f"   {article}: {len(diff)} lines differ from before")
            for line in diff[:6]:
                print("      " + line[:150])
    return 0


if __name__ == "__main__":
    sys.exit(main())
