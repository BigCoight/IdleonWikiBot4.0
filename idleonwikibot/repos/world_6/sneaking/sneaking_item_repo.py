"""Ninja equipment."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.world_6.sneaking.sneaking_charm_rule import SNEAKING_CHARM_RULE
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_6.sneaking.ninja_item_kind import NinjaItemKind
from idleonwikibot.models.world_6.sneaking.sneaking_item import (
    FOR_KIND,
    SHORT_ROW,
    SneakingGemstone,
    SneakingItem,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The `RANDOlist` entry holding each gemstone's bonus text, in gemstone order.
GEMSTONE_BONUSES = "ninja_upgrade_bonus_desc"


class SneakingItemRepo(Repository[SneakingItem]):
    """`NjEQ`, keyed by the internal name the game also names its picture with.

    The section is a mapping rather than a list, and its keys are the ids the
    save and the rest of the ninja code hold, so they are read rather than
    counted.

    **Rows come five or six columns wide.** A five-wide row is padded to six so
    that a model reading column 5 finds nothing there rather than the row being
    refused; anything shorter has lost a column the game used to ship rather
    than one it never had.

    **The row's kind decides which model reads it**, because the columns do not
    mean the same thing across kinds. A kind the game adds later has no model
    and is recorded as a problem rather than read as the base: reading a row at
    another kind's columns produces a row that validates and is wrong.
    """

    sections = ("NjEQ",)
    columns_from = "NjEQ"
    place = Place("Sneaking")

    def build(self) -> None:
        rows: Any = self.section()
        if not isinstance(rows, dict):
            self.version.problem(
                f"NjEQ is a {type(rows).__name__}, not the id-to-row mapping "
                f"this repository reads"
            )
            return
        bonuses = self._gemstone_bonuses()
        for key, raw in rows.items():
            row = list(raw)
            if len(row) == SHORT_ROW:
                row.append(None)
            kind = self._kind_of(str(key), row)
            if kind is None:
                continue
            try:
                extra = {"bonus": bonuses[str(key)]} if str(key) in bonuses else {}
                item = FOR_KIND[kind].from_row(
                    row, internal_name=str(key), kind=kind, **extra
                )
            except ValueError as error:
                self.version.problem(f"NjEQ[{key}]: {error}")
                continue
            self.add(str(key), item)
        self._gem_curves()

    def _gem_curves(self) -> None:
        """Each gemstone's ``base + scale × n ÷ (half + n)`` for ``n`` collected
        (``Ninja("GemstoneBonus")``), its half from the sneaking rules."""
        rules = self.fact(SNEAKING_CHARM_RULE)
        if rules is None:
            return
        for one in self.as_list:
            if isinstance(one, SneakingGemstone):
                one.bonus_curve = LevelCurve.decayed(one.scale, float(rules.gem_half), one.base_value)

    def _gemstone_bonuses(self) -> dict[str, str]:
        """Gemstone `NjGem<n>` to its bonus text, entry `n` of the list."""
        found = listed(self, GEMSTONE_BONUSES) or []
        return {f"NjGem{number}": text for number, text in enumerate(found)}

    def _kind_of(self, key: str, row: list[Any]) -> NinjaItemKind | None:
        """The row's kind, or nothing with a problem recorded."""
        try:
            return KINDS[int(str(row[0]))]
        except (IndexError, KeyError, ValueError):
            self.version.problem(
                f"NjEQ[{key}]: first column is {row[0]!r}, which is not one of "
                f"the {len(KINDS)} kinds this table has"
            )
            return None


#: The kinds in the order the game numbers them. Positional because the column
#: is a number and nothing in the data spells the kind out -- so a kind added in
#: the middle would renumber the rest, which is why an unknown number is a
#: problem rather than a fall-through.
KINDS: dict[int, NinjaItemKind] = {
    0: NinjaItemKind.Hat,
    1: NinjaItemKind.Hand,
    2: NinjaItemKind.Charm,
    3: NinjaItemKind.PristineCharm,
    4: NinjaItemKind.Gemstone,
    5: NinjaItemKind.Symbol,
}
