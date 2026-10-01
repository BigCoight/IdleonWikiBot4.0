"""Move the boss articles onto the bot's boss templates, keeping every word the wiki wrote.

On a boss page these blocks are rebuilt and nothing else is touched:

    {{Boss ...}}                                   -> {{BossInfobox}}
    <tabber> of {{DropTable/...}} rows </tabber>   -> {{BossDropTable}}
    {{Sources/datarow|Item=<crystal>|...}}         -> removed: the crystal is a drop row now
    {{#invoke:Emperor_Bonuses_Table|generate_table}} -> {{EmperorShowdowns}}

On a world boss's page, the typed spawn table becomes {{BossSpawnTable|boss=<name>}}.

A page is refused, and left as it is, if the box holds a parameter this does not
know, if a typed drop row names nothing the game drops there (outside the rows
the maintainer agreed to drop), if anything but tab markup sits between the drop
rows, if a typed spawn row differs from the game's schedule, if the Cargo store
calls change by anything but the crystal lines, if any text outside the replaced
blocks changes, or if building the result a second time changes it.

    python .claude/scratch/boss_migrate.py            dry run: drafts and diffs under .claude/scratch/boss_drafts/
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys
from typing import Any

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.boss import boss_data  # noqa: E402
from idleonwikibot.core.wiki.subjects.enemy import enemy_rows  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

BOSSES = ["Amarok", "Efaunt", "Chizoar", "Massive Troll", "Kattlekruk", "Emperor"]
WORLD_BOSSES = ["Dilapidated Slush", "Mutated Mush", "Domeo Magmus", "Demented Spiritlord"]
SANDBOX = "User:BigCoight/sandbox/Boss/"
DRAFTS = pathlib.Path(".claude/scratch/boss_drafts")
#: The {{Boss}} parameters: every one is drawn from the data now.
KNOWN = {"1health", "2health", "3health", "1exp", "2exp", "3exp", "def1", "def2", "def3", "attacklist",
         "normaldamages", "chaoticdamages", "nightmaredamages", "3rdname", "nameoverride", "world", "area",
         "hascard", "prevenemy", "nextenemy", "category", "1order", "1effect", "1bonus"}
#: Typed rows the game contradicts, dropped by the maintainer's decision (decisions/bosses.md, Drops).
REMOVED = {
    ("Amarok", "{{DropTable/append|DropTable2|chance=2|source=Radiant Amarok}}"),
    ("Chizoar", "{{DropTable|Mystery Upgrade Stone I|0.03|1|source=Blighted Chizoar}}"),
}
#: The notes page the typed attack names are carried to.
NOTES_PAGE = pathlib.Path("wiki/Data_Boss_Notes.wiki")
#: Typed attack names with nothing in the game to name, and why.
NOT_CARRIED = {
    ("Efaunt", "Kick"): "the game ships seven damage values; the page typed an eighth, blank on Normal",
    ("Emperor", "NULL"): "a placeholder, not a name",
}
DROPS = re.compile(r"\{\{\s*(DropTable(?:/(?:head|coin|card|talent|append|recipe))?)\s*[|}\n]")
STORES = re.compile(r"\{\{\s*(Sources/datarow|ItemWrittenSourceStore|\w+Store|#cargo_store)", re.I)
#: A line between the typed drop rows that is only tab markup or a table's closing tag.
TAB_MARKUP = re.compile(r"(<tabber>|</tabber>|\|-\||[^=]*Difficulty=|</table>)*")
SHOWDOWNS = "{{#invoke:Emperor_Bonuses_Table|generate_table}}"


def closes_at(text: str, start: int) -> int:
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


def split(call: str) -> tuple[list[str], dict[str, str]]:
    """A call's positional and named parameters, split on the pipes at its own depth."""
    inner = call[2:-2]
    parts, depth, square, start, at = [], 0, 0, 0, 0
    while at < len(inner):
        two = inner[at:at + 2]
        if two in ("{{", "}}", "[[", "]]"):
            depth += {"{{": 1, "}}": -1}.get(two, 0)
            square += {"[[": 1, "]]": -1}.get(two, 0)
            at += 2
            continue
        if inner[at] == "|" and depth == 0 and square == 0:
            parts.append(inner[start:at])
            start = at + 1
        at += 1
    parts.append(inner[start:])
    positional, named = [], {}
    for part in parts[1:]:
        key, eq, value = part.partition("=")
        if eq and re.fullmatch(r"\s*[\w ]+\s*", key):
            named[key.strip().lower()] = value.strip()
        else:
            positional.append(part.strip())
    return positional, named


def calls(text: str, name: str) -> list[tuple[int, int]]:
    return [(m.start(), closes_at(text, m.start())) for m in re.finditer(r"\{\{\s*" + name + r"\s*[|}\n]", text)]


