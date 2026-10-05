"""The whole rollout: 32 pages, the notes pages, and the Changes page in the sandbox.

Without --go it writes the plan to full_plan.json and prints counts; with --go
it saves only the sandbox Changes page. Nothing outside the sandbox is written.
"""
import difflib, json, pathlib, re, sys
from collections import defaultdict

here = pathlib.Path(__file__).parent
plan = json.loads((here / "plan.json").read_text(encoding="utf-8"))
drop = json.loads((here / "drop_plan.json").read_text(encoding="utf-8"))
live = json.loads((here / "live.json").read_text(encoding="utf-8"))["texts"]

pages = {t: v["new"] for t, v in plan["pages"].items()}
pages["Drop Rate"] = drop["new"]
notes = {k: list(v) for k, v in plan["notes"].items() if k != "Data:Drop Rate Notes"}
notes["Data:Drop Rate Notes"] = drop["notes"]

BOX = """{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained.
| content = What the bonus lists need that the game does not state. [[Module:Bonuses]] reads this page's text: saving it updates every list that draws the row.
}}

One <code>{{tl|TableNote}}</code> per line, inside the table below: the list's title, the bonus's name, and the cells to set (<code>name</code>, <code>system</code>, <code>text</code>, <code>note</code>). A note naming a bonus the list does not have adds it to the list. See [[Template:BonusModifiers]].

{| class="wikitable"
! List !! Row !! Note
"""

def new_notes_page(lines):
    return BOX + "\n".join(lines) + "\n|}\n"

notes_texts, notes_old = {}, {}
for title, lines in notes.items():
    if title == "Data:Coral Reef Notes":
        old = live_coral = None
        continue
    notes_texts[title] = new_notes_page(lines)
    notes_old[title] = ""

ROW = {"-": 'style="background-color:rgba(220,40,40,0.22)"',
       "+": 'style="background-color:rgba(40,170,60,0.22)"', " ": 'style="opacity:0.6"'}

def nowiki(line):
    return "<code><nowiki>" + line.replace("</nowiki>", "&lt;/nowiki>") + "</nowiki></code>" if line else ""

def diff_table(title, old, new):
    out = [f"=== [[{title}]] ===", '{| class="wikitable" style="width:100%"', "! Line !! Text"]
    a, b = old.replace("\r\n", "\n").split("\n"), new.replace("\r\n", "\n").split("\n")
    for group in difflib.SequenceMatcher(None, a, b, autojunk=False).get_grouped_opcodes(1):
        out.append('|-\n| colspan="2" style="opacity:0.6" | …')
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                out += [f"|- {ROW[' ']}\n| {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
                continue
            out += [f"|- {ROW['-']}\n| − {i1 + k + 1} || {nowiki(a[i1 + k])}" for k in range(i2 - i1)]
            out += [f"|- {ROW['+']}\n| + {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
    out.append("|}")
    return "\n".join(out)

if __name__ == "__main__":
    calls = sum(t.count("{{BonusModifiers") for t in pages.values())
    print("pages", len(pages), "lists", calls, "notes", {k: len(v) for k, v in notes.items()})
    (here / "full_plan.json").write_text(json.dumps({"pages": pages, "notes": notes, "notes_texts": notes_texts},
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
