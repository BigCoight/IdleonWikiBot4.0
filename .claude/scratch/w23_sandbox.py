"""W23: the data notice, drawn in the sandbox.

    python .claude/scratch/w23_sandbox.py        dry run: the plan and the drafts under scratch/w23_sandbox/
    python .claude/scratch/w23_sandbox.py --go   create them

Creates, under User:BigCoight/sandbox/W23/, a draft TableNotes (full and
compact), drafts of NPCInfobox and its Box that end in the compact notice, and
two sample pages (Bosses, Scripticus) built from the live text. A title that
exists is refused, never overwritten. Nothing outside the sandbox is touched.
"""
from __future__ import annotations

import pathlib
import re
import sys

go = "--go" in sys.argv
redo = "--redo" in sys.argv
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

BOX = "User:BigCoight/sandbox/W23/"
HERE = pathlib.Path(".claude/scratch/w23_sandbox")
w = Wiki(DEFAULT_API)

notes = (HERE / "TableNotes.wiki").read_text(encoding="utf-8").replace("{{tl|", "{{tl|")
compact = BOX + "TableNotes"

def once(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old
    return text.replace(old, new)

npc = pathlib.Path("wiki/Template_NPCInfobox.wiki").read_text(encoding="utf-8")
npc = once(npc, "|template=NPCInfobox/Box", f"|template={BOX}NPCInfobox/Box")
box = pathlib.Path("wiki/Template_NPCInfobox_Box.wiki").read_text(encoding="utf-8")
row = "\t<data>\n\t\t<default>{{" + compact + "|form=compact|note=NPCNote}}</default>\n\t</data>\n"
box = once(box, "</infobox>{{#seo:", row + "</infobox>{{#seo:")

def sample(title: str, edit) -> str:
    live = w.read(title)
    assert live, title
    text = re.sub(r"\[\[\s*Category:[^\]]*\]\]\n?", "", edit(live))
    (HERE / (re.sub(r"\W+", "_", title) + ".wiki")).write_text(text, encoding="utf-8")
    return text

bosses = sample("Bosses", lambda t: "{{" + compact + "|Boss}}\n" + t)
scrip = sample("Scripticus", lambda t: once(t, "{{NPCInfobox}}", "{{" + BOX + "NPCInfobox|npc=Scripticus}}"))

plan = [
    (BOX + "TableNotes", notes),
    (BOX + "NPCInfobox", npc),
    (BOX + "NPCInfobox/Box", box),
    (BOX + "Bosses", bosses),
    (BOX + "Scripticus", scrip),
]
for title, text in plan:
    (HERE / ("page_" + re.sub(r"\W+", "_", title) + ".txt")).write_text(text, encoding="utf-8")
    print(f"  {len(text):6,} bytes  {title}  exists={w.read(title) is not None}")
if not go:
    raise SystemExit("dry run; pass --go to create them")
username, password = upload.credentials(None, None)
w.log_in(username, password)
for title, text in plan:
    if w.read(title) is not None and not (redo and title.startswith(BOX)):
        raise SystemExit(f"{title} exists; refused")
    w.edit(title, text, "W23: the data notice, drafted in the sandbox")
    print("  wrote", title)
