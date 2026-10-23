"""Say what the bare numbers in a formula refer to.

``Talent(1, 26)`` tells a reader nothing. ``Talent(1, 26 = CMON_OUT_CRYSTALS)``
tells them the formula is about crystal spawning. The numbers index into data the
extractor already has, so the lookup is just a matter of knowing which section --
which is what ``overrides/names/logic_ids.toml`` records.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.repos.overrides import (
    PROPOSED,
    SaveIndex,
    load,
    save_indexes,
    save_spans,
    section_index_names,
    shared_index_names,
)
from idleonwikibot.repos.version import Version

#: Long enough to identify what a number refers to, short enough that the
#: formula around it stays readable. Some of these descriptions are sentences.
NAME_LIMIT = 42

#: A read of the player's save at one or more literal slots, however deep. The
#: chain stops at the first bracket holding anything but a number, so
#: ``save.Holes[11][floor(t)]`` still has its row named and its computed slot
#: left alone.
_SAVE_READ = re.compile(r"\bsave\.(\w+)((?:\[\d+\])+)")

#: A span, as `logic.spans` writes it onto a loop header:
#: ``# walks save.TowerInfo[9..17]``. Separate from :data:`_SAVE_READ`, which
#: matches whole brackets of digits and cannot see a range.
_SAVE_SPAN = re.compile(r"\bsave\.(\w+)\[(\d+)\.\.(\d+)\]")

_INDEX = re.compile(r"\[(\d+)\]")


#: Characters that end an argument. An annotation sits *inside* one --
#: `Talent(1, 289 = WOAH THAT WAS FAST!)` -- so a name carrying one of these
#: splits the argument it is annotating. `Talent(1, 289 = WOAH, THAT WAS
#: FAST!)` is the game's own name for talent 289 and it made the rule
#: unreadable to anything that parses the page back.
#: The game's `|` is a line break in its own text (`+25% RESEARCH|EXP GAINS`),
#: and a bar in a name would split a wiki table cell: it reads as a space.
_ENDS_AN_ARGUMENT = str.maketrans({",": None, ")": None, "]": None, "|": " "})


def _tidy(text: str) -> str | None:
    """A name fit to sit inside a formula."""
    name = " ".join(text.replace("_", " ").translate(_ENDS_AN_ARGUMENT).split())
    if not name:
        return None
    if len(name) > NAME_LIMIT:
        name = name[: NAME_LIMIT - 1].rstrip() + "…"
    return name


@dataclass(frozen=True)
class Resolver:
    """How to turn one call argument into a name."""

    call: str
    arg: int
    section: str
    kind: str
    column: int = 0
    #: A second table to look the found value up in, when the value is itself a
    #: key rather than a name. A companion's row gives `Pet2`; the monster table
    #: turns that into `Wild Boar`.
    names_from: str = ""
    #: Which field of that second table's entry holds the name.
    names_field: str = "Name"
    #: The call's first argument, for a call that dispatches on it:
    #: `Breeding("PetArenaCrucBonus", ...)` and `Breeding("ShinyBonusS", ...)`
    #: index different tables. Empty for a call with one meaning.
    selector: str = ""
    #: A named `RANDOlist` entry whose length is added to the index: the
    #: Crucible's bonuses follow the Arena's in one list, and the game indexes
    #: them from 0.
    offset_list: str = ""

    @property
    def key(self) -> str:
        return f"{self.call}:{self.selector}" if self.selector else self.call


def resolvers() -> dict[str, Resolver]:
    """Every declared resolver, keyed by call name."""
    found = {}
    for entry in load("logic_ids").get("resolver", []):
        resolver = Resolver(
            call=entry["call"],
            arg=int(entry["arg"]),
            section=entry["section"],
            kind=entry["kind"],
            column=int(entry.get("column", 0)),
            names_from=str(entry.get("names_from", "")),
            names_field=str(entry.get("names_field", "Name")),
            selector=str(entry.get("selector", "")),
            offset_list=str(entry.get("offset_list", "")),
        )
        found[resolver.key] = resolver
    return found


class Annotator:
    """Adds names to the numeric arguments of known calls.

    Args:
        version: Supplies the sections the names are looked up in.
        rename: The same rename map the rewriter used, so a call renamed there
            can still be matched here.
        with_proposals: Show a save-slot name nobody has confirmed, marked with
            a `?` so it cannot be mistaken for one that has. Off by default,
            so a caller that does not ask for it sees only confirmed names.
    """

    def __init__(
        self,
        version: Version,
        rename: dict[str, str] | None = None,
        with_proposals: bool = False,
    ) -> None:
        self.version = version
        self.with_proposals = with_proposals
        self._resolvers = resolvers()
        # A resolver is declared against the game's own name; if the rewriter
        # renamed it for readability, accept the new name too.
        for original, shown in (rename or {}).items():
            if original in self._resolvers:
                self._resolvers[shown] = self._resolvers[original]
        self._cache: dict[str, Any] = {}
        self._indexes: dict[tuple[str, int], str] | None = None
        self._save_indexes: dict[tuple[str, tuple[int, ...]], SaveIndex] | None = None
        self._save_spans: dict[tuple[str, int, int], SaveIndex] | None = None
        self.unresolved: set[str] = set()
        #: How many save-slot names this instance has printed, by verdict.
        #: `annotate_save_indexes` is the only writer.
        self.confirmed_save_names = 0
        self.proposed_save_names = 0
        #: The same, for names given to a whole span rather than one slot.
        #: Counted apart because they are a different claim and a different
        #: worklist -- 7 spans against 2,270 slots.
        self.confirmed_span_names = 0
        self.proposed_span_names = 0

    def _section(self, name: str) -> Any:
        if name not in self._cache:
            try:
                self._cache[name] = self.version.section(name)
            except SectionNotFound:
                # An annotation resolver naming a section this build does not
                # ship is not fatal: the call is left unannotated. A section that
                # exists and will not parse is a different thing entirely and is
                # allowed to raise, which catching `Exception` here hid.
                self._cache[name] = None
        return self._cache[name]

    def name_for(self, call: str, arg_index: int, value: str) -> str | None:
        """The name an argument refers to, if it can be worked out."""
        resolver = self._resolvers.get(call)
        if resolver is None or resolver.arg != arg_index:
            return None
        # Some of these ids are written as strings -- `EtcBonus("96")` -- and the
        # quotes are the compiler's, not part of the id.
        value = value.strip().strip('"')
        if not re.fullmatch(r"-?\d+", value):
            return None

        data = self._section(resolver.section)
        if data is None:
            self.unresolved.add(resolver.section)
            return None

        index = int(value)
        if resolver.offset_list:
            offset = self._offset(resolver.offset_list)
            if offset is None:
                return None
            index += offset
        try:
            if resolver.kind == "list":
                entry = data[index]
            elif resolver.kind == "rows":
                entry = data[index][resolver.column]
            elif resolver.kind == "dict":
                entry = data[str(index)]
            else:
                return None
        except (IndexError, KeyError, TypeError):
            return None
        if not isinstance(entry, str):
            return None
        if resolver.names_from:
            entry = self._second_hop(resolver, entry)
        return _tidy(entry)

    def _offset(self, name: str) -> int | None:
        """The length of a named `RANDOlist` entry, or None where the build lacks it."""
        from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo

        if not self.version.has_section("RANDOlist"):
            return None
        try:
            return len(RandoListRepo.load(self.version).elements(name))
        except KeyError:
            return None

    def _second_hop(self, resolver: Resolver, key: str) -> str:
        """Turn a key found in one table into a name from another.

        Falls back to the key when the second table has no entry for it -- four
        of the companions are not monsters, and `shovel` is a better answer than
        nothing.
        """
        table = self._section(resolver.names_from)
        if not isinstance(table, dict):
            return key
        entry = table.get(key)
        if isinstance(entry, dict):
            found = entry.get(resolver.names_field)
            if isinstance(found, str) and found.strip():
                return found
        return key

    def section_indexes(self) -> dict[tuple[str, int], str]:
        """What each entry of a ragged section holds, from overrides.

        Built by ``core.tools.reports.index_atlas`` from where the game itself reads them, and
        editable by hand. Feeding it back in here is what closes the loop: the
        atlas learns names from the logic, and the logic then reads better.
        """
        if self._indexes is None:
            try:
                entries = section_index_names()
            except FileNotFoundError:
                entries = ()
            # `section_index_names` has already dropped anything a person turned
            # down. A rejected name printed with `=` would bind a name somebody
            # said no to, which is the queue growing back inside a formula.
            self._indexes = {(e.section, e.index): e.name for e in entries}
        return self._indexes

    def annotate_indexes(self, text: str) -> str:
        """Rewrite ``HolesInfo[42]`` as ``HolesInfo[42 = BellCosts]``.

        Only for reads of shipped tables. A ``save.`` read is a slot in the
        player's save file, and two of those share a name with a table --
        ``save.Research[12]`` is the player's research levels, nothing to do with
        entry 12 of the ``Research`` table -- so naming it from the table would
        put a confidently wrong label on it.

        A label claiming more than one slot of its section is not printed
        either, for the same reason. The name is worked out from the rule that
        reads the slot, and when one rule reads five of them --
        ``MapDetails`` at 1, 53, 116, 158 and 205, all read by
        ``WeeklyBoss.TaskQTY`` -- the label reads as a name for each and
        identifies none. Those slots go to `reports/unknown-indexes.md` instead,
        which is where a slot nothing names belongs.
        """
        known = self.section_indexes()
        shared = shared_index_names()

        def replace(match: re.Match[str]) -> str:
            section, index = match.group(1), int(match.group(2))
            name = known.get((section, index))
            if name is None or name == section or (section, name) in shared:
                return match.group(0)
            return f"{section}[{index} = {name}]"

        return re.sub(r"(?<!save\.)\b(\w+)\[(\d+)\]", replace, text)

    def save_indexes(self) -> dict[tuple[str, tuple[int, ...]], SaveIndex]:
        """What each numbered save slot holds, confirmed and proposed alike.

        The other half of what :meth:`annotate_indexes` deliberately refuses.
        That method skips ``save.`` reads because a shipped table of the same
        name would put its own row's meaning on a slot of the player's file,
        which is wrong 13 times in 14. This one does not consult a table at all:
        it reads names worked out from what the game *writes* into the slot,
        which is the only thing that knows.
        """
        if self._save_indexes is None:
            try:
                self._save_indexes = save_indexes()
            except FileNotFoundError:
                self._save_indexes = {}
        return self._save_indexes

    def annotate_save_indexes(self, text: str) -> str:
        """Rewrite ``save.OptionsListAccount[369]``.

        A confirmed slot reads ``[369 = Emperor kills]``, the same shape
        :meth:`annotate_indexes` uses for a shipped table. A proposed one is
        never printed unless ``with_proposals`` was asked for, and even then it
        is marked ``[369 ?Emperor kills]`` rather than ``=``: a person has not
        agreed to it, and a good-looking wrong name is worse than an admitted
        guess. The mark is plain text so it survives a
        copy-paste; styling alone would not.
        """
        known = self.save_indexes()
        if not known:
            return text

        def replace(match: re.Match[str]) -> str:
            container = match.group(1)
            path = tuple(int(step) for step in _INDEX.findall(match.group(2)))
            brackets = [
                self._slot_name(container, path[: depth + 1], index)
                for depth, index in enumerate(path)
            ]
            return f"save.{container}" + "".join(brackets)

        return _SAVE_READ.sub(replace, text)

    def _slot_name(self, container: str, path: tuple[int, ...], index: int) -> str:
        """One bracket of a save read, named if anything names it.

        Every depth is looked up, so a row name and a slot name can appear on
        one read -- ``save.Holes[1 ?Villager levels][3]``. That is the honest
        rendering of a two-dimensional container: the row means one thing and
        the slot inside it means another, and until this was a path the row's
        name was the only one that could be written and it landed on the
        outermost bracket whatever the read went on to do.
        """
        entry = self.save_indexes().get((container, path))
        if entry is None:
            return f"[{index}]"
        if entry.is_confirmed:
            self.confirmed_save_names += 1
            return f"[{index} = {entry.name}]"
        # Only a live proposal is offered behind the flag. A name a person has
        # turned down keeps its `rejected` entry so nothing proposes it again,
        # and a `?` on a page is exactly the queue growing back.
        if entry.verdict != PROPOSED or not self.with_proposals:
            return f"[{index}]"
        self.proposed_save_names += 1
        return f"[{index} ?{entry.name}]"

    def save_spans(self) -> dict[tuple[str, int, int], SaveIndex]:
        """What each named run of save slots is, confirmed and proposed alike.

        Kept apart from :meth:`save_indexes` because the two answer different
        questions. A span's name belongs to the group; a slot's belongs to the
        slot. Merging them would print "Exotic Market levels" on
        ``save.FarmUpg[20]``.
        """
        if self._save_spans is None:
            try:
                self._save_spans = save_spans()
            except FileNotFoundError:
                self._save_spans = {}
        return self._save_spans

    def annotate_save_spans(self, text: str) -> str:
        """Rewrite the span the rewriter noted on a loop header.

        ``# walks save.FarmUpg[20..99]`` becomes
        ``# walks save.FarmUpg[20..99 = Exotic Market levels]``, the same shape
        a named slot takes, so a reader learns one spelling rather than two. A
        proposed name is marked ``?`` and appears only behind
        ``--with-proposals``, exactly as a proposed slot name does.
        """
        known = self.save_spans()
        if not known:
            return text

        def replace(match: re.Match[str]) -> str:
            container, first, last = match.group(1), match.group(2), match.group(3)
            entry = known.get((container, int(first), int(last)))
            bare = f"save.{container}[{first}..{last}]"
            if entry is None:
                return bare
            if entry.is_confirmed:
                self.confirmed_span_names += 1
                return f"save.{container}[{first}..{last} = {entry.name}]"
            if entry.verdict != PROPOSED or not self.with_proposals:
                return bare
            self.proposed_span_names += 1
            return f"save.{container}[{first}..{last} ?{entry.name}]"

        return _SAVE_SPAN.sub(replace, text)

    def annotate(self, text: str) -> str:
        """Rewrite ``Talent(1, 26)`` as ``Talent(1, 26 = Cmon Out Crystals)``."""
        pattern = re.compile(r"\b([A-Za-z_][\w]*)\(([^()]*)\)")

        def replace(match: re.Match[str]) -> str:
            call, raw = match.group(1), match.group(2)
            if not raw.strip():
                return match.group(0)
            args = [a.strip() for a in raw.split(",")]
            key = f"{call}:{args[0].strip(chr(34))}"
            if key not in self._resolvers:
                key = call
            if key not in self._resolvers:
                return match.group(0)
            index = self._resolvers[key].arg
            if index >= len(args):
                return match.group(0)
            name = self.name_for(key, index, args[index])
            if name is None:
                return match.group(0)
            args[index] = f"{args[index]} = {name}"
            return f"{call}({', '.join(args)})"

        # Innermost-first, so nested calls are handled too.
        previous = None
        while previous != text:
            previous = text
            text = pattern.sub(replace, text)
        return self.annotate_save_spans(
            self.annotate_save_indexes(self.annotate_indexes(text))
        )
