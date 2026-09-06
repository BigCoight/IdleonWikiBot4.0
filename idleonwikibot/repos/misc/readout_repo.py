"""What a mark in a description stands for, checked against the game's rows."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.bonuses import marks
from idleonwikibot.models.misc.readout import MarkReading, Readout
from idleonwikibot.models.types import despace
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load


class ReadoutRepo(Repository[Readout]):
    """The readings of the game's substitution marks, one row at a time.

    A description leaves a mark where the running game puts a number, and what
    a mark stands for is a property of the section rather than of the mark:
    ``}`` is a second per-level value in `TalentDescriptions`, the target in
    `StarQuests`, a multiplier in `NinjaInfo`, and in `TaskShopDesc` it is a
    **name** and not a number at all. So the readings are written down one row
    at a time in `overrides/tables/readouts.toml`, and this repository is where
    each one is checked against the row it claims to be about.

    **A section this repository does not declare is refused.** The override file
    is addressed by section name, and a section added there without being added
    to :attr:`sections` would be read out of a version that never loaded it.

    **An entry whose row no longer carries its name is refused**, the way
    `AmberRepo` refuses a tier whose upgrade stops naming a colour. The game
    inserts rows mid-table; an entry that carried only the row number would go
    on publishing upgrade 38's reading against whatever now sits at 38.

    **An entry addressing a mark the row has not got is refused too.** That is
    the other half of the same check: a patch that rewrites a sentence and drops
    a ``$`` leaves an entry pointing at nothing, and a stale reading is worse
    than none.

    Nothing here fills a mark in. :meth:`says` hands a consumer the expressions,
    and what a page does with them -- including how it writes ``{`` -- is the
    page's business.
    """

    sections = ("SpelunkUpg",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        for block in load("readouts").get("section", []):
            name = str(block["name"])
            if name not in self.sections:
                self.version.problem(
                    f"readouts.toml has entries for {name!r}, which "
                    f"{type(self).__name__} does not declare in `sections`"
                )
                continue
            self._section(block, name)

    def _section(self, block: dict[str, Any], name: str) -> None:
        """Every entry for one section, grouped into a row apiece."""
        rows = list(self.section(name))
        at_name = int(block["name_column"])
        at_text = int(block["text_column"])
        found: dict[int, Readout] = {}
        for entry in block.get("readout", []):
            row = int(entry["row"])
            if row >= len(rows):
                self.version.problem(
                    f"readouts.toml addresses {name} row {row} and the section "
                    f"holds {len(rows)}"
                )
                continue
            reading = self._reading(entry, name)
            if reading is None:
                continue
            # The name before the sentence, and not the other way round. A
            # renumbered shop fails both checks, and *the order has moved* is
            # the one that says what happened; *the sentence was rewritten*
            # sends a reader to the wrong table.
            named = despace(str(rows[row][at_name]))
            if named != str(entry["named"]):
                self.version.problem(
                    f"readouts.toml calls {name} row {row} "
                    f"{str(entry['named'])!r} and it is now {named!r}; the "
                    f"section's order has moved"
                )
                continue
            at = int(reading.occurrence)
            if (reading.mark, at) not in marks.readings(str(rows[row][at_text])):
                self.version.problem(
                    f"readouts.toml {name} row {row} {reading.mark}: the row's "
                    f"description has no {at}{'st' if at == 1 else 'th'} "
                    f"{reading.mark!r}; the sentence has been rewritten"
                )
                continue
            held = found.get(row)
            if held is None:
                held = Readout(section=name, row=row, named=named)
                found[row] = held
                self.add(f"{name} {row}", held)
            held.readings.append(reading)

    def _reading(self, entry: dict[str, Any], name: str) -> MarkReading | None:
        """One well-formed entry, or ``None`` with the reason recorded.

        About the entry only. Whether it still describes the row it names is
        the caller's question, and asking it here would report a typo as the
        game having moved.
        """
        where = f"readouts.toml {name} row {entry['row']} {entry['mark']}"
        mark = str(entry["mark"])
        says, unsayable = str(entry.get("says", "")), str(entry.get("unsayable", ""))
        if mark not in marks.VOCABULARY:
            self.version.problem(f"{where}: {mark!r} is not one of the game's marks")
            return None
        if bool(says) == bool(unsayable):
            self.version.problem(
                f"{where}: an entry says what the mark is worth or why it cannot "
                f"be said, and not both or neither"
            )
            return None
        if says and not marks.VOCABULARY[mark].sayable:
            self.version.problem(
                f"{where}: {mark!r} is {marks.VOCABULARY[mark].stands_for} and no "
                f"page can carry one"
            )
            return None
        if not str(entry.get("from", "")):
            self.version.problem(f"{where}: no bundle expression quoted")
            return None
        return MarkReading(
            mark=mark,
            occurrence=int(entry.get("occurrence", 1)),
            says=says,
            unsayable=unsayable,
            source=str(entry["from"]),
        )

    def says(self, section: str, row: int) -> dict[tuple[str, int], str]:
        """What a page can fill each mark of one row with.

        Keyed the way `core.bonuses.marks` addresses a readout. **Only the
        sayable ones are in it**: a mark settled as unsayable is absent, so it
        renders exactly as a mark nobody has looked at does. The difference
        between those two is recorded here and is not something a page should
        print differently.
        """
        held = self.get(f"{section} {row}")
        if held is None:
            return {}
        return {
            (one.mark, int(one.occurrence)): one.says
            for one in held.readings
            if one.says
        }
