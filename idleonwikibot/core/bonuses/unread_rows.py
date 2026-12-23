"""Bonus rows whose text promises an effect the game's code never asks for.

A system the game reads by a literal number reads each row it applies by that
number somewhere in its code: ``Thingies("ClamWorkBonus", 2, 0)`` asks for
Clamworks reward 2. A row of such a system that no call in the whole bundle
names is shown in the game and applied nowhere: its text is a claim the code
does not keep.

The systems are the call sources of ``overrides/names/bonus_terms.toml``, and a
call's number finds its row exactly as a stat's term does. Only a system every
call reads by a literal is judged: one read with a computed number (a loop over
the rows) may reach any row, and is left out by name; so is one also read
through a table, a save list, a prefixed dispatch or a second repository.

A person judges a row once (``overrides/names/unread_bonuses.toml``): a placeholder, an
unlock, or a text the code does not keep. A judged row rests on its text, so a build that
changes the text, or reads the row, makes the judgement stale and it is reported.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterator, Mapping
from dataclasses import dataclass

from idleonwikibot.core.bonuses.code_keys import keyed_from_code
from idleonwikibot.core.bonuses.resolve import Resolver, Source, bonus_terms
from idleonwikibot.core.bonuses.terms import Argument, Term
from idleonwikibot.core.extract.game_values import JsonLike
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.bonus_term_repo import list_readers
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

#: A custom block's call in the bundle, up to its opening bracket.
CALL = re.compile(rb"_customBlock_(\w+)\(")
NUMBER = re.compile(r"-?(\d+\.?\d*|\.\d+)(e-?\d+)?")
#: The longest argument list read; a call's arguments run far shorter.
LONGEST = 4000


@dataclass(frozen=True, slots=True)
class Unread:
    """One row no call asks for."""

    repository: str
    key: str
    text: str


@dataclass(frozen=True, slots=True)
class Unnamed(Unread):
    """A row no call asks for by its number, in a system some call reads by a computed one: a loop may
    still reach it, so it is a row to look at and no finding by itself."""

    #: The call its system is read by, and the branch it asks for ("" where the call has none).
    call: str = ""
    dispatch: str = ""

    @property
    def shows_a_value(self) -> bool:
        """Whether its text shows the row's own value; one without only unlocks something, and no rule need read it."""
        return "{" in self.text or "}" in self.text


#: What a judged row can be.
KINDS = ("placeholder", "unlock", "not applied")


@dataclass(frozen=True, slots=True)
class Judgement:
    """A person's verdict on unread rows: the rows of ``repository`` with this ``text`` (and this
    ``key``, where it names one)."""

    repository: str
    text: str
    kind: str
    why: str
    key: str = ""

    def covers(self, row: Unread) -> bool:
        return (row.repository == self.repository and row.text == self.text
                and (not self.key or row.key == self.key))


def judgements() -> list[Judgement]:
    """Every verdict the override file holds.

    Raises:
        ValueError: If an entry has an unknown kind or no reason.
    """
    found = []
    for one in load("unread_bonuses").get("row", []):
        judged = Judgement(one["repository"], one["text"], one["kind"], one.get("why", ""), str(one.get("key", "")))
        if judged.kind not in KINDS or not judged.why:
            raise ValueError(f"unread_bonuses: {judged.repository} {judged.key or judged.text!r} needs a kind of "
                             f"{', '.join(KINDS)} and a reason")
        found.append(judged)
    return found


@dataclass(frozen=True, slots=True)
class Finding:
    """The unread rows of one build, and the systems left out."""

    #: The rows no one has judged.
    unread: list[Unread]
    #: The rows a verdict covers, each with it.
    judged: list[tuple[Unread, Judgement]]
    #: The verdicts that cover no unread row: the row is read now, or its text changed.
    stale: list[Judgement]
    #: Systems some call reads by a computed number, by repository.
    computed: list[str]
    #: Systems no call in the bundle reads at all.
    unasked: list[str]
    #: The rows of the ``computed`` systems no call names by a literal number.
    unnamed: list[Unnamed]


