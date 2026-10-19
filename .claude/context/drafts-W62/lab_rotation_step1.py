"""Step 1: create the Lab Rotation data page, its sandbox module, Module:Pacific Time and
Module:Update Schedule, and the sandbox pages that call them.

    python lab_rotation_step1.py <data.json> <old_weeks.txt> <new_weeks.txt> [--go]

Creates only pages that do not exist (the two sandbox pages are the bot account's
own and are rewritten). Dry by default: prints each page's size and the change
list's size. Run from the worktree with the main checkout's interpreter.
"""

from __future__ import annotations

import difflib
import html
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
SANDBOX = "User:BigCoight/sandbox/Lab Rotation"
MODULE, TEMPLATE = "Module:Lab Rotation", "Template:Lab Rotation"
NEW_TEMPLATE_CALLS = (
    "<includeonly>{{#invoke:Lab Rotation|table|weeks=2|from=0}}</includeonly>"
    "<noinclude>{{#invoke:Lab Rotation|table|weeks=101|from=-1}}\n</noinclude>"
)
RED, GREEN, GREY = "background:#fdd", "background:#dfd", "color:#777"


def new_template(live: str) -> str:
    """The template's editors' sentence kept, its 412 calls replaced by one per view."""
    start = live.index("<includeonly>")
    return live[:start] + NEW_TEMPLATE_CALLS


def cell(text: str) -> str:
    return "<code>" + html.escape(text).replace("|", "&#124;").replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def line_table(title: str, old: str, new: str) -> str:
    """Every changed line, red then green, with one grey line of context."""
    out = [f"== {title} ==", '{| class="wikitable" style="width:100%"']
    for group in difflib.SequenceMatcher(None, old.splitlines(), new.splitlines()).get_grouped_opcodes(1):
        for tag, a0, a1, b0, b1 in group:
            if tag == "equal":
                for line in old.splitlines()[a0:a1]:
                    out += [f'|- style="{GREY}"', "| " + cell(line)]
                continue
            for line in old.splitlines()[a0:a1]:
                out += [f'|- style="{RED}"', "| " + cell(line)]
            for line in new.splitlines()[b0:b1]:
                out += [f'|- style="{GREEN}"', "| " + cell(line)]
        out += ["|-", "| …"]
    return "\n".join(out + ["|}"])


def week_table(old: list[str], new: list[str]) -> str:
    """The weeks whose shown chips or jewel change: the live module's against the game's rule."""
    out = ["== Weeks that change (of the next 101) ==", '{| class="wikitable"', "! Week !! Chip 1 !! Chip 2 !! Jewel"]
    for before, after in zip(old, new, strict=True):
        if before == after:
            continue
        b, a = before.split("|"), after.split("|")
        out.append("|-")
        out.append(f"| {b[0]} || " + " || ".join(
            f'<span style="{RED}">{x}</span><br><span style="{GREEN}">{y}</span>' if x != y else x
            for x, y in zip(b[1:], a[1:], strict=True)))
    return "\n".join(out + ["|}"])


def main(data: str, old_weeks: str, new_weeks: str, go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    module_live, template_live = wiki.read(MODULE), wiki.read(TEMPLATE)
    draft = (HERE / "Module_Lab_Rotation.lua").read_text(encoding="utf-8")
    calls = (
        "== Laboratory: the template on the article (this week and next) ==\n"
        "{{#invoke:Lab Rotation/sandbox|table|weeks=2|from=0}}\n"
        "== Template:Lab Rotation's own page (last week and 100 more) ==\n"
        "{{#invoke:Lab Rotation/sandbox|table|weeks=101|from=-1}}\n"
        "== Main Page box ==\n{{#invoke:Lab Rotation/sandbox|display}}\n"
        "== Next time sold ==\n"
        "* North Winds Jewel: {{#invoke:Lab Rotation/sandbox|when|North Winds Jewel}}\n"
        "* Poker Chip: {{#invoke:Lab Rotation/sandbox|when|Poker Chip}}\n"
        "* Grounded Nanochip: {{#invoke:Lab Rotation/sandbox|when|Grounded Nanochip}}\n"
    )
    changes = "\n\n".join([
        "Red is removed, green added, grey context. The module's draft is "
        "[[Module:Lab Rotation/sandbox]]; its output is on [[" + SANDBOX + "]].",
        week_table(Path(old_weeks).read_text(encoding="utf-8").splitlines(),
                   Path(new_weeks).read_text(encoding="utf-8").splitlines()),
        line_table(TEMPLATE, template_live, new_template(template_live)),
        line_table(MODULE, module_live, draft),
    ])
    pages = [
        ("Module:Pacific Time", (HERE / "Module_Pacific_Time.lua").read_text(encoding="utf-8"), True,
         "Pacific time as the game's day turns, for pages that show dates"),
        ("Module:Lab Rotation/data.json", Path(data).read_text(encoding="utf-8"), True,
         "Lab Rotation: the chips, the jewels and the weekly roll, drawn from the game"),
        ("Module:Lab Rotation/sandbox", draft, True, "Lab Rotation: draft reading the game's roll"),
        ("Module:Update Schedule", (HERE / "Module_Update_Schedule.lua").read_text(encoding="utf-8"), True,
         "Update Schedule: how often a page's server readings are taken, the newest and the next"),
        (SANDBOX, calls, False, "Lab Rotation draft"),
        (SANDBOX + "/Changes", changes, False, "Lab Rotation draft: what changes"),
    ]
    for title, text, create_only, _summary in pages:
        print(f"{title}: {len(text.encode())} bytes{' (create only)' if create_only else ''}")
    if not go:
        (HERE / "Changes.wiki").write_text(changes, encoding="utf-8")
        print("dry run; the change list is in Changes.wiki")
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, text, create_only, summary in pages:
        if create_only and wiki.read(title):
            raise SystemExit(f"{title} exists")
        wiki.edit(title, text, summary)
        print("saved", title)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--go" in sys.argv)
