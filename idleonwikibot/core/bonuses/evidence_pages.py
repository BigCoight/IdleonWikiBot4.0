"""The evidence of each bonus as pages a reader judges: one file a repository, one part a reading."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from idleonwikibot.core.bonuses.evidence import (
    READS_SHOWN,
    Evidence,
    EvidenceBook,
    Standing,
    computed_reads,
)
from idleonwikibot.core.bonuses.game_code import GameCode
from idleonwikibot.core.bonuses.unread_rows import Unnamed
from idleonwikibot.overrides.constants import bot_parameter

#: How many of a reading's other bonuses are named.
NAMED = bot_parameter(12, why="how many bonuses of one reading a page names")
#: What a page tells its reader before the first part.
HOW_TO_READ = """In a text, `{` and `$` are the bonus's value, `}` is `1 + value/100`, `@` is a line break. Where the
code that writes a mark is shown ("The screen writes the text"), that code says what the mark is instead.
In the code, `»…«` marks where the bonus is read, and `…` stands for what was cut.
`save.` is the player's own state, `cache.` what the game has worked out, and any other list the game's own tables."""


def reading_page(one: Evidence) -> str:
    """One reading: its words, its values, the stats it reaches and the code around each read."""
    first = one.first
    out = [f"## {one.repository} | {first.key}{'' if first.slot is None else f' | {first.slot}'}", "",
           f"Name: {one.title}", f"Text: {first.grant_text}"]
    if first.text and first.text != first.grant_text:
        out.append(f"Full text: {first.text}")
    out += [f"Values: {said}" for said in _values(one)]
    if one.row:
        out.append(f"Row: {one.row}")
    if len(one.entries) > 1:
        others = [f"{held.name or held.key}: {held.grant_text}" for held in one.entries[1:NAMED + 1]]
        more = len(one.entries) - 1 - len(others)
        out.append("Same words and reads: " + "; ".join(others) + (f"; and {more} more" if more else ""))
    for held in one.fills:
        out += ["", f"The screen writes the text in {held.place}:", "```", held.code, "```"]
    if one.value_rules:
        out.append("Value worked out by: " + ", ".join(one.value_rules))
    out += ["", "Stats that read it:", *(f"- {said}" for said in one.stats or ["none by name: the code reads its level or its number"])]
    out += [f"The text names a group, {said}" for said in one.groups]
    for heading, shown in (("Read in", one.reads), ("Then, in", one.onward)):
        for held in shown:
            out += ["", f"{heading} {held.place}:", "```", held.code, "```"]
    if one.left_out:
        out += ["", *(f"- {said}" for said in one.left_out)]
    return "\n".join(out) + "\n"


def _values(one: Evidence) -> list[str]:
    first = one.first
    said = [first.curve.model_dump_json(exclude_defaults=True)] if first.curve is not None else []
    said += [f"{first.amount:g}"] if first.amount is not None else []
    said += [f"{first.fixed:g}"] if first.fixed is not None else []
    return said


def pages(book: EvidenceBook) -> dict[str, str]:
    """Each repository's page by its name: the rules its values come from, then its readings that can be judged."""
    by_repository: dict[str, list[Evidence]] = defaultdict(list)
    for one in book.readings:
        if one.standing is Standing.READ:
            by_repository[one.repository].append(one)
    return {repository: page(repository, held, book.rules) for repository, held in sorted(by_repository.items())}


def page(title: str, readings: Iterable[Evidence], rules: dict[str, str]) -> str:
    """One page of readings, with the code of each rule that works out one of their values once, ahead of them."""
    held = list(readings)
    wanted = {rule: None for one in held for rule in one.value_rules}
    values = [f"### {rule}\n```\n{rules[rule]}\n```" for rule in wanted]
    return "\n".join([f"# {title}", "", HOW_TO_READ, "", *values, "", *(reading_page(one) for one in held)])


def unnamed_page(unnamed: Iterable[Unnamed], code: GameCode) -> str:
    """The rows whose text shows a value and that no call names, each with the reads by a computed number that
    may reach it."""
    out = ["# Bonuses no call names", "", HOW_TO_READ, "",
           "No code asks for these by their number. A loop may still reach them: its reads are shown.", ""]
    systems: dict[tuple[str, str, str], list[Unnamed]] = defaultdict(list)
    for one in unnamed:
        if one.shows_a_value:
            systems[(one.repository, one.call, one.dispatch)].append(one)
    for (repository, call, dispatch), rows in sorted(systems.items()):
        out += [f"## {repository}", "", *(f"- {one.key}: {one.text}" for one in rows)]
        for held in computed_reads(code, call, dispatch)[:READS_SHOWN]:
            out += ["", f"Read by a computed number in {held.place}:", "```", held.code, "```"]
        out.append("")
    return "\n".join(out)


def unjudged(book: EvidenceBook) -> str:
    """The bonuses with no words or no code found, by repository: listed, never judged."""
    out = ["# Bonuses with no evidence", ""]
    for standing in (Standing.NO_CODE, Standing.NO_WORDS):
        held: dict[str, list[str]] = defaultdict(list)
        for one in book.readings:
            if one.standing is standing:
                held[one.repository] += [f"{entry.name or entry.key}: {entry.grant_text or '(none)'}" for entry in one.entries]
        out += [f"## {standing.value.capitalize()} ({sum(map(len, held.values()))})", ""]
        for repository, rows in sorted(held.items()):
            out += [f"### {repository} ({len(rows)})", "", *(f"- {row}" for row in sorted(set(rows))), ""]
    return "\n".join(out)