def _arguments(code: str, start: int) -> tuple[Argument, ...]:
    """The literal arguments of the call whose bracket opens before ``start``;
    an argument that is not a literal is None."""
    depth, at, parts, current = 1, start, [], []
    quote = ""
    end = min(len(code), start + LONGEST)
    while at < end and depth:
        char = code[at]
        if quote:
            current.append(char)
            if char == quote and code[at - 1] != "\\":
                quote = ""
        elif char in "\"'":
            quote = char
            current.append(char)
        elif char in "([{":
            depth += 1
            current.append(char)
        elif char in ")]}":
            depth -= 1
            if depth:
                current.append(char)
        elif char == "," and depth == 1:
            parts.append("".join(current))
            current = []
        else:
            current.append(char)
        at += 1
    if depth:
        # Not closed within reach: the arguments read so far, the rest not literal.
        return (*(_literal(one.strip()) for one in parts), None)
    parts.append("".join(current))
    return tuple(_literal(one.strip()) for one in parts if one.strip())


def _literal(text: str) -> Argument:
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    if NUMBER.fullmatch(text):
        value = float(text)
        return int(value) if value.is_integer() else value
    return None


def calls(code: bytes, names: set[str]) -> Iterator[Term]:
    """Every call in the bundle to one of the custom blocks ``names``, as a term."""
    text = code.decode("latin-1")
    for found in CALL.finditer(code):
        name = found.group(1).decode()
        if name in names:
            yield Term("call", name, _arguments(text, found.end()))


def unread_rows(code: bytes, version: Version) -> Finding:
    """The rows of each literal-read system that no call in ``code`` names."""
    sources, working = bonus_terms()
    record = StatBonusRepo(version).fact(STAT_FORMULAS)
    if record is not None:
        # The stat index reports what this leaves out.
        sources, _ = keyed_from_code(sources, record, list_readers())
    # A repository is judged where calls by number are the only way it is read:
    # a table, a save list, a prefixed dispatch or a second repository reaches rows no number names.
    other = {one.repository for one in sources
             if not one.call or one.prefix or one.via_repository or one.rule}
    judged = [one for one in sources if one.call and one.repository and one.repository not in other]
    resolver = StatBonusRepo(version).resolver({one.repository for one in judged}, sources, working)
    reached: dict[str, set[str]] = defaultdict(set)
    computed: set[str] = set()
    for term in calls(code, {one.call for one in judged}):
        for source in resolver.sources_of(term):
            if source not in judged:
                continue
            reached[source.repository]  # noqa: B018 -- asked, even where nothing is reached
            if source.match != "#all" and source.key_of(term) is None:
                computed.add(source.repository)
                continue
            reached[source.repository].update(row.key for row in resolver._rows_of(source, term))
    unread = []
    for repository in sorted(set(reached) - computed):
        rows = resolver.repositories.get(repository, {})
        mine = [one for one in judged if one.repository == repository]
        for key, row in rows.items():
            if key in reached[repository] or not any(one.keeps(row) for one in mine):
                continue
            unread.append(Unread(repository, key, _words(resolver, mine, key, row)))
    unnamed = [Unnamed(repository, key, _words(resolver, mine, key, resolver.repositories[repository][key]),
                       mine[0].call, mine[0].dispatch)
               for repository in sorted(computed)
               for mine in [[one for one in judged if one.repository == repository]]
               for key in {key: None for one in mine for key in resolver.keys_of(one)} if key not in reached[repository]]
    asked = set(reached)
    unasked = sorted({one.repository for one in judged} - asked)
    verdicts = judgements()
    covered = [(row, next(one for one in verdicts if one.covers(row))) for row in unread
               if any(one.covers(row) for one in verdicts)]
    held = {id(one) for _, one in covered}
    return Finding([row for row in unread if not any(one.covers(row) for one in verdicts)], covered,
                   [one for one in verdicts if id(one) not in held], sorted(computed), unasked, unnamed)


def _words(resolver: Resolver, sources: list[Source], key: str, row: Mapping[str, JsonLike]) -> str:
    """The row's words for the effect one of the ``sources`` that keep it reads, else its name."""
    said = (resolver.words(one, key) for one in sources if one.keeps(row))
    return next((one for one in said if one), "") or str(row.get("name") or "")
