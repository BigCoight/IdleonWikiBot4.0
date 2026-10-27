"""Which game rows a formula's term reads, by the key the game reads them by.

A term carries the game's own key: ``StampBonusOfTypeX("BaseMinEff")`` reads the
stamps whose effect key is ``BaseMinEff``; ``Windwalker("CompassBonus", 10, 0)``
reads row 10 of the compass upgrades. What field of which repository a key
indexes is written down, with the code that shows it, in
``overrides/names/bonus_terms.toml``; this applies it.

**A key is matched, never a description.** A source matches a repository field
equal to the key, the row's position in the repository (the game's row
number), or the repository's own row key. Where the game itself looks a row up
by its text -- an item's misc stat is totalled under its text and read back
through ``IDforETCbonus`` -- the source says so with ``via``: the key finds a
row of one repository, that row's value is the text, and the text finds the
rows that carry it. That is the game's lookup, not a guess at what a sentence
means.

**A term this file does not know is reported, not dropped.** It is either a
source nobody has written down yet or something that is not a bonus at all --
a logarithm, the player's level -- and ``bonus_terms.toml`` lists the second
kind under ``[[working]]`` so the two can be told apart.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.bonuses.terms import Argument, Term
from idleonwikibot.repos._core.overrides import load

#: How a key is compared with the field it indexes. Numbers are compared as the
#: game writes them, so 10 and "10" are one key.
_NUMBER = re.compile(r"^-?\d+(\.0+)?$")


def _same(value: Any) -> str:
    text = str(value)
    return str(int(float(text))) if _NUMBER.match(text) else text


def _misc_text(value: Any) -> str:
    """An item's misc stat as the game keys it: the text without its number.

    ``"10% Mining Efficincy"`` is ``"% MINING EFFICINCY"``, the key
    ``IDforETCbonus`` holds for bonus 10.
    """
    text = re.sub(r"^\s*[-+]?\d+(\.\d+)?", "", str(value))
    return " ".join(text.replace("_", " ").upper().split())


#: The comparisons a source may ask for, by name.
NORMALISE: dict[str, Callable[[Any], str]] = {"same": _same, "misc": _misc_text}


def _keeps(where: str, row: Mapping[str, Any]) -> bool:
    """Whether ``row`` meets every condition of ``where``: ``path=a|b``, or
    ``path!=a|b`` for all but those, conditions joined with ``&``."""
    for condition in filter(None, (one.strip() for one in where.split("&"))):
        negate = "!=" in condition
        path, _, value = condition.partition("!=" if negate else "=")
        held = {_same(one) for one, _ in _values(row, path.strip())}
        if any(one.strip() in held for one in value.split("|")) == negate:
            return False
    return True


@dataclass(frozen=True, slots=True)
class Source:
    """One kind of term, and the rows its key reads."""

    #: The block the term calls, the ``DNSM`` field it reads, or the save list
    #: it indexes: ``Gaming[2]`` is the level of Gaming's second fertilizer
    #: upgrade, a bonus the stat reads straight from the save.
    call: str = ""
    table: str = ""
    save: str = ""
    #: A dispatch key the call's first argument must equal; for a save read, its first index.
    dispatch: str = ""
    #: A dispatch key the first argument starts with, the rest of it being the
    #: row's key: ``ArbitraryCode("StatueBonusGiven2")`` reads statue 2.
    prefix: str = ""
    #: The argument holding the row's key, counted from 0; a list where the key
    #: is several arguments joined with ``:`` (``Holes("MonumentROGbonuses", 0, 1)``
    #: reads monument 0's reward 1, the repository's key ``0:1``). With
    #: ``prefix``, -1 in the list stands for the rest of the first argument:
    #: ``RiftStuff("RiftSkillBonus,0", 1)`` with ``key = [-1, 1]`` is ``0:1``.
    key: int | list[int] = 0
    #: Only keys from ``key_min`` up to, not including, ``key_max``, less
    #: ``key_offset``: ``MainframeBonus(e)`` is lab bonus ``e`` below 100 and
    #: jewel ``e - 100`` from 100. Unset bounds are open.
    key_min: int | None = None
    key_max: int | None = None
    key_offset: int = 0
    #: What the key is multiplied by before the offset is taken off: the Lamp's
    #: ``LampBonuses(t, i)`` is wish ``4 + 2t`` (``key_times`` 2, ``key_offset`` -4).
    key_times: int = 1
    #: Whether the stat also reads the terms of the function this source names:
    #: ``NinjaBonus`` is the charms of a kind, and inside it the gemstone and
    #: talent that multiply gold charms.
    descends: bool = False
    #: Where the game packs a row and its slot into one number: the row is the
    #: key divided by this, the slot the remainder. ``DNSM.FamBonusQTYs[42]``
    #: is class 21's first family bonus (``2*class + I``).
    key_divisor: int = 0
    #: Text the key is written after in the matched field: ``NjEQ["NjTrP" + t]``
    #: is the pristine charm whose internal name is ``NjTrP`` and the number.
    key_prefix: str = ""
    #: The argument holding which of the row's effects is read, if any.
    slot: int | None = None
    #: What the game numbers its first effect: 1 for a talent
    #: (``GetTalentNumber(1, 85)`` is talent 85's first bonus). Slots are
    #: counted from 0 everywhere else, so this is taken off.
    slot_from: int = 0
    repository: str = ""
    #: The field the key is compared with: a path (``bonuses[].bonusKey``),
    #: ``#position`` for the row's place, ``#key`` for the repository's key, or
    #: ``#all`` for every row ``where`` keeps, whatever the key (a key computed
    #: from the row, as the forge's is from the item in its slot).
    #: Paths joined with ``|`` are each compared (an item's ``misc1`` or ``misc2``).
    match: str = "#position"
    #: Where the key first finds another repository's row whose ``via_value``
    #: is then matched against ``match``.
    via_repository: str = ""
    via_match: str = ""
    via_value: str = ""
    normalise: str = "same"
    #: Only the rows whose field equals a value (``cauldron=Vials``), or with
    #: ``!=`` every row but those: one repository may hold two of the game's
    #: tables, and a key is only ever read in its own. Values joined with ``|``
    #: are each compared (``skill!=0|2|18``).
    where: str = ""
    #: Only terms read in this rule (``ForgeSpeeed.ForgeSpeeed``), where the
    #: same call means different things in different rules. ``FoodBonuses(·)``
    #: with a computed argument is the effect of whichever item sits in a forge
    #: slot, and each forge stat asks for its own effect.
    rule: str = ""
    #: The field holding the game's words for this effect, as the export
    #: writes it. ``a,b`` picks by the slot (a prayer's ``bonus,curse``); a
    #: ``[]`` takes the slot's entry (``bonuses[].bonus``); ``#match`` is the
    #: value the key matched (an item's misc stat).
    text: str = ""
    evidence: str = ""

    def keeps(self, row: Mapping[str, Any]) -> bool:
        """Whether ``row`` is in the table this source reads."""
        return _keeps(self.where, row)

    def reads(self, term: Term, rule: str = "") -> bool:
        """Whether this source describes ``term``, read in ``rule``."""
        if self.rule and self.rule != rule:
            return False
        if self.table:
            return term.kind == "table" and term.name == self.table
        if self.save:
            if term.kind != "save" or term.name != self.save:
                return False
        elif term.kind != "call" or term.name != self.call:
            return False
        # Compared as text: a save read's first index is a number (``Tasks[2]`` is dispatch "2").
        if self.dispatch and not (term.args and _same(term.args[0]) == _same(self.dispatch)):
            return False
        if self.prefix:
            first = term.args[0] if term.args else None
            if not (isinstance(first, str) and first.startswith(self.prefix)):
                return False
        if self.key_min is not None or self.key_max is not None:
            key = self._key_of(term)
            if not isinstance(key, int | float):
                return self.key_min is None
            if self.key_min is not None and key < self.key_min:
                return False
            if self.key_max is not None and key >= self.key_max:
                return False
        return True

    def key_of(self, term: Term) -> Argument:
        found = self._key_of(term)
        if (self.key_offset or self.key_times != 1) and isinstance(found, int | float):
            found = found * self.key_times - self.key_offset
        if found is None or not self.key_prefix:
            return found
        return self.key_prefix + _same(found)

    def _key_of(self, term: Term) -> Argument:
        rest: Argument = None
        if self.prefix:
            first = term.args[0] if term.args else None
            rest = (first[len(self.prefix):] if isinstance(first, str) else "") or None
            if not isinstance(self.key, list):
                return rest
        positions = self.key if isinstance(self.key, list) else [self.key]
        parts = [rest if one == -1 else (term.args[one] if one < len(term.args) else None)
                 for one in positions]
        if any(one is None for one in parts):
            return None
        if len(parts) == 1:
            return parts[0]
        return ":".join(_same(one) for one in parts)

    def slot_of(self, term: Term) -> Argument:
        if self.slot is None or self.slot >= len(term.args):
            return None
        found = term.args[self.slot]
        return found - self.slot_from if isinstance(found, int | float) else found


@dataclass(frozen=True, slots=True)
class Working:
    """A kind of term that is not a bonus: arithmetic, a state, a progress count."""

    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    reason: str = ""

    def reads(self, term: Term) -> bool:
        name = {"call": self.call, "table": self.table, "save": self.save}[term.kind]
        if not name or term.name != name:
            return False
        return not self.dispatch or (bool(term.args) and term.args[0] == self.dispatch)


@dataclass(frozen=True, slots=True)
class Total:
    """A total the game builds before a stat's rule runs, from the rows that carry
    a field: ``TotalStats`` sums ``ItemDefinitions[item].STR`` over what the
    character wears into ``TotalStatsDN``, and ``TotalStats.STR`` reads the sum
    back. The rule's own code never reads an item, so no term names the rows;
    this does, and each row carrying the field is one bonus to the stat."""

    #: The rule that reads the total back (``TotalStats.STR``).
    rule: str
    repository: str
    #: The field the loop adds, as the repository's export writes it.
    field: str
    #: The stat's name in the row's words, for the row's text (``STR``).
    label: str
    #: The ``DNSM`` field the total is kept in.
    total: str = "TotalStatsDN"
    #: Which rows count, in :func:`_keeps`' grammar.
    where: str = ""
    evidence: str = ""


_SOURCE_FIELDS = frozenset(Source.__dataclass_fields__)
_TOTAL_FIELDS = frozenset(Total.__dataclass_fields__)
_WORKING_FIELDS = frozenset(Working.__dataclass_fields__)


def bonus_terms() -> tuple[tuple[Source, ...], tuple[Working, ...]]:
    """The sources and the working terms in ``overrides/names/bonus_terms.toml``.

    Raises:
        ValueError: If an entry names a field the file does not define, has no
            evidence or reason, or names neither a call nor a table. A source
            nobody has shown in the code is a guess, and a guess here binds
            every stat that reads the term.
    """
    raw = load("bonus_terms")
    sources: list[Source] = []
    for entry in raw.get("source", []):
        unknown = set(entry) - _SOURCE_FIELDS
        if unknown:
            raise ValueError(f"bonus_terms source {entry}: unknown field(s) {sorted(unknown)}")
        source = Source(**entry)
        if not (source.call or source.table or source.save) or not source.repository or not source.evidence:
            raise ValueError(f"bonus_terms source {entry}: needs call, table or save, repository, evidence")
        if source.normalise not in NORMALISE:
            raise ValueError(f"bonus_terms source {entry}: normalise must be one of {sorted(NORMALISE)}")
        sources.append(source)
    working: list[Working] = []
    for entry in raw.get("working", []):
        unknown = set(entry) - _WORKING_FIELDS
        if unknown:
            raise ValueError(f"bonus_terms working {entry}: unknown field(s) {sorted(unknown)}")
        one = Working(**entry)
        if not (one.call or one.table or one.save) or not one.reason:
            raise ValueError(f"bonus_terms working {entry}: needs call, table or save, and a reason")
        working.append(one)
    return tuple(sources), tuple(working)


def equipment_totals() -> tuple[Total, ...]:
    """The ``[[total]]`` entries in ``overrides/names/bonus_terms.toml``.

    Raises:
        ValueError: If an entry names a field the file does not define or has
            no evidence.
    """
    found: list[Total] = []
    for entry in load("bonus_terms").get("total", []):
        unknown = set(entry) - _TOTAL_FIELDS
        if unknown:
            raise ValueError(f"bonus_terms total {entry}: unknown field(s) {sorted(unknown)}")
        one = Total(**entry)
        if not (one.rule and one.repository and one.field and one.label and one.evidence):
            raise ValueError(f"bonus_terms total {entry}: needs rule, repository, field, label, evidence")
        found.append(one)
    return tuple(found)


@dataclass(frozen=True, slots=True)
class Row:
    """One game row a term reads, and the game's words for what it gives."""

    repository: str
    #: The row's key in its repository.
    key: str
    #: Which of the row's effects, where it holds several; None where one.
    slot: int | None = None
    text: str = ""