def row_key(template: str, positional: list[str], named: dict[str, str]) -> tuple[str, str] | None:
    first = positional[0] if positional else ""
    if template == "DropTable/head":
        return None
    if template == "DropTable/coin":
        return ("Coin", "Coin")
    if template == "DropTable/card":
        return ("Card", "")
    if template == "DropTable/recipe":
        return ("Recipe", positional[1] if len(positional) > 1 else "")
    if template == "DropTable/append":
        return ("SubTable", first)
    return ("Item", named.get("item") or first)


def game_keys(rows: list[dict[str, Any]]) -> set[tuple[str, str]]:
    out = set()
    for row in rows:
        for drop in row["drops"]:
            kind = drop["kind"]
            if kind == "Coin":
                out.add(("Coin", "Coin"))
            elif kind == "SubTable":
                out.add(("SubTable", drop["table"]))
            elif kind == "Card":
                out.add(("Card", ""))
                out.add(("Item", html.unescape(drop["name"])))
            else:
                out.add((kind, html.unescape(drop["name"])))
    return out


def box_report(named: dict[str, str], boss: dict[str, Any]) -> list[str]:
    """What the typed box said that the drawn box says differently, for the maintainer."""
    out = []
    comments = re.findall(r"<!--.*?-->", " ".join(named.values()), re.S)
    out += [f"comment in the box: {one}" for one in comments]
    if named.get("area") and named["area"] != boss["area"]:
        out.append(f"area: typed {named['area']!r}, the game's map {boss['area']!r}")
    if named.get("world") and named["world"].strip() != boss["world"]:
        out.append(f"world: typed {named['world'].strip()!r}, the game's {boss['world']!r}")
    return out


def build(title: str, text: str, boss: dict[str, Any] | None, rows: list[dict[str, Any]],
          spawn: dict[str, Any] | None, sandbox: bool = False) -> tuple[str, list[str], list[str]]:
    """The new text, what it changes that the maintainer should see, and any reason to refuse."""
    report: list[str] = []
    problems: list[str] = []
    edits: list[tuple[int, int, str]] = []
    removed_stores = 0
    if boss is not None:
        arg = f"|boss={boss['page']}" if sandbox else ""
        box = calls(text, "Boss")
        if not box and "{{BossInfobox" in text:
            return text, report, problems
        if len(box) != 1:
            return text, report, [f"{len(box)} {{{{Boss}}}} calls"]
        _, named = split(text[box[0][0]:box[0][1]])
        unknown = sorted(set(named) - KNOWN)
        if unknown:
            problems.append(f"the box holds parameters this does not know: {unknown}")
        report += box_report(named, boss)
        # The typed attack names are the wiki's: each is carried to Data:Boss Notes, word for word.
        carried_names = set(re.findall(r"\|name=([^}]*)\}\}", NOTES_PAGE.read_text(encoding="utf-8")))
        for name in (one.strip() for one in named.get("attacklist", "").split(",")):
            if not name:
                continue
            if name in carried_names:
                continue
            if (title, name) in NOT_CARRIED:
                report.append(f"attack name not carried: {name!r} ({NOT_CARRIED[(title, name)]})")
            else:
                problems.append(f"the attack name {name!r} is not on Data:Boss Notes")
        edits.append((box[0][0], box[0][1], "{{BossInfobox" + arg + "}}"))

        spans = [(m.group(1), m.start(), closes_at(text, m.start())) for m in DROPS.finditer(text)
                 if not box[0][0] <= m.start() < box[0][1]]
        if not spans:
            problems.append("no typed drop rows")
        else:
            opened = text.rfind("<tabber>", 0, spans[0][1])
            start = opened if opened >= 0 and "</tabber>" not in text[opened:spans[0][1]] else spans[0][1]
            closed = text.find("</tabber>", spans[-1][2])
            end = closed + len("</tabber>") if start == opened else text.find("</table>", spans[-1][2]) + len("</table>")
            wanted = game_keys(rows)
            for template, s, e in spans:
                positional, row_named = split(text[s:e])
                key = row_key(template, positional, row_named)
                if key is None or (key[0], html.unescape(key[1])) in wanted:
                    continue
                if (title, text[s:e]) in REMOVED:
                    report.append(f"dropped, the game does not give it: {text[s:e]}")
                else:
                    problems.append(f"a wiki-only drop row: {text[s:e]}")
            inside = text[start:end]
            for _, s, e in sorted(spans, key=lambda one: one[1], reverse=True):
                inside = inside[:s - start] + inside[e - start:]
            # The wiki's own words between the rows are carried, verbatim, under the new table.
            carried = [line.strip() for line in inside.splitlines()
                       if line.strip() and not TAB_MARKUP.fullmatch(line.strip())]
            report += [f"carried from between the drop rows to under the table: {one}" for one in carried]
            edits.append((start, end, "\n".join(["{{BossDropTable" + arg + "}}", *carried])))

        crystals = {html.unescape(drop["name"]) for row in rows for drop in row["drops"]
                    if drop.get("gate", {}).get("condition") == "per_kill" and drop.get("item", "").startswith("Crystal")}
        for s, e in calls(text, "Sources/datarow"):
            _, named_row = split(text[s:e])
            if named_row.get("item") in crystals and named_row.get("specialtext") == "Any Difficulty":
                # The line and its newline: the crystal is a drop row of every difficulty now.
                e = e + 1 if text[e:e + 1] == "\n" else e
                s = s - 1 if text[s - 1:s] == "\n" and e == len(text) else s
                edits.append((s, e, ""))
                removed_stores += 1
                report.append(f"removed, now a drop row once per kill: {text[s:e].strip()}")
        if SHOWDOWNS in text:
            at = text.index(SHOWDOWNS)
            edits.append((at, at + len(SHOWDOWNS), "{{EmperorShowdowns}}"))
            report.append("the showdown table: Module:Emperor_Bonuses_Table -> {{EmperorShowdowns}}")

    if spawn is not None:
        found = [m for m in re.finditer(r"<table class=\"wikitable\">.*?</table>", text, re.S)
                 if "Days per Spawn" in m.group(0)]
        if not found and "{{BossSpawnTable" in text:
            return text, report, problems
        if len(found) != 1:
            return text, report, [f"{len(found)} spawn tables"]
        typed = [(int(a), int(b)) for a, b in re.findall(r"<tr><td>(\d+)</td><td>(\d+)</td><td>[\d.]+</td></tr>",
                                                     found[0].group(0))]
        drawn = [(one["spawns"], one["days"]) for one in spawn["schedule"]]
        if typed != drawn:
            problems.append(f"the typed schedule {typed} is not the game's {drawn}")
        edits.append((found[0].start(), found[0].end(), "{{BossSpawnTable|boss=" + spawn["name"] + "}}"))

    edits.sort()
    for (_, e1, _), (s2, _, _) in zip(edits, edits[1:]):
        if s2 < e1:
            problems.append("replaced blocks overlap")
    new, kept, at = text, [], 0
    for start, end, _ in edits:
        kept.append(text[at:start])
        at = end
    kept.append(text[at:])
    for start, end, replacement in sorted(edits, reverse=True):
        new = new[:start] + replacement + new[end:]
    # Every character outside the replaced blocks, in order, and nothing else of the old text.
    position = 0
    for segment in kept:
        found_at = new.find(segment, position)
        if found_at < 0:
            problems.append("text outside the replaced blocks changed")
            break
        position = found_at + len(segment)
    if len(STORES.findall(new)) != len(STORES.findall(text)) - removed_stores:
        problems.append("the number of Cargo store calls changes by more than the crystal lines")
    if sandbox:
        new = re.sub(r"\[\[\s*Category:[^\]]*\]\]\n?", "", new)
        # W15's templates find the monster by the page's title, which a sandbox page is not.
        new = re.sub(r"\{\{(EnemyInfobox|EnemyDropTable)(?=[|}])", r"{{\1|enemy=" + title, new)
    return new, report, problems


