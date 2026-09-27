"""The two RANDOlist sections, with their names checked rather than assumed.

``RANDOlist`` is 115 unlabelled arrays and ``RandoListo2`` a further 15, both
whose meaning is purely positional. **Names carried as a positional list in code
fail silently**: the game inserts a list, every later name points one entry to
the left, and the wrong data is published under the right label.

Here the names live in ``overrides/tables/`` -- one file per section, named by
the repository names -- alongside a sample of the contents they were
assigned to, and every name is verified on load. When an entry no longer matches
its sample the repository searches for where that content went and says so,
which turns a silent mislabelling into a fixable message.

Matching is on overlap, not equality: between 2.35 and 1.19 sixteen lists had
their contents edited in place while staying put, so an exact check would cry wolf
on every patch.
"""

from __future__ import annotations

import typing
from typing import Any

from idleonwikibot.models.misc.boss_line import BossLine
from idleonwikibot.models.misc.forge_upgrade import ForgeUpgrade
from idleonwikibot.models.misc.pen_pals_bonus import PenPalsBonus
from idleonwikibot.models.misc.rando_list import RandoList
from idleonwikibot.models.misc.sneak_mastery import SneakMastery
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load

#: Fraction of an entry's recorded sample that must still be present for the name
#: to be considered correct. Two of three elements surviving is a normal patch;
#: none surviving means the entry moved.
MATCH_THRESHOLD = 0.5

#: The entries read as rows below, by their names in `overrides/tables/randolist.toml`.
FORGE_MAX_LEVELS = "max_lv_forge_upgrades"
PEN_PALS = "qty_of_trapping_minigame_bonus"
SNEAK_MASTERY = "ninja_knowledge_desc"
#: The Massive Troll's three line lists, in the order the fight uses them.
TROLL_LINES = ("troll_boss_openers", "troll_minigames", "troll_dying")
#: The speaker the game passes to its dialogue box for those lines.
TROLL = "Massive_Troll"

#: A Pen Pals bonus is earned at `PEN_PALS_STEP * (index + 1)` points.
PEN_PALS_STEP = 25


class RandoListRepo(Repository[RandoList]):
    """Named access to the game's positional list-of-lists.

    The game ships two of these and they are the same problem twice, so the
    section and the file naming it are class attributes rather than literals: a
    second section needs a subclass and its own override file, and nothing else.
    """

    sections = ("RANDOlist",)
    category = "Misc"

    #: Override stem holding this section's names. One file per section, because
    #: the names are unrelated and a single file would make an index ambiguous.
    names_override: typing.ClassVar[str] = "randolist"

    def build(self) -> None:
        rows: list[list[str]] = self.section()
        names = self._names()

        for index, elements in enumerate(rows):
            name = names.get(index, {}).get("name", "")
            entry = RandoList(
                index=index, name=name, elements=[str(x) for x in elements]
            )
            # Unnamed entries have no key worth using, but must keep their slot in
            # the ordered view because the game indexes into this array.
            if name:
                self.add(name, entry)
            else:
                self.append(entry)

        self._verify(rows, names)

    @property
    def section_name(self) -> str:
        """The section this repository names, for the messages a person reads."""
        return next(iter(self.sections))

    def _names(self) -> dict[int, dict[str, Any]]:
        entries = load(self.names_override).get("entry", [])
        return {int(entry["index"]): entry for entry in entries}

    def _verify(self, rows: list[list[str]], names: dict[int, dict[str, Any]]) -> None:
        """Check every named entry still holds the contents it was named for."""
        for index, entry in sorted(names.items()):
            sample = [str(x) for x in entry.get("sample", [])]
            name = entry["name"]
            # Some entries -- the patch notes, for one -- are rewritten in full
            # every release, so there is nothing stable to check against.
            if not sample or entry.get("volatile"):
                continue
            if index < len(rows) and _overlap(sample, rows[index]) >= MATCH_THRESHOLD:
                continue

            moved_to = _find(sample, rows)
            if moved_to is None:
                self.version.problem(
                    f"{self.section_name} entry {name!r} (index {index}) no longer "
                    f"matches its recorded sample {sample} and was not found "
                    f"elsewhere. It may have been removed; check "
                    f"overrides/tables/{self.names_override}.toml."
                )
            else:
                self.version.problem(
                    f"{self.section_name} entry {name!r} moved from index {index} to "
                    f"{moved_to}. Every name at or after {index} is now wrong. "
                    f"Update overrides/tables/{self.names_override}.toml."
                )

    # ------------------------------------------------------------------
    # Convenience
    # ------------------------------------------------------------------

    def elements(self, name: str) -> list[str]:
        """The elements of a named list.

        Raises:
            KeyError: If no entry carries that name.
        """
        return self.require(name).elements

    def unnamed(self) -> list[RandoList]:
        """Entries nobody has identified yet, for whoever wants to name them."""
        return [entry for entry in self.as_list if not entry.is_named]

    # ------------------------------------------------------------------
    # Entries read as rows
    #
    # Each reads a named entry, so an entry that moved fails on its name in
    # `_verify` rather than handing back its neighbour's values. They raise
    # `KeyError` on a section that does not carry the name -- `RandoListo2`
    # carries none of them.
    # ------------------------------------------------------------------

    def forge_upgrades(self) -> list[ForgeUpgrade]:
        """`RANDOlist[42]`: each forge upgrade's maximum level."""
        return [
            ForgeUpgrade(index=index, max_level=int(value))
            for index, value in enumerate(self.elements(FORGE_MAX_LEVELS))
        ]

    def pen_pals_bonuses(self) -> list[PenPalsBonus]:
        """`RANDOlist[59]`: each Pen Pals bonus and the score that earns it."""
        return [
            PenPalsBonus(
                index=index, score=PEN_PALS_STEP * (index + 1), amount=float(value)
            )
            for index, value in enumerate(self.elements(PEN_PALS))
        ]

    def sneak_masteries(self) -> list[SneakMastery]:
        """`RANDOlist[101]`: the line each Sneak Mastery rank shows."""
        return [
            SneakMastery(rank=index + 1, bonus=text)
            for index, text in enumerate(self.elements(SNEAK_MASTERY))
        ]

    def troll_lines(self) -> list[BossLine]:
        """`RANDOlist[73..75]`: the Massive Troll's lines, list by list.

        An empty string is no line and is left out; the lines around it keep
        their positions.
        """
        return [
            BossLine(boss=TROLL, group=group, index=index, text=text)
            for group in TROLL_LINES
            for index, text in enumerate(self.elements(group))
            if text
        ]


def _overlap(sample: list[str], elements: list[str]) -> float:
    """How much of ``sample`` is still present, as a fraction."""
    if not sample:
        return 1.0
    present = set(elements)
    return sum(1 for item in sample if item in present) / len(sample)


def _find(sample: list[str], rows: list[list[str]]) -> int | None:
    """The index whose contents best match ``sample``, if any does."""
    best_index, best_score = None, MATCH_THRESHOLD
    for index, elements in enumerate(rows):
        score = _overlap(sample, elements)
        if score > best_score:
            best_index, best_score = index, score
    return best_index
