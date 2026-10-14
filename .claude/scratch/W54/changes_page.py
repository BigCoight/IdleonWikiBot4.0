"""The Changes page: every changed line of every page this set edits, removed red and added green.

    python .claude/scratch/W54/changes_page.py [--go]

Reads drafts/*.draft and drafts/*.notes.draft beside their .live copies, and data_diff.json.
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "User:BigCoight/sandbox/Notes Sweep/Changes"
RED, GREEN, GREY = "#fbe3e4", "#e3f6e3", "#f4f4f4"


def cell(line: str, colour: str) -> str:
    return f'|-\n| style="background:{colour};font-family:monospace;white-space:pre-wrap" | <nowiki>{html.escape(line)}</nowiki>'


def table(live: str, draft: str) -> str:
    rows = []
    for group in difflib.SequenceMatcher(None, live.splitlines(), draft.splitlines()).get_grouped_opcodes(1):
        rows.append(cell("…", GREY))
        a, b = live.splitlines(), draft.splitlines()
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                rows += [cell(one, GREY) for one in a[i1:i2]]
            else:
                rows += [cell("− " + one, RED) for one in a[i1:i2]] + [cell("+ " + one, GREEN) for one in b[j1:j2]]
    return '{| class="wikitable" style="width:100%"\n' + "\n".join(rows) + "\n|}"


def title_of(stem: str) -> str:
    known = {"Template_NPCInfobox_Box": "Template:NPCInfobox/Box"}
    if stem in known:
        return known[stem]
    return stem.replace("_", ":", 1) if stem.split("_", 1)[0] in ("Module", "Data", "Template") else stem


parser = argparse.ArgumentParser()
parser.add_argument("--go", action="store_true")
args = parser.parse_args()
drafts = HERE / "drafts"
out = ["Every page the notes sweep changes on the wiki: removed lines red, added green, context grey. "
       "The review pages beside this one draw the draft modules: [[Special:PrefixIndex/User:BigCoight/sandbox/Notes Sweep/]].",
       "== Data pages ==", "Each is the bot's data page for the subject, regenerated from the game; the fields that change:"]
for page, one in json.loads((HERE / "data_diff.json").read_text(encoding="utf-8")).items():
    sample = "; ".join(f"<code>{html.escape(path.lstrip('.'))}</code>: {html.escape(old)} → {html.escape(new)}"
                       for path, old, new in one["sample"][:4])
    out.append(f"* '''{page}''': {one['changes']} values. {sample}")
out.append("== Modules and templates ==")
for draft in sorted(drafts.glob("*.draft")):
    if draft.name.endswith(".notes.draft"):
        continue
    live = draft.with_suffix(".live").read_text(encoding="utf-8")
    out += [f"=== {title_of(draft.stem)} ===", table(live, draft.read_text(encoding="utf-8"))]
out.append("== Notes pages and articles ==")
for draft in sorted(drafts.glob("*.notes.draft")):
    stem = draft.name[: -len(".notes.draft")]
    live = (drafts / f"{stem}.notes.live").read_text(encoding="utf-8")
    out += [f"=== {title_of(stem)} ===", table(live, draft.read_text(encoding="utf-8"))]
text = "\n".join(out) + "\n"
print(f"{TITLE}: {len(text):,} bytes, {text.count('=== ')} pages")
if args.go:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    wiki.edit(TITLE, text, "Sandbox: the notes sweep's changes, line by line")
    print("saved")
