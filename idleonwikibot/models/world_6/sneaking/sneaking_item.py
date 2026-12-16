"""Ninja gear: one model per kind, because the columns mean different things."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, GivesItsValue, counted
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import TermRead, WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.world_6.sneaking.ninja_item_kind import NinjaItemKind

#: How wide a row is when the game omits its last column. Hats and the two
#: hand-slot kinds ship five columns; charms, gemstones and symbols ship six.
SHORT_ROW = 5


class NinjaReading(StrEnum):
    """How a stat formula's term reads a Sneaking item other than by its key: as a charm, by its number."""

    CHARM = "charm"


class SneakingItem(Model):
    """A row of ``NjEQ``, which is every kind of ninja gear in one table.

    **The key is the picture's filename.** All 87 keys -- ``NjItem0``,
    ``NjTrP4``, ``NjGem2`` -- are the stem of a file the game ships, so the
    picture for a row needs no binding and no family: the game has already said
    which image belongs to which row.

    **This class is the shared half of six.** Column 0 says which kind a row is,
    and the game branches on it before reading anything else, so the remaining
    columns do not mean the same thing from one row to the next: column 3 is a
    sentence on a hat and the bonus's base value everywhere else. One model with
    a field for each reading would be a model where half the fields are wrong on
    any given row.

    The rules that name the columns, quoted because they are the evidence::

        ItemStat     NjEQ_entry  = NjEQ[id][3]
                     NjEQ_entry2 = NjEQ[id][5]
                     if NjEQ[id][0] == 1:
                         if NjEQ[id][1] == 0: return 10 * NjEQ_entry * ...
                         else:                return NjEQ_entry * pow(1.23,...)
                     elif NjEQ[id][0] == 2:
                         o = NjEQ_entry + NjEQ_entry2 * (level ...)
        GemstoneBon  NjEQ["NjGem" + t][3] + NjEQ["NjGem" + t][5] * (o / (1000 + o))
        PristineBon  if save.Ninja[107][t] == 1 then NjEQ["NjTrP" + t][3] else 0
        HatPicture   "NjHat" + NjEQ[id][1]

    ``save.Ninja[slot][1]`` is the item's level, so column 3 is what the bonus
    is worth before levelling and column 5 is what levelling adds. **A column no
    rule reads keeps its `xN`**: the symbols are read by nothing, and naming
    theirs from the shape of the charms' would be a guess wearing a fact's
    clothes.
    """

    #: The key, which is also the stem of this row's picture.
    internal_name: str
    #: Which of the six kinds this row is. Column 0, resolved from the number
    #: the game writes there by the repository, which is the one place that
    #: knows the numbering.
    kind: NinjaItemKind
    name: DisplayText = column(2)

    class Meta:
        match_on = "internal_name"
        hide = ("internal_name",)

    def render(self) -> str:
        return f"{self.name} ({self.kind.value})"

    def term_read(self, reading: str) -> TermRead | None:
        """An item as a charm a ninja wears, by its charm number: none but a charm counts."""
        NinjaReading(reading)
        return None


class SneakingHat(SneakingItem):
    """A hat. The only kind whose column 3 is prose.

    Column 4 is the literal ``filler`` on all 15 hats and is not carried: a
    column holding one constant on every row it appears on is not data, and
    repeating it would look like some.
    """

    #: Which hat picture to draw, as ``"NjHat" + this``.
    picture: Count = column(1)
    description: DisplayText = column(3)


class SneakingHandItem(SneakingItem):
    """A glove or a weapon, priced by different arms of one rule.

    Both are :attr:`NinjaItemKind.Hand`. The stat rule branches on ``[1] == 0``
    to price a glove -- which scales with the level directly -- from everything
    else, which scales through a chain of powers.

    **:attr:`hand_kind` is a number and not a flag.** The rule only ever tests
    it against zero, so `0` is the glove; but four of the nine weapons carry a
    `2` rather than a `1`, and nothing in the deciphered logic distinguishes
    those two. Publishing it as a boolean loses that and refuses the four rows.
    """

    #: ``0`` on a glove. The game tests only ``== 0``; the weapons carry `1` or
    #: `2` and no rule says what separates them.
    hand_kind: Count = column(1)
    #: What the stat is worth before levelling.
    base_value: Numeric = column(3)
    #: Copied into the equipped actor's own state when the item is put on; what that
    #: state is for is not settled.
    equipped_value: str = column(4, asked=True)


