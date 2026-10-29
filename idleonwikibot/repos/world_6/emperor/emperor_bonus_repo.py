"""The Emperor's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.emperor.emperor_bonus import EmperorBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The three parallel lists the section holds, in order.
TEXT, VALUE, ORDER = section_indexes(
    "EmperorBon", "EmperorBonusTexts", "EmperorBonusValues", "EmperorBonusOrder"
)


class EmperorBonusRepo(Repository[EmperorBonus]):
    """`EmperorBon`, keyed by the id the game's own rule accumulates into.

    The section is three lists, not rows, so a bonus is assembled from the
    *n*th entry of the first two and every position of the third that names it.

    The pairing is the game's own, not an inference from the lengths: its rule
    reads ``EmperorBon[2][n]`` to get a bonus id and then adds
    ``EmperorBon[1][id]`` to that bonus's running total.

    A position in the third list naming an id the first two do not have is
    reported rather than dropped: it would be a bonus the game grants and this
    table cannot describe.
    """

    bonus_lists = Section(Texts, "EmperorBon")
    place = Place("Emperor")

    def build(self) -> None:
        lists = self.bonus_lists
        if len(lists) != ORDER + 1:
            self.version.problem(
                f"EmperorBon holds {len(lists)} list(s); it is text, value and "
                f"order, which is {ORDER + 1}"
            )
            return
        texts, values, order = lists[TEXT].values, lists[VALUE].values, lists[ORDER].values
        if len(texts) != len(values):
            self.version.problem(
                f"EmperorBon has {len(texts)} bonus text(s) against "
                f"{len(values)} value(s); the two lists are read side by side"
            )
            return
        awarded: dict[int, list[int]] = {index: [] for index in range(len(texts))}
        for position, raw in enumerate(order):
            identifier = int(float(raw))
            if identifier not in awarded:
                self.version.problem(
                    f"EmperorBon[{ORDER}][{position}] grants bonus "
                    f"{identifier}, which the text and value lists do not have"
                )
                continue
            awarded[identifier].append(position)
        for identifier, text in enumerate(texts):
            self.add(
                str(identifier),
                EmperorBonus.model_validate({
                    "id": identifier,
                    "bonus": str(text),
                    "value": values[identifier],
                    "awarded_at": awarded[identifier],
                }),
            )
