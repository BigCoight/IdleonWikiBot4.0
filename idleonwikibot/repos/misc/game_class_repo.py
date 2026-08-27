"""The playable classes."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.game_class import GameClass
from idleonwikibot.repos.base import Repository

#: `ClassNames` opens with an entry that is not a class -- the game writes `0`
#: -- so every other table is one behind it.
NAME_OFFSET = 1

#: The game's word for "no choice here", in the promotion table.
NONE = "Na"


class GameClassRepo(Repository[GameClass]):
    """Four class tables, joined by position and keyed by the class's name.

    None of the four was read by anything before. `ClassFamilyBonuses`,
    `ClassAccountBonus` and `ClassPromotionChoices` are each 42 long and line up
    with `ClassNames` from its second entry -- checked by reading the rows, not
    by trusting the lengths: entry 2 is `MAESTRO`, whose family bonus is
    `+{_TOTAL_LUK` and whose promotion choice is class 3.

    Six of the family table's seven columns have no name anybody has worked out,
    so they keep neutral ones and are asked about.
    """

    sections = (
        "ClassFamilyBonuses",
        "ClassAccountBonus",
        "ClassPromotionChoices",
        "ClassNames",
    )
    columns_from = "ClassFamilyBonuses"
    category = "Misc"

    def build(self) -> None:
        family = self.section("ClassFamilyBonuses")
        account = self.section("ClassAccountBonus")
        promotions = self.section("ClassPromotionChoices")
        names = self.section("ClassNames")

        if not len(family) == len(account) == len(promotions):
            self.version.problem(
                f"The class tables are not in step: ClassFamilyBonuses has "
                f"{len(family)}, ClassAccountBonus {len(account)} and "
                f"ClassPromotionChoices {len(promotions)}"
            )
        if len(names) < len(family) + NAME_OFFSET:
            self.version.problem(
                f"ClassNames holds {len(names)} entries, too few to name "
                f"{len(family)} classes from offset {NAME_OFFSET}"
            )

        for index, row in enumerate(family):
            at = index + NAME_OFFSET
            if at >= len(names):
                continue
            name = str(names[at]).replace("_", " ").strip()
            paid: Any = account[index] if index < len(account) else ["", 0]
            self.add(
                name,
                GameClass(
                    index=index,
                    name=names[at],
                    family_bonus=row[0],
                    x1=row[1],
                    x2=row[2],
                    family_scaling=row[3],
                    x3=row[4],
                    x4=row[5],
                    x5=row[6],
                    account_bonus=str(paid[0]) if paid else "",
                    account_bonus_level=paid[1] if len(paid) > 1 else 0,
                    promotions=_promotions(
                        promotions[index] if index < len(promotions) else []
                    ),
                ),
            )


def _promotions(entry: Any) -> list[int]:
    """The classes this one becomes, with the game's `Na` read as none."""
    return [int(one) for one in entry if str(one) != NONE and str(one).isdigit()]
