"""``Module:Mechanics/data.json``: tables of the game's general rules.

- **Drops a kill** (`DropCountFacts`): the drops one kill gives on average, by the drop rate, for
  a drop of 50% and of 100% chance, from the game's ``DropOdds``; and a calculator of the same
  at any drop rate (`DropAverageRepo`).
- **Giant monsters** (`GiantMonsterChanceRepo`): the chance a giant spawns, by the giants already
  spawned.
- **The Talent Book Library** (`TalentLibraryVipRepo`): each VIP talent and the membership it needs.
- **Character slots** (`CharacterSlotLineRepo`): the family level each character slot opens at,
  from the first, and the average character level that is; None for a slot the game does not open.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.numbers import places_then_commas
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.table_heads import numbered_heads
from idleonwikibot.core.wiki.words import capitalised
from idleonwikibot.models.account.character_slots.character_slot_line import SlotLine
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos.account.character_slots import index as character_slots
from idleonwikibot.repos.enemies import index as enemies
from idleonwikibot.repos.talents.talent_book_library import index as library
from idleonwikibot.subjects.enemies.drop_calculator import DropCalculator

#: A drop rate's places below `RATE_WHOLE_FROM`, from which it is written whole with commas.
RATE_PLACES, RATE_WHOLE_FROM = bot_parameter((2, 1000), why="how the page writes a drop rate, not a value of the game")

#: Each line of the character slots' table, by what its levels are.
LINE_NAMES = {
    SlotLine.TOTAL: "Total Family Level",
    SlotLine.AVERAGE: "Average Character Level",
}


class DropShown(d.Shown[enemies.DropCount]):
    """A drop rate as the page writes it."""

    rate: str

    @classmethod
    def of(cls, one: enemies.DropCount, source: Source, **given: object) -> DropShown:
        return super().of(one, source, rate=places_then_commas(one.drop_rate, RATE_PLACES, RATE_WHOLE_FROM))


class TalentShown(d.Shown[library.TalentLibraryVip]):
    """A VIP talent's name as the wiki writes it."""

    talent: str

    @classmethod
    def of(cls, one: library.TalentLibraryVip, source: Source, **given: object) -> TalentShown:
        return super().of(one, source, talent=capitalised(one.talent_name))


class LineShown(d.Shown[character_slots.CharacterSlotLine]):
    """A line of the character slots' table with its name."""

    what: str

    @classmethod
    def of(cls, one: character_slots.CharacterSlotLine, source: Source, **given: object) -> LineShown:
        return super().of(one, source, what=LINE_NAMES[one.key])


class Mechanics(d.Subject):
    """Drops a kill by drop rate, giant spawn chances, the library's VIP talents and the character slots."""

    place = d.Place("Character Slots")

    drops = d.Table(enemies.DropCountFacts, key="drop_rate", row=DropShown, notes=False,
                     names={"drop_rate": "drop_rate"})
    dropRate = d.Values(enemies.DropAverageRepo, row=DropCalculator)  # noqa: N815 - the module's name for the table
    giants = d.Table(enemies.GiantMonsterChanceRepo, key="spawned", range="spawned", notes=False)
    library = d.Table(library.TalentLibraryVipRepo, key="talent", row=TalentShown, notes=False,
                      names={"membership_required": "membership"}, hidden=("talent_name", "index", "talent_id"))
    # An article's slots|columns=what,s<a>,...,s<b> draws those slots' columns.
    slots = d.Table(character_slots.CharacterSlotLineRepo, key="key", row=LineShown, notes=False,
                    values={"s_heads": numbered_heads("levels")})
