"""Move the NPC articles onto the bot's NPC templates, keeping every note.

On each page three blocks are rebuilt and nothing else is touched:

    {{npc ...}}                          -> {{NPCInfobox}} and {{NPCNote|note=...}}
    {{Quest/head}} {{Quest ...}}... |}   -> {{NPCQuestTable}} and a {{QuestNote}} per noted quest
    {{dialogue/head}} {{dialogue/row}}... |} -> {{NPCDialogueTable}}

A page is refused, and left as it is, if any note's text is not in the result
verbatim, if a noted quest matches no quest in the data, if a removed span holds
a Cargo store call, or if building the result a second time changes it.

    python scratch/npc_migrate.py                 dry run; diffs under scratch/npc_diffs/
    python scratch/npc_migrate.py --go --limit 5  write the first five
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

SUMMARY = ("NPC page on the NPC templates: {{npc}}, {{Quest}} and {{dialogue/row}} become "
           "NPCInfobox, NPCQuestTable and NPCDialogueTable; notes kept as NPCNote and QuestNote")
DIFFS = pathlib.Path(".claude/scratch/npc_diffs")
#: Templates that store Cargo rows; a span holding one is never removed.
STORES = re.compile(r"\{\{\s*(Sources/datarow|ItemWrittenSourceStore|\w+Store|#cargo_store)", re.I)

w = Wiki(DEFAULT_API)


def closes_at(text: str, start: int) -> int:
    """The index just past the `}}` closing the call opening at `start`."""
    depth, at = 0, start
    while at < len(text) - 1:
        pair = text[at:at + 2]
        if pair == "{{":
            depth += 1
            at += 2
        elif pair == "}}":
            depth -= 1
            at += 2
            if depth == 0:
                return at
        else:
            at += 1
    raise ValueError(f"unclosed call at {start}")


def params(call: str) -> dict[str, str]:
    """A call's named parameters, split on the pipes at its own depth."""
    inner = call[2:-2]
    parts, depth, square, start = [], 0, 0, 0
    at = 0
    while at < len(inner):
        two = inner[at:at + 2]
        if two == "{{":
            depth += 1; at += 2; continue
        if two == "}}":
            depth -= 1; at += 2; continue
        if two == "[[":
            square += 1; at += 2; continue
        if two == "]]":
            square -= 1; at += 2; continue
        if inner[at] == "|" and depth == 0 and square == 0:
            parts.append(inner[start:at]); start = at + 1
        at += 1
    parts.append(inner[start:])
    out = {}
    for part in parts[1:]:
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip().lower()] = value.strip()
    return out


def calls(text: str, name: str) -> list[tuple[int, int]]:
    """Every `{{name ...}}` span, as (start, end)."""
    out = []
    for m in re.finditer(r"\{\{\s*" + name + r"\s*[|}\n]", text, re.I):
        out.append((m.start(), closes_at(text, m.start())))
    return out


def table_span(text: str, head: str, row: str) -> tuple[int, int] | None:
    """From `{{head}}` through its last row and the `|}` closing the table."""
    heads = calls(text, head)
    if not heads:
        return None
    start = heads[0][0]
    rows = [span for span in calls(text, row) if span[0] > start]
    end = rows[-1][1] if rows else heads[0][1]
    close = re.match(r"\s*\n?\|\}", text[end:])
    if close:
        end += close.end()
    return start, end


