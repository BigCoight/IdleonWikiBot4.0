"""What a reader needs to judge a bonus's text against its code, bonus by bonus.

Each bonus of `BonusEntryRepo`, with the game's words, its row's values, the stats that read
it and how it stacks there (`StatBonusRepo`), and the code around every read
(:mod:`game_code`, :mod:`code_excerpt`), then where the rule that reads it is read in turn.
Bonuses of one repository with the same words, numbers aside, and the same reads are one
**reading**: a pair of boots at 10% and a hat at 25% are judged once.

A bonus with no words, or whose reads are in no exported code, is listed and never judged
(:class:`Standing`).
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from enum import StrEnum

from idleonwikibot.core.bonuses.code_checks import GroupReach
from idleonwikibot.core.bonuses.code_excerpt import excerpt
from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.game_code import (
    WHOLE,
    CodeRead,
    GameCode,
    in_order,
    written_term,
)
from idleonwikibot.core.bonuses.mark_fills import MarkFills, fill_code
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.bonuses.unlinked_rows import Unlinked
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.report import RENAME
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models.overrides.names.text_groups import TextGroup
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import (
    BonusKey,
    StatBonus,
    StatBonusGrant,
)
from idleonwikibot.overrides.constants import bot_parameter

#: How many reads of a bonus, and of the rule that reads it, are shown with their code; the rest are named.
READS_SHOWN = bot_parameter(6, why="how many of a bonus's reads a page shows")
ONWARD_SHOWN = bot_parameter(2, why="how many reads of the reading rule a page shows")
FILLS_SHOWN = bot_parameter(3, why="how many fills of a text's marks a page shows: one a mark")
#: A rule read in more places than this is a stat many rules read: its readers are counted, not shown.
HUB = bot_parameter(12, why="past how many readers a rule's are counted, not shown")
ROW_LENGTH = bot_parameter(1500, why="the characters of a row a page shows: an artifact's six tiers and their texts")
RULE_LENGTH = bot_parameter(3000, why="the characters of a value's rule a page shows")

_NUMBER = re.compile(r"\d+(?:[.,]\d+)*")


class Standing(StrEnum):
    """Whether a bonus can be judged from its evidence."""

    READ = "words and code"
    NO_CODE = "words, no code found"
    NO_WORDS = "no words"


@dataclass(frozen=True, slots=True)
class Shown:
    """The code around one read, and the rule or handler it is in."""

    place: str
    code: str


@dataclass(slots=True)
class Evidence:
    """One reading: the bonuses it covers, and what the code does with them."""

    repository: str
    entries: list[BonusEntry]
    standing: Standing
    #: Each stat that reads it, how it stacks there, and how many other bonuses it is summed with.
    stats: list[str]
    reads: list[Shown]
    #: For each rule that reads it, where that rule is read in turn.
    onward: list[Shown]
    #: What is counted and not shown.
    left_out: list[str]
    #: The rules that work its value out.
    value_rules: list[str]
    row: str = ""
    #: Where a screen fills the marks of its text.
    fills: list[Shown] = field(default_factory=list[Shown])
    #: Each group its text names ("all caverns"), with the members it reaches and those it does not.
    groups: list[str] = field(default_factory=list[str])

    @property
    def first(self) -> BonusEntry:
        return self.entries[0]

    @property
    def title(self) -> str:
        """The bonus's name, or its key, with which of its effects this is."""
        one = self.first
        name = one.name or one.key
        return f"{name} (effect {one.slot})" if one.slot is not None else name


@dataclass(slots=True)
class EvidenceBook:
    """Every reading of a build, and the rules that work their values out."""

    readings: list[Evidence]
    rules: dict[str, str] = field(default_factory=dict)

    def counts(self) -> dict[Standing, tuple[int, int]]:
        """The bonuses of each standing, and the readings they are."""
        return {one: (sum(len(held.entries) for held in self.readings if held.standing is one),
                      sum(1 for held in self.readings if held.standing is one)) for one in Standing}


