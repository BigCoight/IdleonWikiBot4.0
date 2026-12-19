"""What a changed value is *about*, and how to say it in one sentence.

A drop taken apart is four lines -- item, chance, quantity, kind -- and every one
of them is a fragment of the same sentence. Said whole it is
``1100000x Coins (0.5)``, which is what the game does rather than what the
export stores.

**The reading is not the shape.** All six kinds of drop are the same four
columns, and the columns mean different things in each: a recipe's quantity is
an index into an anvil tab, a talent book's packs the talent's own number, and a
sub-table's item is a table rather than a thing. Reading any of them as a count
gives a plausible wrong number, which is why the sentence switches on ``kind``
rather than formatting the columns.

**A name is resolved, never guessed.** :class:`Names` is what the differ is
handed to turn `CardsZ27` into `Glowfish Card`; where nothing holds the id the
id itself is written, because that is a real reference a reader can look up and
it is visibly unresolved, which an invented name would not be.

Nothing here writes wikitext. A sentence is the same sentence in the terminal,
the markdown, the app and on a page; what differs is that a page can *draw* part
of it, and :class:`Subject` says which part and what sort of thing it is.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, replace
from enum import StrEnum
from typing import Any, Protocol

from pydantic import ValidationError

from idleonwikibot.core.extract.game_values import is_entry
from idleonwikibot.core.wiki.curves import CURVES, curve_text, fitted_curve
from idleonwikibot.core.wiki.drops import talent_index
from idleonwikibot.core.wiki.values import reading
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models._core.formula import DECAY_KNEE, describe, is_known
from idleonwikibot.models.account.friends.friend_bonuses_record import FriendCurve
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollRange
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.models.enemies.numbers import positional as number
from idleonwikibot.models.enemies.tempest_drops import DustRange
from idleonwikibot.models.enemies.tempest_gear import StatRange
from idleonwikibot.models.talents.classes.class_drops import TypeRange
from idleonwikibot.models.world_6.sneaking.sneaking_mastery_scaling import (
    SneakingMasteryScaling,
)
from idleonwikibot.models.world_7.luminous_menagerie.menagerie_cost_growth import (
    MenagerieCostGrowth,
)

#: What the game calls money in a drop table, and what a reader calls it.
COINS = "Coins"


class SubjectKind(StrEnum):
    """What sort of thing a sentence is about, for a renderer that can draw it.

    **Not the same question as which id namespace a name is in.** Money proves
    it: a coin drop names nothing at all, and what a page draws for it is the
    amount. A renderer maps these to whatever it has -- the wiki to its own
    templates, the terminal to nothing.
    """

    Item = "Item"
    Monster = "Monster"
    Coins = "Coins"
    Talent = "Talent"
    #: A companion: drawn with its picture, but a pet has no page of its own.
    Pet = "Pet"


class Names(Protocol):
    """The joins a sentence needs, as much of them as it needs.

    A protocol rather than an import: `core.wiki.source.Source` satisfies it
    already and this package does not depend on that one. A caller with no
    repositories to hand passes :data:`UNRESOLVED` and every name comes back as
    the id it went in as.
    """

    def item_name(self, internal: str) -> str: ...

    def card_name(self, internal: str) -> str: ...

    def recipe_at(self, tab: int, position: int) -> str: ...

    def talent_at(self, index: int) -> str: ...


class _Unresolved:
    """Every name as the id it came in as, for a build with nothing to ask."""

    def item_name(self, internal: str) -> str:
        return internal

    def card_name(self, internal: str) -> str:
        return internal

    def recipe_at(self, tab: int, position: int) -> str:
        return f"SmithingRecipes{tab} {position}"

    def talent_at(self, index: int) -> str:
        return f"TalentBook {index}"


#: What a changelog uses where the build being compared has no sections to build
#: repositories from. An archived capture need not have them, and a changelog
#: that refuses to render is worse than one whose names are ids.
UNRESOLVED: Names = _Unresolved()


@dataclass(frozen=True, slots=True)
class Subject:
    """One side's sentence, and the part of it a renderer may draw.

    Three fields rather than one because the three questions are separate, and
    money is what separates them: what the sentence *says*, which run of
    characters inside it may be replaced by a drawing, and what to hand that
    drawing. For an item all three agree -- the name is the text and the
    argument. For a coin drop the text is ``69x Coins`` and the argument is
    ``69``, because the wiki's own template says "coins" itself.
    """

    said: str
    #: The run of characters inside :attr:`said` a renderer may replace. Empty
    #: where nothing in the sentence is drawable.
    shown: str = ""
    #: What to hand the drawing. The same as :attr:`shown` unless a kind says
    #: otherwise.
    argument: str = ""
    #: What sort of thing :attr:`shown` is, or None where it is nothing a
    #: renderer has a way to draw.
    kind: SubjectKind | None = None
    #: The run inside :attr:`said` that is a probability (`` (0.001)``), drawn
    #: as the wiki's chance template, and the probability written positionally
    #: for it. Empty where the sentence states no odds.
    odds: str = ""
    chance: str = ""

    def __post_init__(self) -> None:
        if self.shown and not self.argument:
            object.__setattr__(self, "argument", self.shown)


def _quantity(drop: Drop) -> str:
    """``1100000x `` where a drop gives many, and nothing where it gives one."""
    return f"{reading(drop.quantity)}x " if float(drop.quantity) != 1 else ""


def _chance(drop: Drop) -> str:
    """`` (0.001)`` where the odds say something, and nothing where they do not.

    **Zero and one are not odds.** A coin's chance is ``0`` because coins are
    not rolled at all, and writing ``(0)`` beside them reads as *never drops*,
    which is the opposite of true. A one is the other end: a drop that always
    falls is what a reader assumes of a drop already listed, and the number adds
    a decimal point to say so.
    """
    odds = float(drop.chance)
    return "" if odds in (0.0, 1.0) else f" ({reading(drop.chance)})"


def drop_said(drop: Drop, names: Names) -> Subject:
    """One drop as a sentence, by what its columns mean for its own kind, its
    odds marked for a renderer to draw as a chance."""
    said = _drop_said(drop, names)
    odds = _chance(drop)
    if not odds or not said.said.endswith(odds):
        return said
    return replace(said, odds=odds, chance=number(drop.chance))


def _drop_said(drop: Drop, names: Names) -> Subject:
    chance = _chance(drop)
    if drop.kind is DropKind.Card:
        # Every card in the item table is called `DONTFILL` -- all 278 of them,
        # the developer's placeholder -- and the name a reader knows is on the
        # card itself. A card always falls one at a time, so no quantity.
        card = names.card_name(drop.item)
        return Subject(said=f"{card}{chance}", shown=card, kind=SubjectKind.Item)
    if drop.kind is DropKind.Coin:
        # The amount is the subject, not any name: the wiki's own coin template
        # takes a number and draws the denominations it comes to.
        said = f"{_quantity(drop)}{COINS}"
        return Subject(
            said=f"{said}{chance}",
            shown=said,
            # **Positional, unlike the sentence above it.** This is not read,
            # it is handed to `Coindisplay`, which works out the denominations
            # the amount comes to -- and a power of ten is not a number that
            # template can do arithmetic on.
            argument=number(drop.quantity),
            kind=SubjectKind.Coins,
        )
    if drop.kind is DropKind.SubTable:
        return Subject(said=f"{drop.item}{chance}")
    if drop.kind is DropKind.Talent:
        talent = names.talent_at(talent_index(int(drop.quantity)))
        return Subject(said=f"{talent}{chance}")
    if drop.kind is DropKind.Recipe:
        tab = int(drop.item.removeprefix("SmithingRecipes") or 0)
        made = names.recipe_at(tab, int(drop.quantity))
        return Subject(
            said=f"{made} Recipe{chance}", shown=made, kind=SubjectKind.Item
        )
    shown = names.item_name(drop.item)
    return Subject(
        said=f"{_quantity(drop)}{shown}{chance}",
        shown=shown,
        kind=SubjectKind.Item,
    )


def component_said(part: Component, names: Names) -> Subject:
    """One ingredient as a sentence, the way a drop is one.

    A recipe's ingredient and a monster's drop are the same fact from two
    sides, so they read the same way: `10000x Copper Ore`, with the item drawn.

    **Only an item is drawn.** The other kinds are an index into a table of
    their own -- `Liquid 3`, `Spice 2`, `Meal 14` -- and the wiki has no page
    filed under that number, so the sentence says what the game says and asks
    for no picture.

    A negative quantity is the game's way of saying "this, and the amount is
    somewhere else", so no count is written for one.
    """
    if part.kind is ComponentKind.Item:
        shown = names.item_name(part.item)
        return Subject(
            said=shown if part.quantity < 0 else f"{reading(part.quantity)}x {shown}",
            shown=shown,
            kind=SubjectKind.Item,
        )
    reference = part.kind.value if not part.item else f"{part.kind.value} {part.item}"
    return Subject(
        said=reference
        if part.quantity < 0
        else f"{reading(part.quantity)}x {reference}"
    )


def scaling_said(curve: Scaling, names: Names) -> Subject:
    """One growth curve as the sentence the game's own function means.

    Taken apart it is three lines that say nothing on their own -- `Func decay`,
    `X1 60`, `X2 100` -- and the three are one fact: *approaches 60, half of it
    at level 100*. `models.formula` already reads the curve into English for
    every function it knows, and this is the same reading the wiki's own bubble
    and talent pages carry.

    **A curve the module does not know is written as the game writes it.**
    `addDECAY(1, 0)` is what the row says, and a name plus its two arguments is
    a real reference a reader can look up; a sentence invented for a function
    nobody has read would not be. 24 of the 232 bubble curves are such a
    function.

    Written through :func:`number` rather than through `Scaling.render`, which
    writes the coefficients as the floats they are parsed into: the game wrote
    `1` and `0`, and `1.0` is a decimal point this project added.
    """
    x1, x2 = float(curve.x1 or 0), float(curve.x2 or 0)
    if is_known(curve.func):
        return Subject(said=f"{describe(curve.func, x1, x2)} ({curve.func})")
    return Subject(said=f"{curve.func}({reading(x1)}, {reading(x2)})")


def level_curve_said(curve: LevelCurve, names: Names) -> Subject:
    """A curve in the per-level notation every generated table uses: ``{2 per level}``,
    ``{60 × level ÷ (100 + level)}``; a constant is its value."""
    if curve.kind == "constant":
        return Subject(said=reading(curve.base))
    try:
        drawn = fitted_curve(curve) if curve.kind in CURVES else None
        if drawn is None:
            raise ValueError(curve.kind)
        said = curve_text(drawn)
    except ValueError:
        fields = ", ".join(f"{one} {reading(getattr(curve, one))}" for one in ("per", "base", "every", "x1", "x2"))
        return Subject(said=f"{curve.kind}: {fields}{f', rounded {curve.round}' if curve.round else ''}")
    # The notation writes ``addDecay`` as ``add`` (a calculator's level never
    # reaches the knee); the sentence says where it slows, so the two differ.
    if curve.kind == "addDecay":
        said += f", slowing past level {DECAY_KNEE:,}"
    return Subject(said=said)



def counted_curve_said(counted: CountedCurve, names: Names) -> Subject:
    """A curve over its counter: ``{2 per level}`` over ``tier``, from ``tier + 1`` where offset by 1."""
    counter = f"{counted.counter} + {counted.offset}" if counted.offset else counted.counter
    said = level_curve_said(counted.curve, names).said
    return Subject(said=said if counter == "level" else f"{said}, over {counter}")


def friend_curve_said(curve: FriendCurve, names: Names) -> Subject:
    """The friend bonus curve: ``min(cap, floor + scale × L ÷ (L + half))``, ``L`` held to its cap."""
    return Subject(said=(
        f"min({reading(curve.cap)}, {reading(curve.floor)} + {reading(curve.scale)} × L ÷ (L + {reading(curve.half)})),"
        f" L from 0 to {reading(curve.level_cap)}"
    ))


def stat_range_said(stats: StatRange, names: Names) -> Subject:
    """A stat's least and most: ``3 to 7``."""
    return Subject(said=f"{reading(stats.least)} to {reading(stats.most)}")


