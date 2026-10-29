"""Mr Minehead's Depth Charge opponents."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.minehead.minehead_opponent import MineheadOpponent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Research` describing the opponents. `ORDER` maps a position
#: in the fight order to an opponent id, and `NAMES` is indexed by that id; the
#: other four are indexed by the position.
ORDER, NAMES, ORDINALS, TITLES, BONUSES, AMOUNTS = section_indexes(
    "Research",
    "MineheadID",
    "MineheadOpponentNames",
    "MineheadOpponentOrdinals",
    "MineheadOpponentTitles",
    "MineheadOpponentBonuses",
    "BonusQTY",
)

#: The entries indexed by position, beside `ORDER`, for the length check.
BY_POSITION = (ORDINALS, TITLES, BONUSES, AMOUNTS)


class MineheadOpponentRepo(Repository[MineheadOpponent]):
    """`Research` at six entries, keyed by the opponent's place in the fight.

    **Lists out of step would pair an opponent with another's bonus**, which is
    a wrong fact rather than a missing one, so an entry shorter than the order
    is reported and only the positions every entry reaches are read. An order
    naming an id past the end of the names is reported for that position.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Minehead")

    def build(self) -> None:
        section = values_by_position(self.research_lists)
        if len(section) <= max(ORDER, NAMES, *BY_POSITION):
            self.version.problem(
                f"Research has {len(section)} entries; the Minehead opponents "
                f"reach entry {max(ORDER, NAMES, *BY_POSITION)}. The list's layout "
                f"may have changed."
            )
            return

        order, names = section[ORDER], section[NAMES]
        reach = len(order)
        for entry in BY_POSITION:
            if len(section[entry]) != len(order):
                self.version.problem(
                    f"Research[{entry}] holds {len(section[entry])} values and "
                    f"Research[{ORDER}] {len(order)} positions; reading them "
                    f"together would pair an opponent with another's value"
                )
                reach = min(reach, len(section[entry]))

        for position in range(reach):
            try:
                which = int(str(order[position]))
                opponent = MineheadOpponent(
                    position=position,
                    opponent_id=which,
                    name=names[which],
                    ordinal=section[ORDINALS][position],
                    title=section[TITLES][position],
                    bonus=section[BONUSES][position],
                    bonus_amount=number_of(section[AMOUNTS][position]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Research[{ORDER}] position {position}: {error}")
                continue
            self.add(str(position), opponent)