def _text(source: Source, row: Mapping[str, Any], slot: int | None, matched: Any) -> str:
    """The row's words for the effect ``source`` reads, or "" where none is named."""
    paths = [one.strip() for one in source.text.split(",") if one.strip()]
    if not paths:
        return ""
    path = paths[slot] if len(paths) > 1 and slot is not None and slot < len(paths) else paths[0]
    if path == "#match":
        return "" if matched is None else str(matched)
    # Fields joined with "+" are one text the game writes over several lines (a merit's two).
    if "+" in path:
        parts = [_values(row, one.strip()) for one in path.split("+")]
        return " ".join(str(found[0][0]) for found in parts if found and found[0][0] not in (None, "")).strip()
    values = _values(row, path)
    if "[]" in path and slot is not None:
        values = [pair for pair in values if pair[1] == slot] or values
    return str(values[0][0]) if values and values[0][0] is not None else ""


#: A repository's rows, ``key -> the row as its export writes it``.
Rows = Mapping[str, Mapping[str, Any]]


def _values(row: Any, path: str) -> list[tuple[Any, int | None]]:
    """The values at ``path`` in a row, each with its list index if it is in one."""
    if path == "":
        return [(row, None)]
    head, _, rest = path.partition(".")
    if head.endswith("[]"):
        items = row.get(head[:-2]) if isinstance(row, Mapping) else None
        found: list[tuple[Any, int | None]] = []
        for index, item in enumerate(items or []):
            found.extend((value, index) for value, _ in _values(item, rest))
        return found
    if not isinstance(row, Mapping) or head not in row:
        return []
    return _values(row[head], rest)