def mastery_scaling_said(scaling: SneakingMasteryScaling, names: Names) -> Subject:
    """A Sneak Mastery rank's rule for one per-floor figure."""
    figure = scaling.figure or f"NinjaInfo[{scaling.entry}]"
    said = f"{figure}: each floor × {reading(scaling.factor)} × floor {scaling.base + 1}'s value ^ rank"
    if scaling.first_floor is not None:
        said += f", then floor 1 set to {reading(scaling.first_floor)}"
    return Subject(said=said)


def cost_growth_said(growth: MenagerieCostGrowth, names: Names) -> Subject:
    """Each group of boosts' cost growth a level, boosts counted from 1."""
    parts = [
        f"×{reading(one.growth)} a level for boosts {', '.join(str(at + 1) for at in one.boosts)}"
        for one in growth.groups
    ]
    return Subject(said="; ".join([*parts, f"×{reading(growth.otherwise)} for the rest"]))


def roll_range_said(roll: RollRange, names: Names) -> Subject:
    """Where a draw must land: ``a whole number from 1 to 100, landing from 1 to under 21``."""
    drawn = "a whole number" if roll.whole else "a number"
    low = reading(roll.start if roll.start is not None else roll.draw_low)
    high = f"under {reading(roll.stop)}" if roll.stop is not None else reading(roll.draw_high)
    return Subject(said=f"{drawn} from {reading(roll.draw_low)} to {reading(roll.draw_high)}, landing from {low} to {high}")