def build(title: str, text: str, npc: str, quests: dict[str, int]) -> tuple[str, list[str], list[str]]:
    """The new text, the notes it must carry, and any reason to refuse."""
    arg = f"|npc={npc}" if npc != title else ""
    notes, problems, edits = [], [], []

    box = calls(text, "npc")
    if len(box) != 1:
        return text, notes, [f"{len(box)} {{{{npc}}}} calls"]
    note = params(text[box[0][0]:box[0][1]]).get("notes", "")
    new_box = "{{NPCInfobox" + arg + "}}"
    if note:
        notes.append(note)
        new_box += "\n{{NPCNote" + arg + "|note=" + note + "}}"
    edits.append((box[0][0], box[0][1], new_box))

    quest_block = "{{NPCQuestTable" + arg + "}}"
    span = table_span(text, "Quest/head", "Quest")
    if span:
        for start, end in calls(text[span[0]:span[1]], "Quest"):
            row = params(text[span[0] + start:span[0] + end])
            quest_note = row.get("notes", "")
            if not quest_note:
                continue
            number = quests.get(html.unescape(row.get("name", "")).strip().lower())
            if number is None:
                problems.append(f"noted quest {row.get('name')!r} matches no quest in the data")
                continue
            notes.append(quest_note)
            quest_block += "\n{{QuestNote|" + str(number) + arg + "|note=" + quest_note + "}}"
        edits.append((span[0], span[1], quest_block))

    dialogue_block = "{{NPCDialogueTable" + arg + "}}"
    dspan = table_span(text, "[Dd]ialogue/head", "[Dd]ialogue/row")
    if dspan:
        edits.append((dspan[0], dspan[1], dialogue_block))

    # A replaced table span must hold nothing but its head, its rows and the
    # table's closing markup: anything else would be text lost with the span.
    for span, names in ((span, ("Quest/head", "Quest")), (dspan, ("[Dd]ialogue/head", "[Dd]ialogue/row"))):
        if not span:
            continue
        inside = text[span[0]:span[1]]
        for name in names:
            for start, end in sorted(calls(inside, name), reverse=True):
                inside = inside[:start] + inside[end:]
        if re.sub(r"[\s|}{\-]", "", inside):
            problems.append(f"text between the rows of a {names[0]} table: {inside.strip()[:60]!r}")
    edits.sort()
    for (_, e1, _), (s2, _, _) in zip(edits, edits[1:]):
        if s2 < e1:
            problems.append("replaced blocks overlap")
    new = text
    for start, end, replacement in sorted(edits, reverse=True):
        new = new[:start] + replacement + new[end:]
    # A page that had no quest or dialogue block gets the table after the box:
    # it draws nothing until the NPC has rows.
    anchor = new.index(new_box) + len(new_box)
    missing = [block for block, present in ((quest_block, span), (dialogue_block, dspan)) if not present]
    if missing:
        new = new[:anchor] + "\n" + "\n".join(missing) + new[anchor:]
    for one in notes:
        if one not in new:
            problems.append("a note is not in the result verbatim")
    if len(STORES.findall(new)) != len(STORES.findall(text)):
        problems.append("the number of Cargo store calls changes")
    return new, notes, problems


def main() -> None:
    go = "--go" in sys.argv
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    data = json.loads(w.read("Module:Quest/data.json"))["quests"]
    known = {html.unescape(r["name"]) for r in json.loads(w.read("Module:NPC/data.json"))["npcs"]}
    quests: dict[str, dict[str, int]] = {}
    for one in data:
        quests.setdefault(html.unescape(one["npc"]), {})[html.unescape(one["name"]).strip().lower()] = one["order"]

    titles, keep = [], ""
    while True:
        ask = {"action": "query", "format": "json", "list": "embeddedin", "eititle": "Template:Npc",
               "einamespace": "0", "eilimit": "500"}
        if keep:
            ask["eicontinue"] = keep
        got = w._call(ask)
        titles += [o["title"] for o in got["query"]["embeddedin"]]
        keep = got.get("continue", {}).get("eicontinue", "")
        if not keep:
            break
    titles.sort()
    if only:
        titles = [t for t in titles if t == only]

    DIFFS.mkdir(exist_ok=True)
    if go:
        username, password = upload.credentials(None, None)
        w.log_in(username, password)
    counts = {"ready": 0, "refused": 0, "no NPC in the data": 0, "written": 0}
    notes_total = 0
    for title in titles:
        npc = re.sub(r"\s*\(NPC\)$", "", title)
        if npc not in known:
            counts["no NPC in the data"] += 1
            print(f"  skip   {title}: no NPC of that name in the data")
            continue
        text = w.read(title)
        new, notes, problems = build(title, text, npc, quests.get(npc, {}))
        again, _, _ = build(title, new, npc, quests.get(npc, {})) if not problems else (new, [], [])
        if again != new and not problems:
            problems.append("building the result a second time changes it")
        if problems:
            counts["refused"] += 1
            print(f"  REFUSE {title}: {'; '.join(problems)}")
            continue
        counts["ready"] += 1
        notes_total += len(notes)
        diff = "\n".join(difflib.unified_diff(text.splitlines(), new.splitlines(), "before", "after", lineterm="", n=1))
        (DIFFS / (re.sub(r"[^\w]+", "_", title) + ".diff")).write_text(diff, encoding="utf-8")
        if go and (limit is None or counts["written"] < limit):
            base = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                            "rvprop": "ids|content", "rvslots": "main", "rvlimit": "1"})
            page = next(iter(base["query"]["pages"].values()))["revisions"][0]
            if page["slots"]["main"]["*"] != text:
                print(f"  REFUSE {title}: it changed while being built")
                continue
            try:
                w.edit(title, new, SUMMARY)
            except WikiError as error:
                print(f"  FAILED {title}: {error}")
                continue
            counts["written"] += 1
            print(f"  wrote  {title}  ({len(notes)} note(s))")
            time.sleep(0.3)
    print(f"\n{counts} | notes carried: {notes_total}")


main()
