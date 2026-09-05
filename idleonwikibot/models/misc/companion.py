"""Companion."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric, ShippedName


class Companion(Model):
    """One row of the game's CompanionDB data.

    ``id`` is the monster's registration key, **not text a player ever sees**.
    Typing it as display text despaces it, so ``fm_frog`` is stored and keyed as
    ``fm frog`` and matches nothing in the monster table -- which reports
    `Abacus Frog` and `Bin Goosey` as having no shipped name.

    **The row is twelve columns wide and this once declared eight**, so the
    second bonus went unread on all 175 companions. Nothing in the deciphered
    logic reads `CompanionDB` at all, so :attr:`desc2` and :attr:`bonus2` are
    named from what they hold: a second sentence beside the first, and a second
    number beside the first number. The two between them are the unnamed pair
    that parallels ``x4`` and ``x5``, and they keep neutral names.

    **Four of the twelve arrived with 1.20.** `CompanionDB` is eight columns in
    1.19 and twelve in 1.20 -- the upgraded copy, what it costs, and what it
    does. Requiring all twelve read *nothing at all* from 1.19: 170 rows
    refused, no file exported, and a comparison that then reported all 174 as
    new. Four companions were added; the other 170 gained an upgrade.
    """

    id: str = column(0)
    desc: DisplayText = column(1)
    bonus: Numeric = column(2)
    x1: Count = column(3)
    x2: Count = column(4)
    x3: Count = column(5)
    #: What recycling a spare copy returns, in Pet Crystals. Confirmed against
    #: the wiki's own table -- 2000 for King Doot, 450 for Rift Slug, 150 for
    #: Dedotated Ram and Crystal Custard -- and it falls with the rarity band,
    #: which is what the wiki colours its rows by.
    recycle_crystals: Count = column(6)
    #: What the companion is worth in a pet tournament. The game's own name:
    #: `_customBlock_Stuff2("PetTournyPOW", row, upgraded)` reads this column
    #: when its second argument is anything but 1.
    tournament_power: Count = column(7)
    #: What upgrading this companion to its `+` copy costs at Pet Mart+.
    #: Nothing in the bundle reads this column by index, so it is named from
    #: the game itself: five prices read off the shop agree exactly --
    #: Pufferblob 3500, Dedotated Ram 2100, Molti 1400, Bloque 700, Santa Snake
    #: 450. **The currency is not named here**, having been reported as both
    #: green gems and Pet Crystals; the number is the same either way and the
    #: page says which.
    upgrade_cost: Count | None = column(8, late=True)
    #: The same, for the upgraded copy. The call above reads this column when
    #: its second argument is 1, and that argument comes from a field of the
    #: owned pet's own record rather than from the table.
    tournament_power_plus: Count | None = column(9, late=True)
    #: The companion's second bonus, and what it is worth. Every row carries
    #: both.
    desc2: DisplayText | None = column(10, late=True)
    bonus2: Numeric | None = column(11, late=True)

    #: Where the row sits in `CompanionDB`. **The game's own key**: the pools,
    #: the bundle map and the save's own level map all address a companion by
    #: this and never by name, and one name is used twice.
    order: Count | None = None
    #: Which pool or list the game comes by this one from, by that group's
    #: order in `CompanionSetsInfo`. None for a companion in no group, which is
    #: an ordinary answer: the game defines rows it gives no way to obtain.
    pool: Count | None = None
    #: Which rarity band inside a pulled pool, counting from the rarest, or
    #: None where the group has no bands. The wiki's row colour is this.
    band: Count | None = None
    #: The Gem Shop bundle that sells it, where one does.
    bundle: str = ""
    #: The chance of pulling this one, as a percentage, one per food tier and
    #: worst food first. **Empty where the game does not say**: a companion in
    #: no pulled pool is not pulled at all, and the pool the game is not
    #: running has no odds it computes. A number here would claim otherwise.
    chances: list[float] = []

    #: The companion's shipped name. Companions are monsters, so this comes
    #: from the monster table: `slimeB` is `Glunko The Massive`. Six of them
    #: also exist as item ids meaning something else entirely, which is why
    #: the namespace is stated rather than searched.
    display_name: ShippedName = None

    class Meta:
        #: Not declared: the width is the eight columns every build has, which
        #: `expected_width` reads off the columns that are not `late`. A number
        #: here would have to be edited every time the game widens the row, and
        #: the last time it was, it was edited to the wider row and stopped
        #: reading the older builds.
        match_on = "id"
        #: Where the companion sits in the list the game draws. It moves whenever
        #: one is inserted anywhere before it, which is a change to the menu rather
        #: than to any companion.
        hide = ("order",)

    def render(self) -> str:
        return str(self.id)
