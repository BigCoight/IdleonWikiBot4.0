"""The Caverns tables read from the game's tables, and the calls that replace them.

A table whose article carries text the game does not hold -- a column only the
wiki writes, a note under a cell -- is replaced by a call built from the live
article table, so that text is carried into the call's arguments word for
word. `SUBJECT` maps each subpage to its tables: (locator, call or builder).
A locator is the table's caption line, or ``after:<heading>`` for a table
with no caption, found as the first table after that heading.
"""

from __future__ import annotations

import difflib
import re
from collections.abc import Callable

HUB = "The Caverns"

Builder = Callable[[str], str]

#: The game's strum effects, as a page shows them with X for the number.
HARP_STRUMS = [
    "Creates X of the note you're tuned to!",
    "Has a X% chance of finding an opal!",
    "Doesn't do anything... but its LV bonus is freakin' epic!",
    "Creates X of the tune, and notes next to the tune!",
    "Gives X EXP to all string types!",
    "Creates X of every note you know!",
]


def rows_of(table: str) -> list[list[str]]:
    """An article table's body rows, as lists of cell text (header and caption dropped)."""
    body = table.split("\n", 1)[1] if "\n" in table else ""
    out = []
    for block in re.split(r"\n\|-[^\n]*", "\n" + body):
        spans = [line for line in block.split("\n") if line.startswith("!") and "colspan" in line]
        if spans:
            # `!colspan="3"|text`: the attributes end at the first pipe, and
            # the text may hold links with pipes of their own.
            out.append([re.sub(r"^!\s*[^|\[]*\|", "", spans[0]).strip()])
            continue
        lines = [line for line in block.split("\n") if line.strip() and not line.startswith(("|+", "!", "|}"))]
        if not lines:
            continue
        cells: list[str] = []
        for line in lines:
            if line.startswith("|"):
                # A line opening with `||` starts one cell, as MediaWiki reads it.
                start = 2 if line.startswith("||") else 1
                cells.extend(part.strip() for part in line[start:].split("||"))
            elif cells:
                cells[-1] += "\n" + line
        out.append([re.sub(r"^\s*rowspan\s*=\s*\"?\d+\"?\s*\|", "", c) for c in cells])
    return out


def _escape(text: str) -> str:
    """Cell text as one argument of a call: a pipe or a table's `|}` would end it."""
    return text.replace("|", "{{!}}").replace("\n", " ")


def _call(function: str, args: dict[str, str]) -> str:
    return "{{#invoke:Caverns|" + function + "".join(f"|{k}={v}" for k, v in args.items()) + "}}"


def schematics(table: str) -> str:
    """Notes are the bold lines the article adds under a bonus ("Capped at 14")."""
    args = {"caption": "All Schematics"}
    for row in rows_of(table):
        joined = "||".join(row)
        m = re.search(r"Schematic(\d+)\.png", joined)
        note = re.search(r"<br\s*/?>\s*('''.*?''')\s*$", row[-1]) if m else None
        if m and note:
            args[f"note{int(m[1]) + 1}"] = _escape(note[1])
    return _call("schematics", args)


def idleon_majiks(table: str) -> str:
    """Pocket Divinity's two lines on the King Doot pet are the wiki's."""
    rows = rows_of(table)
    lines = [rows[0][1], rows[1][0]] if len(rows) > 1 else []
    return _call("majiks", {"group": "2", "note1": _escape("<br>".join(lines))})


def studies(table: str) -> str:
    """The note under a study's bonus, after `<br>` ("caps at 32%")."""
    args = {"caption": "Bolaia Bonuses"}
    for k, row in enumerate(rows_of(table), 1):
        if len(row) > 1 and "<br>" in row[1]:
            args[f"note{k}"] = _escape(row[1].split("<br>", 1)[1])
    return _call("studies", args)


def rewards(monument: int, caption: str) -> Builder:
    """Buff Type and Can Appear At are the wiki's: carried per row."""
    def build(table: str) -> str:
        args = {"monument": str(monument), "caption": caption, "extra": "Buff Type@2,Can Appear At@3"}
        for k, row in enumerate(rows_of(table), 1):
            if len(row) >= 3:
                args[f"Buff Type:{k}"] = _escape(row[1])
                args[f"Can Appear At:{k}"] = _escape(row[2])
        return _call("monumentRewards", args)
    return build


def lamp(table: str) -> str:
    """Buff and Notes are the wiki's; the first and third wishes' costs are its formulas."""
    args = {"caption": "Wishes", "extra": "Buff@4,Notes@6"}
    for k, row in enumerate(rows_of(table), 1):
        if len(row) >= 4:
            args[f"Buff:{k}"] = _escape(row[3])
        if len(row) >= 6:
            args[f"Notes:{k}"] = _escape(row[5])
        if k in (1, 3) and len(row) >= 5:
            args[f"cost{k}"] = _escape(row[4])
    return _call("lampWishes", args)


def collectibles(table: str) -> str:
    """The Page column, the pictures and the divider row are the wiki's, by name."""
    args = {"caption": "Collectibles"}
    divider = ""
    for row in rows_of(table):
        if len(row) == 1:
            divider = _escape(row[0])
            continue
        name = re.sub(r"\[\[File:[^\]]*\]\]", "", row[0]).strip()
        if divider:
            args[f"before:{name}"], divider = divider, ""
        if len(row) >= 3:
            args[f"page:{name}"] = _escape(row[2])
        picture = re.search(r"\[\[File:([^|\]]+?)\.png", row[0])
        if picture:
            args[f"image:{name}"] = picture[1]
    return _call("collectibles", args)