def main() -> None:
    w = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections")))
    data = json.loads(boss_data(source, "1.22").text)
    enemies, _ = enemy_rows(source)
    by_id = {one["id"]: one for one in enemies}
    DRAFTS.mkdir(parents=True, exist_ok=True)
    summary = {}
    for title in BOSSES + WORLD_BOSSES:
        text = w.read(title)
        boss = next((one for one in data["bosses"] if one["page"] == title), None)
        spawn = next((one for one in data["worldBosses"] if one["name"] == title), None)
        rows = [by_id[one["id"]] for one in boss["difficulties"]] if boss else []
        new, report, problems = build(title, text, boss, rows, spawn)
        again, _, _ = build(title, new, boss, rows, spawn)
        if again != new:
            problems.append("building the result a second time changes it")
        sandbox, _, sandbox_problems = build(title, text, boss, rows, spawn, sandbox=True)
        name = re.sub(r"[^\w]+", "_", title)
        (DRAFTS / f"{name}.wiki").write_text(new, encoding="utf-8")
        (DRAFTS / f"{name}.sandbox.wiki").write_text(sandbox, encoding="utf-8")
        diff = "".join(difflib.unified_diff(text.splitlines(True), new.splitlines(True), title, title + " (new)"))
        (DRAFTS / f"{name}.diff").write_text(diff, encoding="utf-8")
        summary[title] = {"bytes": [len(text), len(new)], "report": report, "problems": problems + sandbox_problems}
        print(f"{'REFUSE' if problems else 'ok':6} {title}: {len(text)} -> {len(new)} bytes")
        for line in report + problems:
            print("       ", line)
    (DRAFTS / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