def coin_range_said(found: DustRange | TypeRange, names: Names) -> Subject:
    """From so many coins, the type a monster drops: ``floor(coins ÷ per) mod modulo``, at most ``most``."""
    return Subject(said=(
        f"from {reading(found.start)} coins: floor(coins ÷ {reading(found.per)}) mod {found.modulo}, at most {found.most}"
    ))


#: Which models say themselves in one sentence, and how: the models declaring
#: ``Meta.whole``, which a test holds to this table. A model is here only where
#: the sentence carries **everything the fields carry** -- `Source.render` is a
#: one-line summary that drops the chance and the quantity, and a changelog
#: using it would hide two fields with no declaration and no count.
SAID: dict[type[Any], Callable[[Any, Names], Subject]] = {
    Drop: drop_said,
    Component: component_said,
    Scaling: scaling_said,
    LevelCurve: level_curve_said,
    CountedCurve: counted_curve_said,
    FriendCurve: friend_curve_said,
    StatRange: stat_range_said,
    SneakingMasteryScaling: mastery_scaling_said,
    MenagerieCostGrowth: cost_growth_said,
    RollRange: roll_range_said,
    DustRange: coin_range_said,
    TypeRange: coin_range_said,
}


def said_of(model: type[Any] | None, value: Any, names: Names) -> Subject | None:
    """One value's sentence, or None where its model has not got one.

    A value that cannot be rebuilt is refused rather than guessed at: the dict
    came from an archived export whose model may since have gained a field or
    changed a type, and it is then written the ordinary way -- as its fields,
    which is longer rather than wrong.
    """
    if model is None or not is_entry(value):
        return None
    if not (issubclass(model, Model) and model.meta_options.whole):
        return None
    make = SAID.get(model)
    if make is None:
        return None
    try:
        return make(model.from_entry(value), names)
    except ValidationError:
        return None
