"""What the Level Up Gift bubble drops, from the game's level-up handler.

When a character or one of its skills levels up with the bubble equipped, the
handler rolls once and walks a chain of thresholds on that roll::

    30<Lv0[0] && 3e-4>R ? T="EquipmentHats21"
    : 20>Lv0[i] && .35>R || .32>R ? T="PremiumGem"
    : .4037>R ? 100>OptionsList[32] ? T=(.39>R ? "Timecandy1" : ... : "Timecandy5") : T="PremiumGem"
    : .411>R && 4==i ? T="Line6"
    : .6>R ? T="EquipmentStatues"+c.randomInt(1,8)
    : .605>R && 0==StampLevel[0][22] ? T="StampA23"
    : .75>R ? T="FoodPotYe"+Math.min(Math.ceil(Lv0[0]/33),3)
    : ... : T="Quest25"
    ... 0==QuestComplete.h.Goldric4 && DropSomething("Quest26", ...)

(``R`` the roll, ``T`` ``this._DummyText``, ``i`` the skill that levelled, 0
the class). Each step is a band: what it gives below its threshold, above the
step before. A band's conditions are named:

- ``class_level_above``: the character's class level is above it
- ``skill_level_below``: the levelled skill is below it; the band then reaches
  ``below_then`` instead
- ``skill``: the levelled skill is this one (4 is Fishing)
- ``stamp_unowned``: the stamp at ``[row, index]`` of StampLevel is not yet found
- ``gifts_below``: fewer gifts than this have been given today
  (``OptionsList[32]``); otherwise the band gives ``otherwise``

A band that picks among items says how: ``random`` (alike), or
``class_level`` (one tier per ``per`` class levels, up to the last). Its
``bands`` split it further on the same roll. ``while_quest`` names the quest
during which every gift also drops ``also``.
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Entry, MemberOf, OneOf, Within
from idleonwikibot.facts.shapes.gathered import Indexes
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.ladder import AllOf, Family, Ladder, Pick
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyLevelUpGift
from idleonwikibot.repos._core.places import Place

ROLL = "this._DummyNumber4"
#: A band's test: its threshold on the roll, and the conditions beside it.
TEST = AllOf((
    (f"$below > {ROLL}", {"below": Number()}),
    (f"$skill_level_below > Lv0[i] && $below_then > {ROLL} || $below > {ROLL}",
     {"below": Number(), "skill_level_below": Number(), "below_then": Number()}),
    ("$class_level_above < Lv0[0]", {"class_level_above": Number()}),
    ("$skill == i", {"skill": Number()}),
    ("$stamp_unowned == 0", {"stamp_unowned": Indexes("StampLevel")}),
    ("$gifts_below > OptionsList[32]", {"gifts_below": Number()}),
))
#: An item, or a family picked alike or one tier per ``per`` class levels.
ITEMS = Family((
    Pick("random", "random.randomInt($low, $high)", {"low": Int(), "high": Int()}, "low", "high"),
    Pick("class_level", "min(ceil(Lv0[0] / $per), $most)", {"per": Int(), "most": Int()}, 1, "most", ("per",)),
))
BELOW_LAST = (("below", None),)
#: What a band gives: a chain of items on the same roll, or an item.
GIVES: tuple[tuple[str, str, Mapping[str, HoleType]], ...] = (
    ("chain", "this._DummyText = $bands", {"bands": Ladder(TEST, ITEMS, closing=BELOW_LAST)}),
    ("item", "this._DummyText = $item", {"item": ITEMS}),
)
#: Or a condition between what it gives and what it gives otherwise.
BAND = OneOf((
    *GIVES,
    ("gated", "$gate ? $then : this._DummyText = $otherwise",
     {"then": OneOf(GIVES, key=None, spread=("item",)), "gate": TEST, "otherwise": Entry(ITEMS, "items")}),
), key=None, spread=("item", "then", "gate"))

LEVEL_UP_GIFT = Fact(
    name="level_up_gift",
    at=WHOLE_FILE,
    about="what the Level Up Gift bubble drops, on which roll and under which conditions",
    read=Pieces(
        (f"{ROLL} = random.randomFloat(); $bands; $$$; $while_quest == 0 && $also",),
        {
            "bands": Ladder(TEST, BAND, closing=BELOW_LAST),
            "while_quest": MemberOf(of="QuestComplete.h"),
            "also": Within("DropSomething($also, $$$)", {"also": Text()}),
        },
        anchor=Literal("EquipmentHats21"),
        spread=("also",),
    ),
    gives=AlchemyLevelUpGift,
    place=Place("Alchemy"),
)
