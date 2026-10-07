"""Read-only: the Changes page for a sandbox pass, written to Changes.wiki.

    python .claude/scratch/W34/changes_page.py [Subject ...]

Without subjects, every declared one.

One table per page: each changed line, removed text red, its replacement green,
the lines around it grey. Modules are diffed against their live text; the
articles' planned calls are shown line by line; the data pages by key.
"""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import data_pages  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)
GREY, RED, GREEN = "#888", "#f8d7da", "#d4edda"


def cell(text: str, colour: str, grey: bool = False) -> str:
    shown = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("{", "&#123;")
    shown = shown.replace("}", "&#125;").replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;")
    style = f"color:{GREY}" if grey else f"background:{colour};color:#000"
    return f'| style="{style};font-family:monospace;white-space:pre-wrap" | {shown or "&nbsp;"}'


def table(title: str, rows: list[tuple[str, str]], note: str = "") -> list[str]:
    out = [f"== {title} ==", note, '{| class="wikitable" style="width:100%"', "! Line"]
    for kind, text in rows:
        out.append("|-")
        out.append(cell(text, RED if kind == "-" else GREEN, grey=kind == " "))
    out.append("|}")
    return out


def code_diff(live: str, draft: str) -> list[tuple[str, str]]:
    rows = []
    for group in difflib.SequenceMatcher(None, live.splitlines(), draft.splitlines()).get_grouped_opcodes(1):
        rows.append((" ", "…"))
        a, b = live.splitlines(), draft.splitlines()
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                rows += [(" ", line) for line in a[i1:i2]]
            else:
                rows += [("-", line) for line in a[i1:i2]]
                rows += [("+", line) for line in b[j1:j2]]
    return rows


wanted = [one for one in data_pages.declared() if not sys.argv[1:] or one.__name__ in sys.argv[1:]]
sandboxes = ", ".join(f"[[User:BigCoight/sandbox/{one.wiki_name()}]]" for one in wanted)
lines = [
    "Every change the declared tables make, page by page. Removed text is red, its replacement "
    f"green, the lines around it grey. The tables are drawn on {sandboxes} through "
    "[[Module:GameTable/sandbox]]; each renders byte for byte as the article's does today.",
    "",
]
for title, local in (("Module:GameTable", "wiki/Module_GameTable.lua"), ("Module:TableNotes", "wiki/Module_TableNotes.lua")):
    rev = w.revisions([title])[title]
    if rev.text.strip() == Path(local).read_text(encoding="utf-8").strip():
        continue
    rows = code_diff(rev.text, Path(local).read_text(encoding="utf-8"))
    changed = sum(1 for kind, _ in rows if kind != " ")
    lines += table(f"{title} (rev {rev.revid})", rows, f"{changed} lines changed; drafted at {title}/sandbox.")

source = Source.for_version(Version("1.22", Path("generated/sections")))
calls = json.load(open(HERE / "live.json", encoding="utf-8"))["invokes"]
for subject in wanted:
    page = subject(source, "1.22").page()
    live = json.loads(w.read(page.title))
    new = json.loads(page.text)
    added = [key for key in new if key not in live]
    kept = [key for key in live if key != "_generated"]
    lines += table(page.title, [("+", f'"_tables": {", ".join(new["_tables"])}')],
                   f"Added: {', '.join(added)}. Kept as they are, for the module that reads them now: {', '.join(kept)}.")
    rows = []
    for key, found in calls.items():
        module, function = key.split("|", 1)
        if module.replace(" ", "") != subject.wiki_name():
            continue
        for article, args in found:
            rows.append(("-", f"{article}: {{{{#invoke:{module}|{function}{args}}}}}"))
            rows.append(("+", f"{article}: {{{{#invoke:GameTable|table|{module}|{function}{args}}}}}"))
    lines += table(f"Articles calling Module:{subject.wiki_name()}", rows,
                   "Planned for after the review, each article built on its live text.")
(HERE / "Changes.wiki").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(len("\n".join(lines)), "bytes;", sum(1 for line in lines if line.startswith("== ")), "tables")
