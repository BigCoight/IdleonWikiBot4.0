"""The game's equipment sets, and which items are in them."""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.items.equipment_sets.item_set import ItemSet
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: The section lists a set's members in three groups, in this order, and writes
#: ``none`` where a set has none of that kind. Amarok is four pieces of armour
#: and nothing else; Kattlekruk has armour and weapons but no tools.
SLOTS = ("Armour", "Tool", "Weapon")

#: What the game writes where a group is empty. Not an item id.
EMPTY = "none"

#: The set's own row, after the three groups: tools needed, weapons needed,
#: the bonus, and the effect twice. The two effects say the same words and
#: differ only in where they break the line.
#:
#: The game's set screen prints ``*2_Tools`` from the first entry and counts
#: the worn tools against it, and requires one weapon from the weapon group
#: where the second is above 0. Its parts total is the armour plus both.
DETAIL = section_column(3)
TOOLS_NEEDED = section_column(0)
WEAPONS_NEEDED = section_column(1)
BONUS = section_column(2)
EFFECT = section_column(4)


class EquipmentSetMemberRepo(Repository[ItemSet]):
    """Every membership of the game's 19 equipment sets: 192 rows over 189 items.

    **Read from `EquipmentSets`, which is the game's own table.** What stood here
    before grouped items by the first word of their display name, four sharing
    one being taken for a set -- and the model beside it said so, reasoning that
    the wiki showed a looser grouping than the game's. It does not: the wiki's
    19 sets and its hand-written list of set effects are a transcription of this
    section, and the grouping invented `Green`, `Wooden` and 30 more that the
    game has never had.

    **Keyed by set and item together.** Two items are in more than one set, so
    the item alone cannot address a row.
    """

    sets = KeyedSection(TextRows, "EquipmentSets")
    place = Place("Equipment Sets")
    #: The keys are pairs rather than item ids, so `names_from` has nothing to
    #: resolve; `ItemSet.display_name` is filled from the item where a caller
    #: wants it.
    keys_are = NameSource.ITEM

    def build(self) -> None:
        for raw, held in self.sets.items():
            groups = held.values
            name = self._set_name(str(raw))
            if len(groups) <= DETAIL:
                self.version.problem(
                    f"EquipmentSets[{raw!r}] has {len(groups)} group(s); "
                    f"expected three of members and one of detail"
                )
                continue
            detail = groups[DETAIL]
            members = sum(
                1
                for group in groups[:DETAIL]
                for one in group
                if str(one) != EMPTY
            )
            for slot, group in zip(SLOTS, groups[:DETAIL], strict=True):
                for one in group:
                    item = str(one)
                    if item == EMPTY:
                        continue
                    self.add(
                        f"{name}:{item}",
                        ItemSet(
                            key=f"{name}:{item}",
                            item=item,
                            set_name=name,
                            slot=slot,
                            members=members,
                            tools_needed=self._number(detail, TOOLS_NEEDED),
                            weapons_needed=self._number(detail, WEAPONS_NEEDED),
                            bonus=self._number(detail, BONUS),
                            effect=self._said(detail, EFFECT),
                        ),
                    )

    def for_item(self, internal_name: str) -> list[ItemSet]:
        """Every set the item is in, in the order the section lists them."""
        return [one for _key, one in self.items() if one.item == internal_name]

    @staticmethod
    def _set_name(raw: str) -> str:
        """``COPPER_SET`` as the wiki writes it, ``Copper``."""
        return raw.removesuffix("_SET").title()

    def _number(self, detail: list[Any], at: int) -> float:
        if at >= len(detail):
            return 0
        try:
            return float(str(detail[at]))
        except ValueError:
            self.version.problem(f"EquipmentSets detail[{at}] is {detail[at]!r}")
            return 0

    @staticmethod
    def _said(detail: list[Any], at: int) -> str:
        """The effect as a sentence, with the game's own marks left in.

        The section writes it twice, breaking the line in two different places
        for two different widths. Both say the same words -- checked on all 19 --
        so the breaks and the underscores come out and either will do.
        """
        if at >= len(detail):
            return ""
        return re.sub(r"\s+", " ", str(detail[at]).replace("|", " ").replace("_", " ")).strip()
