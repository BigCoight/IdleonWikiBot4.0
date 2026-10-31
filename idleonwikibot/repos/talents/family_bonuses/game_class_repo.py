"""The playable classes."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures, Texts, values_of
from idleonwikibot.models.talents.family_bonuses.game_class import GameClass
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The game's word for "no choice here", in the promotion table.
NONE = "Na"


class GameClassRepo(Repository[GameClass]):
    """Four class tables, joined by class id and keyed by the class's name.

    `ClassFamilyBonuses`, `ClassAccountBonus` and `ClassPromotionChoices` are
    each 42 long and **share their index with `ClassNames`**: the game reads all
    four with the character's class id. `ClassNames[7]` is `WARRIOR`,
    `ClassFamilyBonuses[7]` is `+{_TOTAL_STR` and `ClassPromotionChoices[7]` is
    `8, 9` -- `BARBARIAN` and `SQUIRE`. Pairing entry *i* with `ClassNames[i+1]`
    looks right on the first rows, because entry 0 is not a class, and attaches
    every bonus to the next class.

    `ClassNames[0]` is `0`, the id no character has. It keeps its place in the
    ordered view and takes no key. `ClassNames` runs on past the classes into
    the skill names; those have no row in the other three tables and no entry
    here.

    `ClassFamilyBonusDISPorder` is the order the Family screen lists bonuses
    in, as class ids.

    The family table's seven columns are the bonus text and the two curves
    that fill its `{` and `}`.
    """

    sections = (
        "ClassFamilyBonuses",
        "ClassAccountBonus",
        "ClassPromotionChoices",
        "ClassNames",
        "ClassFamilyBonusDISPorder",
    )
    family_rows = Section(Texts, "ClassFamilyBonuses")
    account_rows = Section(Texts, "ClassAccountBonus")
    promotion_rows = Section(Texts, "ClassPromotionChoices")
    class_names = Section(Texts, "ClassNames", one=True)
    display_order = Section(Figures, "ClassFamilyBonusDISPorder", one=True)
    columns_from = "ClassFamilyBonuses"
    place = Place("Family Bonuses")

    def build(self) -> None:
        family = values_of(self.family_rows)
        account = values_of(self.account_rows)
        promotions = values_of(self.promotion_rows)
        names = self.class_names.values
        order = self._display_order(len(family))

        if not len(family) == len(account) == len(promotions):
            self.version.problem(
                f"The class tables are not in step: ClassFamilyBonuses has "
                f"{len(family)}, ClassAccountBonus {len(account)} and "
                f"ClassPromotionChoices {len(promotions)}"
            )
        if len(names) < len(family):
            self.version.problem(
                f"ClassNames holds {len(names)} entries, too few to name "
                f"{len(family)} classes"
            )

        for index, row in enumerate(family):
            if index >= len(names):
                continue
            paid: list[str | int] = list(account[index]) if index < len(account) else ["", 0]
            entry = GameClass.from_row(
                row,
                index=index,
                name=names[index],
                account_bonus=str(paid[0]) if paid else '',
                account_bonus_level=paid[1] if len(paid) > 1 else 0,
                promotions=_promotions(promotions[index] if index < len(promotions) else []),
                family_bonus_order=order.get(index),
            )
            name = str(entry.name)
            if name.isdigit():
                self.append(entry)
            else:
                self.add(name, entry)

    def _display_order(self, classes: int) -> dict[int, int]:
        """Class id to its place on the Family screen.

        An id past the end of the class tables is reported, not placed: the
        screen would index a row that is not there.
        """
        order: dict[int, int] = {}
        for position, raw in enumerate(self.display_order.values):
            try:
                which = int(raw)
            except (TypeError, ValueError):
                which = -1
            if not 0 <= which < classes:
                self.version.problem(
                    f"ClassFamilyBonusDISPorder[{position}] is {raw!r}, which is "
                    f"not a class id"
                )
                continue
            order[which] = position
        return order


def _promotions(entry: list[str]) -> list[int]:
    """The classes this one becomes, with the game's `Na` read as none."""
    return [int(one) for one in entry if str(one) != NONE and str(one).isdigit()]
