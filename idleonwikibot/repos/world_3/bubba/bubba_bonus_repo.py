"""The bonuses Bubba grants."""

from __future__ import annotations

from idleonwikibot.models.world_3.bubba.bubba_bonus import BubbaBonus
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` holding the bonuses, in step. The game's own logic
#: annotates the second `Bubbastuff`.
TEXTS, PER_LEVEL = section_indexes("Spelunky", "BubbaBonusTexts", "Bubbastuff")

#: The first position that is a bonus. Position 0 is the meat-slice rate the
#: same panel shows.
FIRST_BONUS = section_column(1)


class BubbaBonusRepo(Repository[BubbaBonus]):
    """`Spelunky[32]` and `[33]` from position 1, keyed by position.

    **Position 0 is not read.** It is the panel's meat-slice rate, `{/minute`,
    and publishing it as a bonus would put a rate among the bonuses. The keys
    keep the game's positions, 1 to 7, which is what the game's
    `BubbaRoG_Bonuses` rule indexes.
    """

    sections = ("Spelunky",)
    place = Place("Bubba")

    def build(self) -> None:
        section = self.section()
        if len(section) <= PER_LEVEL:
            self.version.problem(
                f"Spelunky has {len(section)} entries; Bubba's bonuses were at "
                f"{TEXTS} and {PER_LEVEL}. The list's layout may have changed."
            )
            return

        texts, per_level = section[TEXTS], section[PER_LEVEL]
        if len(texts) != len(per_level):
            self.version.problem(
                f"Spelunky[{TEXTS}] holds {len(texts)} bonuses and [{PER_LEVEL}] "
                f"holds {len(per_level)}; pairing them by position would put a "
                f"number against the wrong bonus"
            )

        for index in range(FIRST_BONUS, min(len(texts), len(per_level))):
            try:
                bonus = BubbaBonus(
                    index=index, bonus=texts[index], bonus_per_level=per_level[index]
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{TEXTS}][{index}]: {error}")
                continue
            self.add(str(index), bonus)
