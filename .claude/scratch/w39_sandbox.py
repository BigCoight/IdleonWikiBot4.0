"""Trap Data drawn on the sandbox, and the change list.

    python .claude/scratch/w39_sandbox.py          dry run: the plan and sizes, nothing sent
    python .claude/scratch/w39_sandbox.py --go     write the draft module and the sandbox pages

`Module:Trapping/sandbox` holds the draft `wiki/Module_Trapping.lua`: created if free, updated
if the bot's account made it, refused otherwise. Pages written under
`User:BigCoight/sandbox/Trap Data/`: `Cardboard Traps` (one box), `Meaty Traps` (six),
`Forbidden Traps` (seven, a trap that adds none), `Trapping` (the article's table), and
`Changes` (every changed line of every live page: removed red, added green).
"""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from w39_render import HAND_PAGES, converted, scan  # noqa: E402

BOX = "User:BigCoight/sandbox/Trap Data/"
SUMMARY = "Trap Data drawn from the trap box tiers (sandbox)"
DRAFT_TITLE = "Module:Trapping/sandbox"
LIVE_MODULE = "Module:Trapping"
LUA = pathlib.Path("wiki/Module_Trapping.lua").read_text(encoding="utf-8")

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict | None:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else None


live = {t: w.read(t) or "" for t in [LIVE_MODULE, *HAND_PAGES]}
revisions = {t: revision(t) for t in live}

pages = {
    BOX + "Cardboard Traps": "{{#invoke:Trapping/sandbox|item|item=TrapBoxSet1}}\n",
    BOX + "Meaty Traps": "{{#invoke:Trapping/sandbox|item|item=TrapBoxSet6}}\n",
    BOX + "Forbidden Traps": "{{#invoke:Trapping/sandbox|item|item=TrapBoxSet8}}\n",
    BOX + "Trapping": "===Trap Box Efficiency===\n{{#invoke:Trapping/sandbox|boxes}}\n",
}


def nowiki(text: str) -> str:
    return text.replace("</nowiki>", "&lt;/nowiki&gt;")


def change_block(title: str, old: str, new: str) -> str:
    lines = list(difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=0))
    removed = [line[1:] for line in lines if line.startswith("-") and not line.startswith("---")]
    added = [line[1:] for line in lines if line.startswith("+") and not line.startswith("+++")]
    out = [f"== [[{title}]] ==", f"{len(removed)} lines removed, {len(added)} added "
           f"(revision {revisions[title]['revid']}, last edited by {revisions[title]['user']})."]
    box = 'style="font-family:monospace;white-space:pre-wrap;padding:0 4px;background:%s;"'
    if removed:
        out.append(f'<div {box % "#ffd7d7"}><nowiki>' + nowiki("\n".join(removed)) + "</nowiki></div>")
    if added:
        out.append(f'<div {box % "#d7ffd7"}><nowiki>' + nowiki("\n".join(added)) + "</nowiki></div>")
    return "\n".join(out)


changes = ["Every change the Trap Data work would make to the live wiki. Red is removed, green is added. "
           "The Trapping article itself is unchanged: its <code>{{#invoke:Trapping|boxes}}</code> "
           "draws the new table.\n"]
changes.append(change_block(LIVE_MODULE, live[LIVE_MODULE], LUA))
for title in HAND_PAGES:
    changes.append(change_block(title, live[title], converted(title, live[title])))
pages[BOX + "Changes"] = "\n\n".join(changes) + "\n"

if __name__ == "__main__":
    draft_now = revision(DRAFT_TITLE)
    print("live:", {t: (len(text), revisions[t]["revid"], revisions[t]["user"]) for t, text in live.items()})
    print(f"  {DRAFT_TITLE}: {'exists, ' + str(draft_now) if draft_now else 'free'}; local file {len(LUA)} bytes")
    for title, text in pages.items():
        print(f"  {len(text):9,} bytes  {title}  ({'exists' if revision(title) else 'new'})")
    if not go:
        print("\nnothing was sent. Pass --go to send it.")
        raise SystemExit(0)

    w.log_in(*upload.credentials(None, None))
    if draft_now is not None and draft_now["user"] != "BigCoight":
        raise SystemExit(f"{DRAFT_TITLE} was edited by {draft_now['user']}: nothing was sent")
    w.edit(DRAFT_TITLE, LUA, "Trap box tiers drawn as a sortable table (draft)")
    print("  wrote", DRAFT_TITLE)
    for title, text in pages.items():
        w.edit(title, text, SUMMARY)
        print("  wrote", title)
    for title in pages:
        html = w.rendered(title)
        rows = sum(t.count("<tr") - 1 for t in re.findall(r'<table class="wikitable sortable gt-table.*?</table>', html, re.S))
        print(f"  {title}: {len(html):,} bytes, tier rows {rows}, {scan(html)}")
