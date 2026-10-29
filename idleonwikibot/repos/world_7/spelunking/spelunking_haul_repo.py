"""What a spelunking object can drop."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.spelunking.haul import SpelunkingHaul
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: Which entries of the ragged `Spelunky` array describe the drops. The game
#: indexes all three by the same value -- the slot a player has chosen -- which
#: is what says a name, a number and a colour belong to each other.
NUMBERS, COLOURS, NAMES = section_indexes(
    "Spelunky", "SpelunkingHaulNumbers", "SpelunkingHaulColours", "SpelunkingHaulNames"
)

#: How many slots a player fills. The game loops five when it draws them.
SLOTS = pending(5)


class SpelunkingHaulRepo(Repository[SpelunkingHaul]):
    """`Spelunky` at three entries, keyed by the drop's name.

    Named `Haul` rather than `Drop` because the game already has drops
    everywhere else -- a monster's, a chest's -- and these are not those. They
    are the twelve things a spelunking object can turn up, of which a player
    picks five to track.

    **Three lists out of step would put a colour against the wrong drop**, which
    is a wrong fact rather than a missing one, so a length mismatch is reported
    and only as many as every side has are kept.
    """

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("Spelunking")
    #: `uses_per_run` comes from entry 3, one value per drop -- not a column of a row,
    #: because no entry here holds a whole row.
    row_path = (NUMBERS, "")

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= NAMES:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the drops were at "
                f"{NUMBERS}, {COLOURS} and {NAMES}. The array's layout may have "
                f"changed."
            )
            return

        numbers, colours, names = (
            section[NUMBERS],
            section[COLOURS],
            section[NAMES],
        )
        if not len(numbers) == len(colours) == len(names):
            self.version.problem(
                f"The drop entries of Spelunky are not in step: "
                f"[{NUMBERS}] has {len(numbers)}, [{COLOURS}] {len(colours)} "
                f"and [{NAMES}] {len(names)}; pairing them by position would "
                f"put a colour against the wrong drop"
            )

        for index in range(min(len(numbers), len(colours), len(names))):
            try:
                haul = SpelunkingHaul(
                    position=index + 1,
                    name=names[index],
                    colour=colours[index],
                    uses_per_run=number_of(numbers[index]),
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{NAMES}][{index}]: {error}")
                continue
            self.add(str(haul.name), haul)
