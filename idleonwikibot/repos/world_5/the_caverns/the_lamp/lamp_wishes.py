"""The Lamp's wishes, each with the bonuses its made count gives (``LampBonuses``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish import LampWish
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import Answered
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The marks a wish's words are filled at, in the order the game's ``LampBonuses`` answers them.
MARKS = "{}~#$"


class LampRow(LampWish):
    """A wish with the bonuses its made count gives (``LampBonuses``), each written in that count."""

    bonuses: list[RulePrice] | None = None

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The wish's marks, each filled from the ``LampBonuses`` answer of its place in the text."""
        marks = list({one: None for one in str(self.desc) if one in MARKS})
        return BonusFace(name=str(self.name), text=text, marks=dict(zip(marks, self.bonuses or [], strict=False)))


class LampWishRepo(Repository[LampWish]):
    """``LampWishes`` in the Lamp's order, keyed by the wish's name."""

    rows = Section(LampWish, "LampWishes", position="index")
    place = Place("The Caverns", "The Lamp")
    row_key = "name"


class Lamp(Combined[LampRow]):
    """`LampWishRepo`'s wishes with the ``LampBonuses`` each one's made count moves, as ``bonuses``."""

    primary = LampWishRepo
    joins = (Join(Answered(BUFF_CAVERN_RULES, "LampBonuses", over=LampWishRepo, slot_by="index"),
                  rename={"answers": "bonuses"}),)
