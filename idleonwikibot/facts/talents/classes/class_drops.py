"""What a monster drops for the three Master Classes, as ``MonsterKill`` and the class blocks decide.

Each class rolls once per kill, and only on a monster whose first drop is its
coins (``MonsterDrops[mob][0][0] == "COIN"``) and whose id holds none of the
class's ``excluded`` fragments, off map ``excluded_map``::

    Death Bringer   GrimoireWraith:    chance > random  ->  1..most x "Bone" + GrimoireBoneType(coins),
                                                            GrimoireBoneQTYbase(coins) each
    Wind Walker     CompassTempest:    chance > random  ->  1..most x "Dust" + CompassDustType(coins)
    Arcane Cultist  TesseractArcanist: chance > random  ->  1..most x "Tach" + ArcaneTachyonType(coins),
                                                            ArcaneTachyonQTYbase(coins) each

A type rule is the kind whose ``listed`` coin amounts hold the coins, else the
first of ``ranges`` the coins reach (``min(floor(coins / per) % modulo, most)``),
else ``otherwise``. A quantity rule is the first step whose ``type_from`` the
type reaches: a ``listed`` amount, else
``max(least, (max(1, coins - after) / divide) ** power)``.

The Wind Walker's dust rules are `tempest_drops`'. Outside its roll, and with
no exclusion, a Wind Walker's kill also drops Novadust (``novadust_item``) and
a medallion (``medallion_item``) from a monster ``RANDOlist[medallion_list]``
names.

A roll is the loop that drops the class's item, under the tests of its class's
switch, its chance and its coins.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, OneOf, Within
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.join import InBranch, Join, Read
from idleonwikibot.facts.shapes.ladder import AllOf, Filled, Ladder
from idleonwikibot.facts.shapes.links import KindRule
from idleonwikibot.models.talents.classes.class_drops import ClassDrops
from idleonwikibot.repos._core.places import Place


def _roll(block: str, switch: str) -> Collect:
    """The class's roll: the loop dropping its item, under its switch, its chance and its coins."""
    return Collect(
        "for ($most; $_; $_) { $$$item_prefix }",
        holes={
            "most": Entry(Within("random.randomInt(1, $most)", {"most": Int()}), "most"),
            "item_prefix": Entry(Within("DropSomething($item_prefix + $_, $$$)", {"item_prefix": Text()}), "item_prefix"),
        },
        anchor=Literal(switch),
        tests=(
            (f'{block}("{switch}", 0, 0) == 1', {}),
            ("$chance > random.randomFloat()", {"chance": Number()}),
            ('CustomMaps.h.MonsterDrops.h[$_][0][0] == "COIN"', {}),
        ),
        optional=(("CurrentMap != $excluded_map", {"excluded_map": Int()}),),
        gathered=(("$_.indexOf($excluded) == -1", {"excluded": Text()}),),
        order=("chance", "most", "excluded", "excluded_map", "item_prefix"),
        one=True,
    )


#: Each form of a quantity curve: ``[max(least,] pow(max(1, coins[ - after])[ / divide], power)[)]``.
CURVE = Filled(
    OneOf(tuple(
        (form, f"max($least, {curve})" if least else curve, {"least": Number(), "after": Number(), "divide": Number(), "power": Number()})
        for least in (True, False)
        for form, curve in (
            ("after, divided", "pow(max(1, $_ - $after) / $divide, $power)"), ("after", "pow(max(1, $_ - $after), $power)"),
            ("divided", "pow(max(1, $_) / $divide, $power)"), ("plain", "pow(max(1, $_), $power)"),
        )
    ), key=None),
    (("least", 0.0), ("after", 0.0), ("divide", 1.0)),
    ("least", "after", "divide", "power"),
)
#: A quantity step: its ``coins == n ? amount :`` links, then its curve.
STEP = Ladder(
    AllOf((("$coins == $_", {"coins": Number()}),)), OneOf((("amount", "$amount", {"amount": Number()}),), key=None),
    last=CURVE, into="listed", keyed="coins", least=0, stop=True, rows_after=True,
)


def _quantities(block: str, type_key: str) -> Ladder:
    """Each ``TYPE >= type_from ? step :`` link, then the step for every lower type."""
    return Ladder(
        AllOf(((f'{block}("{type_key}", $_, 0) >= $type_from', {"type_from": Int()}),)), STEP,
        closing=(("type_from", 0),), stop=True,
    )


def _rules(block: str, roll: str, types: str, quantities: str) -> Join:
    """A class's roll, with the rules of its item's type and quantity."""
    return Join({
        "roll": _roll(block, roll),
        "types": InBranch(block, types, Read(KindRule())),
        "quantities": InBranch(block, quantities, Read(_quantities(block, types))),
    }, spread=("roll",))


CLASS_DROPS = Fact(
    name="class_drops",
    at=WHOLE_FILE,
    about="the Death Bringer, Wind Walker and Arcane Cultist kill drops: who gives them, which, and how many",
    read=Join(
        {
            "bones": _rules("Summoning", "GrimoireWraith", "GrimoireBoneType", "GrimoireBoneQTYbase"),
            "dust": _roll("Windwalker", "CompassTempest"),
            "tachyons": _rules("ArcaneType", "TesseractArcanist", "ArcaneTachyonType", "ArcaneTachyonQTYbase"),
            "medallion": Collect(
                "$$$ && engine.contains(CustomLists.h.RANDOlist[$medallion_list], $_) && (DummyText3 = $medallion_item, $$$)",
                holes={"medallion_list": Int(), "medallion_item": Text()},
                anchor=Literal("TempestMedallionDropChance"), one=True,
            ),
            "novadust": Collect(
                'Windwalker("TempestNovadustChance", 0, 0) > random.randomFloat() && $_ && DropSomething($novadust_item, $$$)',
                holes={"novadust_item": Text()}, anchor=Literal("TempestNovadustChance"), one=True,
            ),
        },
        spread=("medallion", "novadust"),
    ),
    gives=ClassDrops,
    place=Place("Classes"),
)