def evidence_book(stats: Iterable[StatBonus], entries: Iterable[BonusEntry], code: GameCode, formulas: Formulas,
                  rows: Mapping[str, Mapping[str, Mapping[str, Json]]], unlinked: Iterable[Unlinked] = (),
                  groups: Iterable[TextGroup] = ()) -> EvidenceBook:
    """The evidence for every entry, from the build's stats and code, then for each row no stat names that the code
    reads; ``rows`` is each repository's rows as exported."""
    used: dict[BonusKey, list[tuple[StatBonus, StatBonusGrant]]] = defaultdict(list)
    stats = list(stats)
    members = GroupReach.of_build(stats, groups)
    for stat in stats:
        for grant in stat.grants:
            used[grant.bonus].append((stat, grant))
    grouped: dict[tuple[str, str, tuple[str, ...]], list[BonusEntry]] = defaultdict(list)
    for entry in entries:
        terms = tuple(sorted({grant.term for _, grant in used[entry.bonus]}))
        words = _NUMBER.sub("#", entry.grant_text)
        # A row read as one of its own is judged alone; words repeat across a repository only where the reads do.
        grouped[(entry.repository, words, terms)].append(entry)
    found = _Reader(code, formulas, {term: written_term(term) for _, _, terms in grouped for term in terms})
    found.fill({term: rule for uses in used.values() for stat, grant in uses for term, rule in [(grant.term, grant.via or stat.id)]})
    readings = [found.evidence(repository, held, terms, used, rows.get(repository, {}).get(held[0].key))
                for (repository, _, terms), held in grouped.items()]
    readings += found.unlinked(unlinked, rows)
    for one in readings:
        one.groups = members.lines(one.first.grant_text, [stat.id for stat, _ in used[one.first.bonus]])
    return EvidenceBook(readings, found.value_texts(readings))


class _Reader:
    """Reads the code for one build's terms, each once."""

    def __init__(self, code: GameCode, formulas: Formulas, terms: dict[str, Term]) -> None:
        self.code, self.formulas, self.terms = code, formulas, terms
        self.marks = MarkFills(code)
        self.reads: dict[str, list[CodeRead]] = {text: code.reads(term) for text, term in terms.items()}

    def fill(self, rules: Mapping[str, str]) -> None:
        """Read the terms the logic pages do not hold in their stat rule as the fact stores it."""
        missing = [term for term, reads in self.reads.items() if not reads]
        self.code = self.code.with_formulas(self.formulas, (rules[term] for term in missing if term in rules))
        self.reads |= {term: self.code.reads(self.terms[term]) for term in missing}

    def evidence(self, repository: str, entries: list[BonusEntry], terms: tuple[str, ...],
                 used: Mapping[BonusKey, list[tuple[StatBonus, StatBonusGrant]]], row: Mapping[str, Json] | None) -> Evidence:
        reads = in_order({one for term in terms for one in self.reads[term]})
        words = entries[0].grant_text.strip()
        standing = Standing.NO_WORDS if not words else Standing.READ if reads else Standing.NO_CODE
        onward, left_out = self._onward(reads)
        if len(reads) > READS_SHOWN:
            left_out.insert(0, "also read in " + ", ".join({one.place: None for one in reads[READS_SHOWN:]}))
        return Evidence(repository, entries, standing, _stats(used[entries[0].bonus]), self._shown(reads[:READS_SHOWN]),
                        onward, left_out, list({one: None for term in terms if (one := self._value_rule(self.terms[term]))}),
                        _row(row) if repository != "ItemRepo" else "", self._fills(entries[0], terms))

    def unlinked(self, held: Iterable[Unlinked], rows: Mapping[str, Mapping[str, Mapping[str, Json]]]) -> list[Evidence]:
        """The evidence of each row no stat names, from the calls and level reads the code holds; the rest left out."""
        out: list[Evidence] = []
        for one in held:
            entry = BonusEntry.given(BonusKey(one.repository, one.key, None, one.text), BonusFace(text=one.text))
            texts = tuple(str(term) for term in one.terms)
            self.terms |= dict(zip(texts, one.terms, strict=True))
            self.reads |= {text: self.code.reads(term) for text, term in zip(texts, one.terms, strict=True)}
            if any(self.reads[text] for text in texts):
                out.append(self.evidence(one.repository, [entry], texts, {entry.bonus: []}, rows.get(one.repository, {}).get(one.key)))
        return out

    def _fills(self, entry: BonusEntry, terms: tuple[str, ...]) -> list[Shown]:
        """What a screen writes for the marks the bonus's own words hold."""
        words = f"{entry.grant_text} {entry.text}"
        found = [one for one in self.marks.of(self.terms[term] for term in terms)
                 if self.code.texts[one.place][one.start:one.end].strip('"x') in words]
        return [Shown(one.place, fill_code(self.code.texts, one)) for one in found[:FILLS_SHOWN]]

    def _shown(self, reads: Iterable[CodeRead]) -> list[Shown]:
        return [Shown(one.place, excerpt(self.code.texts[one.place], one.start, one.end)) for one in reads]

    def _onward(self, reads: Iterable[CodeRead]) -> tuple[list[Shown], list[str]]:
        shown: list[Shown] = []
        left_out: list[str] = []
        for rule in {one.place.removesuffix(WHOLE): None for one in reads if not one.handler}:
            later = self.code.reads_of_rule(rule)
            if len(later) > HUB:
                left_out.append(f"{rule} is read in {len(later)} places")
                continue
            rules = [one for one in later if not one.handler][:ONWARD_SHOWN]
            handlers = [one for one in later if one.handler][:ONWARD_SHOWN]
            shown += self._shown([*rules, *handlers])
            if len(later) > len(rules) + len(handlers):
                left_out.append(f"{rule} is read in {len(later) - len(rules) - len(handlers)} more places")
        return shown, left_out

    def _value_rule(self, term: Term) -> str:
        """The rule a call term runs, by its name in the code; "" for a table or a save."""
        if term.kind != "call":
            return ""
        block = RENAME.get(term.name, term.name)
        keyed = self.formulas.rule_of(term.name, str(term.args[0])) if term.args else None
        return next((one for one in (keyed, f"{block}.{block}") if one is not None and one in self.code.texts), "")

    def value_texts(self, readings: Iterable[Evidence]) -> dict[str, str]:
        """The code of each rule that works out a reading's value."""
        wanted = {rule: None for one in readings for rule in one.value_rules}
        return {rule: _within(self.code.texts[rule], RULE_LENGTH) for rule in wanted}


