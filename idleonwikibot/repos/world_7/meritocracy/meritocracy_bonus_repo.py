"""Multi Meritocracy's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.meritocracy.meritocracy_bonus import MeritocracyBonus
from idleonwikibot.overrides.constants.world_7.meritocracy import WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `NinjaInfo` holding the bonuses, three values to a bonus.
BONUSES = section_index("NinjaInfo", "MeritocBonusz")


class MeritocracyBonusRepo(Repository[MeritocracyBonus]):
    """`NinjaInfo[41]`, cut into triples and keyed by the triple's index.

    A length that is not a multiple of three is reported and the partial triple
    dropped, for the reason `BallotBonusRepo` gives.
    """

    sections = ("NinjaInfo",)
    ninja_info_lists = Section(Texts, "NinjaInfo")
    place = Place("Meritocracy")

    def build(self) -> None:
        entries = values_by_position(self.ninja_info_lists)
        if len(entries) <= BONUSES:
            self.version.problem(f"NinjaInfo has no entry {BONUSES}")
            return
        flat = entries[BONUSES]
        if len(flat) % WIDTH:
            self.version.problem(
                f"NinjaInfo[{BONUSES}] holds {len(flat)} values, not a whole "
                f"number of {WIDTH}-value bonuses"
            )
        for index in range(len(flat) // WIDTH):
            row = flat[WIDTH * index : WIDTH * (index + 1)]
            try:
                entry = MeritocracyBonus.from_row(row, index=index)
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{BONUSES}] bonus {index}: {error}")
                continue
            self.add(str(index), entry)