def bravery_foes(table: str) -> str:
    """A foe the game's list does not name keeps the article's name."""
    args = {"part": "foes", "caption": "Bravery Monument Enemy Dialogue"}
    for k, row in enumerate(rows_of(table), 1):
        args[f"foe{k}"] = _escape(row[0])
    return _call("braveryLines", args)


def harp_strings(game: list[str]) -> Builder:
    """The article's own clauses in a strum effect, beyond the game's words, as notes."""
    def build(table: str) -> str:
        args = {"caption": "Letter Strings"}
        for k, row in enumerate(rows_of(table), 1):
            if len(row) < 3 or k > len(game):
                continue
            ours, theirs = game[k - 1].split(), row[2].split()
            added = []
            for tag, _a, _b, j1, j2 in difflib.SequenceMatcher(None, ours, theirs).get_opcodes():
                if tag in ("insert", "replace") and not any(w in ("X", "{") for w in theirs[j1:j2]):
                    added.append(" ".join(theirs[j1:j2]))
            if added:
                args[f"note{k}"] = _escape(" ".join(added).removeprefix("X"))
        return _call("harpStrings", args)
    return build


def with_heads(build: Builder) -> Builder:
    """The same call, with each article heading that holds a tooltip carried as head<i>=."""
    def wrapped(table: str) -> str:
        call = build(table)
        lines = table.splitlines()
        heading = next((line for line in lines if line.startswith("!") and "!!" in line), "")
        extra = ""
        for i, cell in enumerate(heading[1:].split("!!"), 1):
            if "{{Tooltip" in cell:
                extra += f"|head{i}={_escape(cell.strip())}"
        return call[:-2] + extra + "}}"
    return wrapped


def fixed(call: str) -> Builder:
    """A call that needs nothing from the article but its headings."""
    return lambda _table: call


def unlocks(monument: int) -> str:
    return _call("monumentUnlocks", {"monument": str(monument), "caption": "Monument Unlocks by Hours"})


CHEST = "[[File:Monument Chest.png|32px]]"

SUBJECT: dict[str, list[tuple[str, str | Builder]]] = {
    f"{HUB}/Kaipu": [("|+ All Schematics", schematics)],
    f"{HUB}/Cosmo": [
        ("after:===[[File:Cosmo_Hole_Majik.png|link=]] Hole Majik===", _call("majiks", {"group": "0"})),
        ("after:===[[File:Cosmo_Village_Majik.png|link=]] Village Majik===", _call("majiks", {"group": "1"})),
        ("after:===[[File:Cosmo_Idleon_Majik.png|link=]] Idleon Majik===", idleon_majiks),
    ],
    f"{HUB}/Minau": [("after:===Measurements===", _call("measurements", {}))],
    f"{HUB}/Bolaia": [("|+ Bolaia Bonuses", studies)],
    f"{HUB}/Shallow Caverns": [
        ("|+ Sediments", _call("sediments", {"caption": "Sediments"})),
        ("|+ Amplifiers", _call("amplifiers", {"caption": "Amplifiers"})),
        ("|+ Monument Unlocks by Hours", unlocks(0)),
        (f"|+ {CHEST} Rewards from Fighting", with_heads(rewards(0, f"{CHEST} Rewards from Fighting"))),
        ("|+ Bravery Monument Defeat Dialogue",
         _call("braveryLines", {"part": "defeat", "caption": "Bravery Monument Defeat Dialogue"})),
        ("|+ Bravery Monument Running Away Dialogue",
         _call("braveryLines", {"part": "fled", "caption": "Bravery Monument Running Away Dialogue"})),
        ("|+ Bravery Monument Enemy Dialogue", bravery_foes),
        ("|+ Improvement Methods", _call("bellMethods", {"caption": "Improvement Methods"})),
    ],
    f"{HUB}/Glowshroom Tunnels": [
        ("|+ Letter Strings", harp_strings(HARP_STRUMS)),
        ("|+ Notes", _call("harpNotes", {"caption": "Notes"})),
        ("|+ Wishes", lamp),
        ("|+ Monument Unlocks by Hours", unlocks(1)),
        (f"|+ {CHEST}Rewards from Judging", with_heads(rewards(1, f"{CHEST}Rewards from Judging"))),
    ],
    f"{HUB}/Underground Overgrowth": [
        ("|+ Rupie Types", with_heads(fixed(_call("rupies", {"caption": "Rupie Types"})))),
        ("|+ Jar Types", _call("jars", {"caption": "Jar Types"})),
        ("|+ Collectibles", with_heads(collectibles)),
        ("|+ Monument Unlocks by Hours", unlocks(2)),
        (f"|+ {CHEST} Bonuses from Thinking", with_heads(rewards(2, f"{CHEST} Bonuses from Thinking"))),
        ("|+ [[File:King_Piece_Icon.png|32px]] Bonuses",
         _call("gambitBonuses", {"caption": "[[File:King_Piece_Icon.png|32px]] Bonuses"})),
    ],
    f"{HUB}/Sentinel Passages": [
        ("|+ Regular Water Upgrades", _call("fountain", {"water": "0", "caption": "Regular Water Upgrades"})),
        ("|+ Yellow Water Upgrades", _call("fountain", {"water": "1", "caption": "Yellow Water Upgrades"})),
        ("|+ Green Water Upgrades", _call("fountain", {"water": "2", "caption": "Green Water Upgrades"})),
    ],
}