#: The field of a row holding its place in the repository's ordered view, the
#: game's index. The keyed rows leave out placeholders (``FILLER``, ``Name``),
#: so counting them would put every later row one place early.
POSITION = "#position"


class Resolver:
    """Finds the rows a term reads, over the repositories of one build.

    Args:
        repositories: Each repository's rows by name, as their export writes
            them, each with its :data:`POSITION` where the caller has it (a
            row without one is placed by its order among the keyed rows). A
            repository the build lacks is simply absent; a term that needs it
            resolves to nothing and says why.
    """

    def __init__(
        self,
        repositories: Mapping[str, Rows],
        sources: Iterable[Source],
        working: Iterable[Working],
    ) -> None:
        self.repositories = repositories
        self.sources = tuple(sources)
        self.working = tuple(working)
        self._indexes: dict[tuple[str, str, str, str], dict[str, list[tuple[str, int | None, Any]]]] = {}

    def source_of(self, term: Term, rule: str = "") -> Source | None:
        """The first source that describes ``term`` read in ``rule``, or None."""
        return next((one for one in self.sources if one.reads(term, rule)), None)

    def sources_of(self, term: Term, rule: str = "") -> list[Source]:
        """Every source that describes ``term``: one table may be read in two
        repositories, each for its own keys."""
        return [one for one in self.sources if one.reads(term, rule)]

    def is_working(self, term: Term) -> bool:
        return any(one.reads(term) for one in self.working)

    def _index(
        self, repository: str, match: str, normalise: str, where: Source | None = None
    ) -> dict[str, list[tuple[str, int | None, Any]]]:
        wanted = (repository, match, normalise, where.where if where else "")
        if wanted not in self._indexes:
            rows = self.repositories.get(repository, {})
            compare = NORMALISE[normalise]
            index: dict[str, list[tuple[str, int | None, Any]]] = {}
            for position, (key, row) in enumerate(rows.items()):
                if where is not None and not where.keeps(row):
                    continue
                if match == "#all":
                    pairs: list[tuple[Any, int | None]] = [("*", None)]
                elif match == "#position":
                    pairs = [(row.get(POSITION, position), None)]
                elif match == "#key":
                    pairs = [(key, None)]
                else:
                    pairs = [pair for path in match.split("|") for pair in _values(row, path)]
                for value, slot in pairs:
                    if value is None or value == "":
                        continue
                    index.setdefault(compare(value), []).append((key, slot, value))
            self._indexes[wanted] = index
        return self._indexes[wanted]

    def rows(self, term: Term, rule: str = "") -> tuple[Source | None, list[Row]]:
        """The first source that describes ``term`` and the rows every
        describing source reads.

        A source whose key argument is computed rather than literal reads no
        row that can be named, and adds none.
        """
        sources = self.sources_of(term, rule)
        found: list[Row] = []
        for source in sources:
            found.extend(self._rows_of(source, term))
        return (sources[0] if sources else None), list(dict.fromkeys(found))

    def carriers(self, total: Total) -> list[tuple[str, float]]:
        """The rows of ``total``'s repository that carry its field, each with the
        amount: a row whose field is a nonzero number and that meets ``where``."""
        found: list[tuple[str, float]] = []
        for key, row in self.repositories.get(total.repository, {}).items():
            if not _keeps(total.where, row):
                continue
            amount = next((value for value, _ in _values(row, total.field)
                           if isinstance(value, int | float) and not isinstance(value, bool)), 0)
            if amount:
                found.append((key, float(amount)))
        return found

    def _rows_of(self, source: Source, term: Term) -> list[Row]:
        key = "*" if source.match == "#all" else source.key_of(term)
        if key is None:
            return []
        slot = source.slot_of(term)
        if source.key_divisor and isinstance(key, int | float):
            key, slot = int(key) // source.key_divisor, int(key) % source.key_divisor
        keys: list[str] = [_same(key)]
        if source.via_repository:
            via = self._index(source.via_repository, source.via_match or "#position", "same")
            via_rows = self.repositories.get(source.via_repository, {})
            keys = []
            for found, _, _ in via.get(_same(key), []):
                values = _values(via_rows[found], source.via_value)
                keys.extend(NORMALISE[source.normalise](value) for value, _ in values)
        index = self._index(source.repository, source.match, source.normalise, source)
        rows = self.repositories.get(source.repository, {})
        found_rows: list[Row] = []
        for one in keys:
            for row_key, row_slot, matched in index.get(one, []):
                chosen = row_slot if row_slot is not None else (
                    int(slot) if isinstance(slot, int | float) else None
                )
                text = _text(source, rows[row_key], chosen, matched)
                found_rows.append(Row(source.repository, row_key, chosen, text))
        return found_rows