def computed_reads(code: GameCode, call: str, dispatch: str) -> list[Shown]:
    """Where the code reads a system by a computed number: the loops that may reach a row no call names."""
    name = RENAME.get(call, call)
    head = f'"{dispatch}", ' if dispatch else ""
    literal = re.compile(rf'{re.escape(name)}\({re.escape(head)}(?:-?\d|")')
    found = [one for one in code.reads(Term("call", call, (dispatch,) if dispatch else (None,)))
             if literal.match(code.texts[one.place], one.start) is None]
    first = {one.place: one for one in reversed(found)}
    return [Shown(place, excerpt(code.texts[place], one.start, one.end)) for place, one in sorted(first.items())]


def _within(text: str, length: int) -> str:
    return text if len(text) <= length else text[:length] + "…"


def _row(row: Mapping[str, Json] | None) -> str:
    """The row's own values as its repository exports them, what it leaves empty left out."""
    held = {key: value for key, value in (row or {}).items() if value not in (None, "", [], {}, False)}
    return _within(json.dumps(held, ensure_ascii=False), ROW_LENGTH) if held else ""


def _stats(uses: Iterable[tuple[StatBonus, StatBonusGrant]]) -> list[str]:
    """Each stat that reads the bonus: its name, how the bonus stacks, and what it is summed with."""
    said: dict[str, None] = {}
    for stat, grant in uses:
        name = f"{stat.name} ({stat.id})" if stat.name else stat.id
        mates = len({one.bonus for one in stat.grants if grant.group and one.group == grant.group} - {grant.bonus})
        parts = [", ".join(grant.stacks) or "unclassified"]
        if mates:
            parts.append(f"summed with {mates} other bonuses")
        if grant.scale != 1:
            parts.append(f"times {grant.scale:g}")
        if grant.divides:
            parts.append("divides")
        parts += [f"through {grant.via}"] if grant.via else []
        parts += [f"only in {grant.where}"] if grant.where else []
        parts += [f"only against {grant.target}"] if grant.target else []
        said[f"{name}: {'; '.join(parts)}"] = None
    return list(said)
