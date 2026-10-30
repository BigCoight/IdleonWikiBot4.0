"""The Bonus Ballot's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.bonus_ballot.ballot_bonus import BallotBonus
from idleonwikibot.overrides.constants.world_2.bonus_ballot import WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `NinjaInfo` holding the bonuses, three values to a bonus.
BONUSES = section_index("NinjaInfo", "VotingBonusz")


class BallotBonusRepo(Repository[BallotBonus]):
    """`NinjaInfo[38]`, cut into triples and keyed by the triple's index.

    A length that is not a multiple of three is reported and the partial triple
    dropped: a triple read from the wrong offset would pair every later text
    with its neighbour's value.
    """

    ninja = Section(Texts, "NinjaInfo")
    place = Place("Bonus Ballot")

    def build(self) -> None:
        entries = self.ninja
        if BONUSES not in entries:
            self.version.problem(f"NinjaInfo has no entry {BONUSES}")
            return
        flat = entries[BONUSES].values
        if len(flat) % WIDTH:
            self.version.problem(
                f"NinjaInfo[{BONUSES}] holds {len(flat)} values, not a whole "
                f"number of {WIDTH}-value bonuses"
            )
        for index in range(len(flat) // WIDTH):
            row = flat[WIDTH * index : WIDTH * (index + 1)]
            try:
                entry = BallotBonus.from_row(row, index=index)
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{BONUSES}] bonus {index}: {error}")
                continue
            self.add(str(index), entry)
