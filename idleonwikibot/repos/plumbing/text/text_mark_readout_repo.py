"""What a mark in the game's text stands for, checked against the game's rows."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.bonuses import marks
from idleonwikibot.models._core.types import despace
from idleonwikibot.models.plumbing.text.text_mark_readout import (
    MarkVerdict,
    TextMarkReading,
    TextMarkReadout,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place

#: The TOML key for each verdict. Four keys rather than one ``verdict = "..."``,
#: because the file is edited by hand and ``unsayable = "why"`` reads as the
#: sentence it is, where a pair of keys reads as a form to fill in.
VERDICTS = {
    "says": MarkVerdict.Says,
    "unsayable": MarkVerdict.Unsayable,
    "presentation": MarkVerdict.Presentation,
    "not_a_mark": MarkVerdict.NotAMark,
}

#: Verdicts that leave the character where it was found. `Presentation` is the
#: page's to write, as ``{`` always is; `NotAMark` was never a substitution.
KEPT = (MarkVerdict.Presentation, MarkVerdict.NotAMark)


class TextMarkReadoutRepo(Repository[TextMarkReadout]):
    """The readings of the game's substitution marks, column by column.

    What a mark stands for is a property of the text it is in rather than of the
    mark: ``}`` is a second per-level value in `TalentDescriptions`, the target
    in `StarQuests`, a running total in `SummonUPG`, a multiplier in `NinjaInfo`,
    and in `TaskShopDesc` it is a **name** and not a number at all. So the
    readings are written down in `overrides/tables/readouts.toml`, one column at
    a time with a row's own reading where the column's does not fit, and this
    repository is where each is checked against the rows it claims to cover.

    **A section this repository does not declare is refused.** The override file
    is addressed by section name, and a section written there without being
    added to :attr:`sections` would be read out of a version that never loaded
    it.

    **A column's reading carries the number of rows it covers, and that number
    is counted here.** A patch that adds rows carrying the mark moves it, which
    is the signal that somebody should read the new rows rather than assume the
    old reading reaches them. **The number is a ceiling, not an equality**: an
    older capture with fewer rows carrying the mark has no row the reading fails
    to reach, and refusing it would make every capture but the newest report the
    count as a problem.

    **A row's reading whose row no longer carries its name is refused**, the way
    `SpelunkingAmberRepo` refuses a tier whose upgrade stops naming a colour, and so is
    one addressing a mark the row's sentence has not got.

    **Four of these sections are stored the other way up**, and say so with
    ``transposed = true``. One of those is a list of *purposes* and each purpose
    is a whole table of sentences, so ``NinjaInfo[38]`` is the table and
    ``NinjaInfo[38][0]`` is a row of it. There is no column to key on, and a
    reading covers the purpose instead -- written ``index`` where an upright
    section writes ``column``, and counted against that purpose's own rows.

    Nothing here fills a mark in. :meth:`says` hands a consumer what each mark
    resolves to, and what a page does with the result -- including how it writes
    ``{`` -- is the page's business.
    """

    sections = (
        "SpelunkUpg",
        "SpelunkChapters",
        "SummonUPG",
        "UpgradeVault",
        "ArmoryUpg",
        "ArcaneUpg",
        "CompassUpg",
        "GrimoireUpg",
        "MineheadUPG",
        "BubbaUpg",
        "NinjaUpg",
        "GamingPalette",
        "ZenithMarket",
        "OrbletMarket",
        "MarketExoticInfo",
        "LegendTalents",
        "SushiUPG",
        "ResGridSquares",
        "ArtifactInfo",
        "JewelDesc",
        "DreamUpg",
        "PetUpgradeINFO",
        "CosmoUpgrades",
        "TowerInfo",
        "ShrineInfo",
        "AtomInfo",
        "CoralReef",
        "GuildBonuses",
        "MarketInfo",
        "TraitDescriptions",
        "HolesBuildings",
        "LampWishes",
        "Owlz",
        "GodsInfo",
        "GamingUpg",
        "AlchemyDescription",
        "TalentDescriptions",
        "StarQuests",
        "TaskShopDesc",
        "NinjaInfo",
        "Research",
        "Spelunky",
        "EmperorBon",
    )
    place = Place("Text")

    #: Sections stored the other way up, filled as the file is read. On the
    #: instance because it is a fact about the override file rather than about
    #: this repository, and the two would drift.
    _transposed: set[str]

    def build(self) -> None:
        self._transposed = set()
        for block in load("readouts").get("section", []):
            name = str(block["name"])
            # Per section, not all of them together. Content arrives in patches
            # and a capture from before one has no section for it; asking
            # `sections_present` about all thirty-six would turn one missing
            # section into thirty-six missing readings.
            if name in self.sections and not self.version.has_section(name):
                continue
            if name not in self.sections:
                self.version.problem(
                    f"readouts.toml has entries for {name!r}, which "
                    f"{type(self).__name__} does not declare in `sections`"
                )
                continue
            upright = not bool(block.get("transposed", False))
            if not upright:
                self._transposed.add(name)
            depth = int(block.get("depth", 1)) if upright else 2
            rows = dict(self._addressed(name, depth))
            if upright:
                self._columns(block, name, rows)
            else:
                self._purposes(block, name, rows)
            self._rows(block, name, rows, block.get("name_column"))

    def _addressed(self, name: str, depth: int) -> list[tuple[str, Any]]:
        """Every row of a section, by the address an entry writes it with.

        ``depth`` is how many indices it takes to reach a row. A flat section is
        a list of rows and a row's address is its position; a nested one --
        `SpelunkChapters` is seven chapters of bonuses, `TalentDescriptions` is
        680 talents of four lines each -- is a list of groups, and an address is
        ``group:position``, which is the shape those repositories key their own
        rows by.

        **A section keyed by name is addressed by that name**, not by a
        position. `NjEQ` and `EquipmentSets` are objects rather than arrays, and
        counting their entries would give an address that moves whenever the
        game adds one.

        What a row *is* differs again, and :func:`_cell` is where that is
        settled: most are a list of columns, and some -- `Research` holds a
        separate list of strings at every index -- are the text itself.

        **A transposed section is addressed at depth 2 whatever it declares**:
        a purpose and a position are the two indices it takes to reach one of
        its sentences. The caller settles that; here it is one more nested one.
        """
        found = _entries(self.section(name))
        if depth == 1:
            return found
        return [
            (f"{group}:{at}", row)
            for group, held in found
            for at, row in _entries(held)
        ]

    def _columns(
        self, block: dict[str, Any], name: str, rows: dict[str, list[Any]]
    ) -> None:
        """The readings that cover a whole column of a section."""
        for entry in block.get("reading", []):
            column = int(entry["column"])
            reading = self._reading(entry, f"readouts.toml {name}[{column}]")
            if reading is None:
                continue
            counted = sum(
                1 for row in rows.values() if reading.mark in _cell(row, column)
            )
            if counted > int(reading.covers):
                self.version.problem(
                    f"readouts.toml says {name}[{column}] carries "
                    f"{reading.mark!r} on {int(reading.covers)} row(s) and it is "
                    f"now on {counted}; the reading may not reach the new ones"
                )
                continue
            self._hold(f"{name}[{column}]", name, column, _counted(reading, counted))

    def _purposes(self, block: dict[str, Any], name: str, rows: dict[str, Any]) -> None:
        """The readings that cover a whole purpose of a transposed section.

        ``NinjaInfo[38]`` is a whole table of sentences and ``NinjaInfo[38][0]``
        is one of them, so **a column reading cannot reach it** -- column 33 is
        not a column of anything. A reading covers the purpose instead, and
        ``covers`` is counted inside that one purpose for the reason it is
        counted at all: a patch adding rows that carry the mark moves the
        number, and the reading is refused.
        """
        for entry in block.get("reading", []):
            index = str(entry["index"])
            reading = self._reading(entry, f"readouts.toml {name}[{index}]")
            if reading is None:
                continue
            counted = sum(
                mark == reading.mark
                for at, row in rows.items()
                if at.partition(":")[0] == index
                for mark, _at in marks.readings(_cell(row, 0))
            )
            if counted > int(reading.covers):
                self.version.problem(
                    f"readouts.toml says {name}[{index}] carries "
                    f"{reading.mark!r} {int(reading.covers)} time(s) and it is "
                    f"now {counted}; the reading may not reach the new ones"
                )
                continue
            self._hold(
                f"{name}[{index}]", name, 0, _counted(reading, counted), index
            )

    def _rows(
        self,
        block: dict[str, Any],
        name: str,
        rows: dict[str, list[Any]],
        at_name: Any,
    ) -> None:
        """The readings that belong to one row, overriding their column's."""
        for entry in block.get("readout", []):
            column = int(entry["column"])
            at = str(entry["row"])
            if "group" in entry:
                at = f"{entry['group']}:{at}"
            where = f"readouts.toml {name}[{at}][{column}]"
            row = rows.get(at)
            if row is None:
                self.version.problem(f"{where}: the section has no such row")
                continue
            reading = self._reading(entry, where)
            if reading is None:
                continue
            # The name before the sentence, and not the other way round. A
            # renumbered table fails both checks, and *the order has moved* is
            # the one that says what happened; *the sentence was rewritten*
            # sends a reader to the wrong table.
            named = despace(
                _cell(row, column if at_name is None else int(at_name))
            )
            if named != str(entry["named"]):
                self.version.problem(
                    f"{where}: readouts.toml calls it {str(entry['named'])!r} "
                    f"and it is now {named!r}; the section's order has moved"
                )
                continue
            occurrence = int(reading.occurrence)
            if (reading.mark, occurrence) not in marks.readings(_cell(row, column)):
                self.version.problem(
                    f"{where}: the row's text has no {occurrence}"
                    f"{'st' if occurrence == 1 else 'th'} {reading.mark!r}; the "
                    f"sentence has been rewritten"
                )
                continue
            self._hold(f"{name}[{at}][{column}]", name, column, reading, at, named)

    def _hold(
        self,
        at: str,
        section: str,
        column: int,
        reading: TextMarkReading,
        row: str = "",
        named: str = "",
    ) -> None:
        """Record one reading against its address, making the address if new."""
        held = self.get(at)
        if held is None:
            held = TextMarkReadout(
                at=at, section=section, column=column, row=row, named=named
            )
            self.add(at, held)
        held.readings.append(reading)

    def _reading(self, entry: dict[str, Any], where: str) -> TextMarkReading | None:
        """One well-formed entry, or ``None`` with the reason recorded.

        About the entry only. Whether it still describes the rows it names is
        the caller's question, and asking it here would report a typo as the
        game having moved.
        """
        mark = str(entry["mark"])
        given = [key for key in VERDICTS if str(entry.get(key, ""))]
        if mark not in marks.VOCABULARY:
            self.version.problem(f"{where}: {mark!r} is not one of the game's marks")
            return None
        if len(given) != 1:
            self.version.problem(
                f"{where} {mark}: an entry carries exactly one of "
                f"{', '.join(VERDICTS)}, and this one carries {len(given)}"
            )
            return None
        verdict = VERDICTS[given[0]]
        if verdict is MarkVerdict.Says and not marks.VOCABULARY[mark].sayable:
            self.version.problem(
                f"{where} {mark}: {mark!r} is {marks.VOCABULARY[mark].stands_for} "
                f"and no page can carry one"
            )
            return None
        if not str(entry.get("from", "")):
            self.version.problem(f"{where} {mark}: no evidence quoted")
            return None
        return TextMarkReading(
            mark=mark,
            verdict=verdict,
            value=str(entry[given[0]]),
            source=str(entry["from"]),
            occurrence=int(entry.get("occurrence", 0)),
            covers=int(entry.get("covers", 0)),
        )

    def says(self, section: str, column: int, at: str) -> dict[tuple[str, int], str]:
        """What each mark of one row's text resolves to.

        Keyed the way `core.bonuses.marks` addresses a readout. A row's own
        reading wins over its column's; a mark settled as unsayable is
        **absent**, so it renders exactly as a mark nobody has looked at does.
        The difference between those two is recorded here and is not something a
        page prints differently.

        A `Presentation` or `NotAMark` mark resolves to itself: the first is the
        page's to write, as ``{`` is, and the second was never a substitution.
        """
        found: dict[tuple[str, int], str] = {}
        # Addressed by purpose where the section is transposed and by column
        # where it is not: with `column` 0 and a purpose 0 the two would
        # otherwise collide on `EmperorBon[0]`.
        over = at.partition(":")[0] if section in self._transposed else str(column)
        column_wide = self.get(f"{section}[{over}]")
        if column_wide is not None:
            text = self._text(section, column, at)
            for one in column_wide.readings:
                for mark, occurrence in marks.readings(text):
                    if mark == one.mark:
                        found.update(_resolved(one, occurrence))
        held = self.get(f"{section}[{at}][{column}]")
        for one in held.readings if held else []:
            found.update(_resolved(one, int(one.occurrence)))
        return found

    def _text(self, section: str, column: int, at: str) -> str:
        """One row's text, by the address an entry writes it with."""
        held: Any = self.section(section)
        for step in at.split(":"):
            found = dict(_entries(held))
            if step not in found:
                return ""
            held = found[step]
        return _cell(held, column)


def _entries(held: Any) -> list[tuple[str, Any]]:
    """One level of a section, as ``(address, value)``.

    An array is addressed by position and an object by its own key, which is
    what the game gives it. A section that is neither has no rows to address and
    comes back empty rather than raising: the reading that named it is refused
    above, where the message can say which section and which entry.
    """
    if isinstance(held, dict):
        return [(str(key), value) for key, value in held.items()]
    if isinstance(held, list):
        return [(str(at), value) for at, value in enumerate(held)]
    return []


def _cell(row: Any, column: int) -> str:
    """The text of one row, whether or not the row has columns.

    Most of the game's sections are rows of columns and the text is one of them.
    A few are not: `Research` holds a separate list at every index and each
    entry of that list is a whole sentence, so the row **is** the text and there
    is no column to pick. Asking for one anyway would index a character.
    """
    if not isinstance(row, list):
        return str(row)
    return str(row[column]) if column < len(row) else ""


def _resolved(reading: TextMarkReading, at: int) -> dict[tuple[str, int], str]:
    """One reading as the substitution it makes, or nothing where it makes none."""
    if reading.verdict is MarkVerdict.Says:
        return {(reading.mark, at): reading.value}
    if reading.verdict in KEPT:
        return {(reading.mark, at): reading.mark}
    return {}


def _counted(reading: TextMarkReading, counted: int) -> TextMarkReading:
    """A column or purpose reading as this capture holds it.

    The declaration's `covers` is the newest capture's count and a ceiling on
    every other; what a held reading carries is how many rows *this* capture
    has, so an older capture does not claim rows it never shipped.
    """
    return reading.model_copy(update={"covers": counted})
