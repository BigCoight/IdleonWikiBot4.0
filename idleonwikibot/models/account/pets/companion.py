"""Companion."""

from __future__ import annotations

from typing import Self

from pydantic import model_validator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, without_marks
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.term_row import WordsInDesc
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    Numeric,
    ShippedName,
    spaced,
)

#: What the game writes in the upgrade's price column for a companion it does
#: not sell an upgrade for. Measured on 1.20: **87 of the 169 companions carry
#: it, and every one of those 87 also repeats its own description in the
#: upgrade's description column** -- not one row has the price and a description
#: of its own, which is what says the two are one sentinel rather than a
#: coincidence. Read as "no upgrade" rather than as a price of 9,999, which is
#: what a consumer would otherwise put on a page.
NO_UPGRADE = 9999

#: What the game writes as a companion's bonus for a row it has not released: the developer's own
#: sentence, carried by 81 of the 175 rows on 1.25.
SHELVED = "Not officially in the game and may never be"


class Companion(Model, WordsInDesc):
    """One row of the game's CompanionDB data.

    ``id`` is the monster's registration key, **not text a player ever sees**.
    Typing it as display text despaces it, so ``fm_frog`` is stored and keyed as
    ``fm frog`` and matches nothing in the monster table -- which reports
    `Abacus Frog` and `Bin Goosey` as having no shipped name.

    **The row is twelve columns wide and this once declared eight**, so the
    second bonus went unread on all 175 companions. No rule the logic export
    deciphers reads `CompanionDB`, so :attr:`desc2` and :attr:`bonus2` are named
    from what they hold: a second sentence beside the first, and a second
    number beside the first number. Columns 3 to 5 are read by the screens that
    draw a companion, as the offsets its sprite is drawn at.

    **Four of the twelve arrived with 1.20.** `CompanionDB` is eight columns in
    1.19 and twelve in 1.20 -- the upgraded copy, what it costs, and what it
    does. Requiring all twelve read *nothing at all* from 1.19: 170 rows
    refused, no file exported, and a comparison that then reported all 174 as
    new. Four companions were added; the other 170 gained an upgrade.
    """

    id: str = column(0)
    desc: DisplayText = column(1)
    bonus: Numeric = column(2)
    #: How far down the companion's sprite is drawn from its anchor.
    sprite_offset_y: Count = column(3)
    #: How far down the sprite is drawn when shown enlarged three times.
    large_sprite_offset_y: Count = column(4)
    #: How far across the companion's sprite is drawn from its anchor.
    sprite_offset_x: Count = column(5)
    #: What recycling a spare copy returns, in Pet Crystals: 2000 for King Doot, 450 for Rift Slug,
    #: 150 for Dedotated Ram and Crystal Custard. It falls with the rarity band.
    recycle_crystals: Count = column(6)
    #: What the companion is worth in a pet tournament. The game's own name:
    #: `_customBlock_Stuff2("PetTournyPOW", row, upgraded)` reads this column
    #: when its second argument is anything but 1.
    tournament_power: Count | None = column(7, late=True, default=None)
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
    #: What that pool is called -- `Legacy`, `Fallen Spirits`, `Shallow Waters`,
    #: `Exclusive Pets`, `Spectacular Pets`. **The game names none of them**;
    #: the names are written in `overrides/names/companion_groups.toml`. Empty for a companion in no
    #: pool. Carried on the row rather than left as a join, so a page can file
    #: a companion under its banner without holding the pool table as well.
    group: str = ""
    #: Which rarity band inside a pulled pool, counting from the rarest, or
    #: None where the group has no bands.
    band: Count | None = None
    #: The Gem Shop bundle that sells it, where one does.
    bundle: str = ""
    #: The chance of pulling this one, as a percentage, one per food tier and
    #: worst food first. **Empty where the game does not say**: a companion in
    #: no pulled pool is not pulled at all, and the pool the game is not
    #: running has no odds it computes. A number here would claim otherwise.
    chances: list[float] = []
    #: Whether the game has released it: false where its bonus is :data:`SHELVED`, a row nobody can obtain
    #: (set from ``desc`` as the row is read).
    released: bool = True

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
        #: The banner it is pulled from. A patch note listing `King Doot` and
        #: `Bloque` under one heading saying `Companion` has grouped nothing;
        #: under `Legacy` and `Spectacular Pets` it reads as the shop does.
        kind = "group"
        #: Where the companion sits in the list the game draws. It moves whenever
        #: one is inserted anywhere before it, which is a change to the menu rather
        #: than to any companion.
        hide = ("order", "id")
        #: Keyed in the monster namespace, but a companion is a pet, not that monster.
        drawn = "Pet"

    @model_validator(mode="after")
    def _drop_the_upgrade_it_does_not_have(self) -> Self:
        """Forget an upgrade the game only writes to keep the row a fixed width.

        Two sentinels, and they always agree: the price is
        :data:`NO_UPGRADE` and the description is the companion's own repeated
        back. Kept as `None` rather than as the numbers the game wrote, because
        a reader shown `Upgrade cost 9999` is being shown a price and there is
        nothing to buy -- and a changelog is shown a value arriving on 87 rows
        that gained nothing.

        **All four columns go together.** The other two are a tournament power
        and a bonus for the upgraded copy, and the game writes them for a copy
        it does not sell; keeping them leaves those 87 rows reported as changed
        for a `+` that does not exist. The four describe one thing, and either
        the whole of it is there or none of it is.

        A row with a real price whose description repeats its own keeps both:
        the upgrade is for sale and the game's second sentence is the first
        again (Sheepie), which is a fact about it, not a sentinel.
        """
        if self.upgrade_cost == NO_UPGRADE:
            for name in ("upgrade_cost", "tournament_power_plus", "desc2", "bonus2"):
                object.__setattr__(self, name, None)
        object.__setattr__(self, "released", spaced(self.desc) != SHELVED)
        return self

    def render(self) -> str:
        return str(self.id)

    @property
    def most_bonus(self) -> float:
        """The most its bonus is worth: the upgraded pet's where that is more."""
        return self.bonus if self.bonus2 is None else max(self.bonus, self.bonus2)

    @property
    def shown_name(self) -> str:
        """Its shipped name, else its internal name."""
        return str(self.display_name or self.id)

    def derived(self) -> dict[str, object]:
        """Its name, and its two effects as a reader sees them.

        **The brace is the game's plus**: it writes ``{5% All Skill Efficiency`` where a reader sees
        ``+5%``, the number already in the string (23 of the 26 rows starting with one agree with
        ``bonus``), so it is not a slot to fill. No companion string holds ``}``.
        """
        return {"name": self.shown_name, "effect": str(self.desc).replace("{", "+"),
                "effect_upgraded": None if self.desc2 is None else str(self.desc2).replace("{", "+")}

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A companion's bonus, its display mark dropped."""
        return BonusFace(name=self.display_name, text=without_marks(text, "{"))
