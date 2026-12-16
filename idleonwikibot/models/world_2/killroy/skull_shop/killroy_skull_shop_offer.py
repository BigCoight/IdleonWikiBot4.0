"""One offer of Killroy's Skull Shop, with what the code does with it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.term_row import TermKey, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.world_2.killroy.skull_shop.bonus_reading import BonusReading


class KillroyShopReward(Model):
    """An item an offer drops, and the share of purchases that drop it."""

    #: The item's id.
    item: str
    #: The share of purchases that drop this item, from 0 to 1.
    share: Numeric


class KillroyBonusReader(Model):
    """One function that uses a bonus, and how it reads the value."""

    #: ``Block.Key`` of the dispatch branch, ``Summoning.AllMasterclassDropz``.
    place: str
    #: The game's term around the bonus, with the bonus written ``v``:
    #: ``max(1, v)``, ``1 + v / 100``, ``min(2, v)``, or ``v`` itself.
    term: str
    #: ``none`` where the term multiplies on its own; ``percent`` where it is
    #: added to other terms and the sum divided by 100; ``plain`` where it is
    #: added to other terms and the sum used as it is.
    sum: str
    #: Whether this reader applies what the shop prints.
    reading: BonusReading
    #: What the reader takes from the bonus at the offer's example count: the
    #: term's value, or for a sum the bonus's share of it (``v / 100`` of a
    #: percent sum, ``v`` of a plain one).
    example_applied: Numeric
    #: The same at the bonus's cap: the most the reader ever takes from it.
    cap_applied: Numeric


class KillroyShopBonus(Model):
    """The bonus an offer's purchases add to, ``RandomEvent("KillroyBonuses", index)``.

    The game's rule is ``base + gain · L / (half + L)``, ``L`` the purchases
    counted in ``OptionsListAccount[slot]``; the three numbers are found by
    running the rule, which the repository refuses if it is not of that shape.
    It never exceeds ``base + gain``, :attr:`cap`: every purchase adds less
    than the one before.
    """

    #: ``t`` of ``RandomEvent("KillroyBonuses", t)``.
    index: Count
    #: The ``OptionsListAccount`` slot that counts the purchases.
    slot: Count
    base: Numeric
    gain: Numeric
    #: The purchases at which half of :attr:`gain` is reached.
    half: Numeric
    #: ``base + gain``, which the bonus approaches and never reaches.
    cap: Numeric
    #: The rule as a curve over the purchases: ``decay``, ``base + gain · L /
    #: (half + L)``.
    bonus_curve: LevelCurve | None = None
    #: ``"{"`` or ``"}"``: the mark in the text the shop fills.
    mark: str
    #: What follows the mark: ``x`` (a multiplier) or ``%``.
    unit: str
    #: The shop prints ``bonus / divisor``, rounded as :attr:`rounding` says to
    #: two decimals: 1, or 100 for the Gallery offer's ``+0.03x``.
    divisor: Numeric
    #: ``floor`` or ``ceil``.
    rounding: str
    #: The second line the shop prints instead of the offer's own once
    #: :attr:`text_from` purchases are made, with :attr:`first_line` above it.
    text: DisplayText | None = None
    first_line: DisplayText | None = None
    text_from: Count | None = None
    #: The chance a purchase counts, 1 unless the code rolls for it.
    purchase_chance: Numeric = 1
    #: The roll applies while fewer than this many purchases are counted.
    roll_while_below: Count | None = None
    readers: list[KillroyBonusReader] = []
    #: True where any reader disagrees with the shop.
    disagrees: bool = False
    #: The purchases the examples are worked at.
    example_purchases: Count
    #: What the shop prints at :attr:`example_purchases`.
    example_shown: Numeric

    class Meta:
        hide = ("index", "slot")


class KillroySkullShopOffer(Model, WordsInDescription):
    """One ``SkullShopDesc`` row and the shop's code around it.

    The price never changes: the shop compares the skulls held with it and
    subtracts it. The tier is the row of offers the shop draws it on; the
    second and third rows open when ``RiftStuff`` says so.
    """

    #: The row in ``SkullShopDesc``, from 0.
    offer: Count
    description: DisplayText = column(0)
    #: Skulls, every purchase.
    price: Count = column(1)
    #: Whether the purchase drops :attr:`reward_id` on the floor.
    drops_item: bool
    #: The dropped item, ``#`` standing for a number the shop rolls; None where
    #: the offer drops nothing (the table holds ``Timecandy1`` there as filler).
    reward_id: str | None = None
    #: How many it drops; None where it drops nothing.
    quantity: Count | None = None
    #: The items a purchase can drop, ``#`` rolled out.
    rewards: list[KillroyShopReward] = []
    #: The shop's row of offers, 1 to 3; None for a build read before the
    #: facts pass read the shop's code.
    tier: Count | None = None
    #: The ``RiftStuff`` key that opens the tier; None for the first.
    unlocked_by: str | None = None
    #: The least value of what that key reads that opens it: the Rift level
    #: for ``KillroyXtra``, the Billroy errand's step for ``KillroyXtra2``.
    unlocked_at: Count | None = None
    bonus: KillroyShopBonus | None = None

    class Meta:
        match_on = "offer"
        hide = ("reward_id",)

    def render(self) -> str:
        return f"{self.offer}: {self.description} ({self.price} skulls)"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An offer grows with each purchase."""
        return BonusFace(text=text, curve=counted(self.bonus.bonus_curve if self.bonus else None, "purchase"))

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the offer by: its bonus's index."""
        return [] if self.bonus is None else [(self.bonus.index, None)]