class SneakingCharm(SneakingItem, BonusCurved, WordsInBonus):
    """A charm: a base value, and a per-level term the stat rule adds to it."""

    #: The charm's own number, the one in its key (`NjTr{n}`); bonuses are gathered by
    #: it.
    charm_number: str = column(1)
    base_value: Numeric = column(3)
    #: The bonus, as the game words it.
    bonus: DisplayText = column(4)
    #: Multiplied by the charm's level and added to :attr:`base_value`.
    growth: Numeric = column(5)

    def own_curve(self) -> LevelCurve | None:
        """``min(base + growth × level ÷ (50 + level), growth) + growth × level ÷
        (900 + level)`` (``Ninja("ItemStat")`` for a charm)."""
        return LevelCurve(kind="charm", x1=float(self.base_value), x2=float(self.growth))

    def term_read(self, reading: str) -> TermRead | None:
        """The charm by its charm number."""
        NinjaReading(reading)
        return TermRead(keys=[(self.charm_number, None)], words=[str(self.bonus)])


class SneakingPristineCharm(GivesItsValue, SneakingItem, WordsInBonus):
    """A pristine charm, whose bonus is granted whole once it is collected.

    Its rule has no level term at all -- ``if save.Ninja[107][t] == 1 then
    NjEQ["NjTrP" + t][3] else 0`` -- so :attr:`bonus_value` is the entire bonus
    and there is nothing for a growth column to hold.
    """

    #: The charm's own number, the one in its key (`NjTrP{n}`).
    charm_number: str = column(1)
    bonus_value: Numeric = column(3)
    #: The same sentence on every pristine charm: how to collect it.
    description: DisplayText = column(4)
    #: The bonus, as the game words it -- ``}x Total DMG``.
    bonus: DisplayText = column(5)


class SneakingGemstone(SneakingItem, BonusCurved, WordsInBonus):
    """A gemstone, whose bonus rises towards a ceiling with the count owned."""

    #: The hue of the sparkles drawn when the gemstone is used.
    particle_hue: str = column(1)
    base_value: Numeric = column(3)
    description: DisplayText = column(4)
    #: The most levelling can add, approached as ``value * n / (1000 + n)``.
    scale: Numeric = column(5)
    #: What the gemstone boosts, as the collection screen says it with
    #: `Ninja("GemstoneBonus", n)` for gemstone `NjGem<n>` (`RANDOlist[102]`).
    #: `description` is the item's own text, which says how to collect it.
    bonus: DisplayText | None = None

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A gemstone's `}` grows with the gemstones held; its `{` reads `+`."""
        return BonusFace(name=str(self.name), text=text, second_curve=counted(self.bonus_curve, "gem"), brace="+")


class SneakingSymbol(SneakingItem):
    """A symbol, which upgrades the charm slot it sits in.

    Its columns are named from the code that boosts a slot, not from the
    charms' shape: the charms' shape would fit them, and fitting is not
    evidence.
    """

    #: The hue of the sparkles drawn when the symbol is used.
    particle_hue: str = column(1)
    #: Boosting a slot succeeds when a random number is below `SneakSymbolChanceBase`
    #: times this.
    chance_multiplier: str = column(3)
    description: DisplayText = column(4)
    #: Unread: nothing in the game reads column 5 of a symbol, which is `1` on all
    #: three.
    unread_column_5: str = column(5, asked=True)


#: Which model each kind builds. A kind with no entry is a kind the game has
#: added since this was written, and the repository says so rather than falling
#: back to the base -- a row read as the wrong kind is read at the wrong
#: columns.
FOR_KIND: dict[NinjaItemKind, type[SneakingItem]] = {
    NinjaItemKind.Hat: SneakingHat,
    NinjaItemKind.Hand: SneakingHandItem,
    NinjaItemKind.Charm: SneakingCharm,
    NinjaItemKind.PristineCharm: SneakingPristineCharm,
    NinjaItemKind.Gemstone: SneakingGemstone,
    NinjaItemKind.Symbol: SneakingSymbol,
}
