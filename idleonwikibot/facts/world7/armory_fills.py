"""What the Royal Armory's descriptions are filled with, as the Armory screen computes it.

The screen draws each upgrade's text with ``{`` replaced by the upgrade's bonus
(its level times ``ArmoryUpg`` column 5), ``}`` by one plus that bonus in
hundredths, and ``$`` by a value computed per upgrade in a chain of branches
keyed by the upgrade's row::

    0==ROW && replace("$", RoyalG("ResNodes_LVUPbon"))
    1==ROW && replace("$", round(100 * (1 + RoyalG("OutpostPurifyBonus")/100)) / 100)
    ...
    68==ROW && (36==RoyalG[2][68] ? "None._You've_recruited_them_all!" :
                ["Commander","Knight","Priest"][DT2[level]] + "_for_World_" + DT3[level])

**A branch computes from constants held nowhere else**, in the ``RoyalG``
functions it calls (``UnitSpecEffect``, ``SupportEXP``, ``MarbleDrop`` ...).
This reads the rows the chain has a branch for and each constant a branch's
formula is built on; the formulas' shapes are the subject module's
(:mod:`subjects.royal_armory`), which states them.

Each constant is a piece of the canonical tree around ``"ArmoryUpgBonus"``
(:mod:`facts.shapes.pieces`), so a renamed receiver or loop variable reads the
same; a piece found nowhere, or found twice with different values, refuses.
**The rows are read in the chain alone**, the statements after the screen
reads the bonus it fills ``{`` with (:meth:`facts.shapes.fills.Fills.following`):
the same draw tests rows for other reasons before it, and its click handler
after.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Strings
from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.facts.shapes.holes import Int, Number, Text, Words
from idleonwikibot.facts.shapes.join import Following, Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, number
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_6.royal_armory.armory_fills import (
    ArmoryFills,
    MarbleDrops,
)
from idleonwikibot.repos._core.places import Place

#: The row a drawn shelf holds, as the chain tests it.
ROW = "CustomLists.h.Research[43][round(this._GenINFO[196] + $_)]"

#: An upgrade's bonus, as the formulas read it.
BONUS = 'RoyalG("ArmoryUpgBonus", {}, 0)'

#: Outposting's curve of the outposts held, without its most.
CURVE = (
    'max(1, RoyalG("TotalStatz", 4, 0) - $offset{0}) '
    '/ (max(1, RoyalG("TotalStatz", 4, 0) - $offset{0}) + $half{0})'
)

ROWS = Int()
#: A constant a formula is built on.
CONSTANT = Number()


def _outposting(holes: dict[str, Json]) -> Record:
    """Compounding Outposting's four choices and the curve each follows.

    Raises:
        FactNotFound: If the choices and the curves differ in number, or the
            curves share no one offset and half.
    """
    names = [dug(one, str) for one in entries(holes, "outpost_names")]
    curves = sorted(
        list(zip(
            _ints(holes, "choice"), _ints(holes, "offset"), _ints(holes, "half"),
            [number(one) for one in entries(holes, "most")], strict=True,
        ))
        + [(choice, offset, half, 1.0) for choice, offset, half in zip(
            _ints(holes, "choice_one"), _ints(holes, "offset_one"), _ints(holes, "half_one"), strict=True)]
    )
    if len(curves) != len(names):
        raise FactNotFound(f"OutpostROGbon: {len(curves)} curves for {len(names)} choices")
    offsets = {one[1] for one in curves}
    halves = {one[2] for one in curves}
    if len(offsets) != 1 or len(halves) != 1:
        raise FactNotFound("OutpostROGbon's curves do not share one offset and half")
    return {
        "names": [spaced(one.removeprefix("x_")) for one in names],
        "most": [float(one[3]) for one in curves],
        "outposts_offset": offsets.pop(),
        "half": halves.pop(),
    }


def _ints(holes: dict[str, Json], name: str) -> list[int]:
    return [dug(one, int) for one in entries(holes, name)]


def _record(holes: dict[str, Json]) -> Record:
    """The record, in the order the subject module reads it."""
    return {
        "rows": [*sorted(set(_ints(holes, "row")))],
        "ranges": [[low, high] for low, high in sorted(set(zip(_ints(holes, "low"), _ints(holes, "high"), strict=True)))],
        "units": {
            "kinds": holes["kinds"],
            "kind_by_level": [int(dug(one, str)) for one in entries(holes, "kind_by_level")],
            "world_by_level": [int(dug(one, str)) for one in entries(holes, "world_by_level")],
            "all_recruited": holes["all_recruited"],
        },
        "outposting": _outposting(holes),
        "rank_line": {"text": dug(holes, str, "rank_head") + "X" + dug(holes, str, "rank_tail"), "step_from": holes["step_from"]},
        "rank_exp_rows": {"first": holes["first"], "rate": [int(one) for one in dug(holes, str, "rate")]},
        "rate_units": [int(dug(one, str)) for one in entries(holes, "rate_units")],
        "unit_rows": {str(unit): row for unit, row in zip(entries(holes, "unit"), entries(holes, "unit_row"), strict=True)},
        **{
            name: holes[name]
            for name in (
                "peacetime_rate", "peacetime_divisor", "worker_base", "guard_base",
                "militia_base", "militia_row", "support_base", "support_row",
                "savage_base", "savage_row", "purify_base", "grade_bonus",
                "parchment_row", "parchment_chance", "surplus_row", "recycle_cap", "marble_base", "marble_growth",
            )
        },  # fmt: skip
    }


#: Where the chain starts: the bonus the screen fills ``{`` with.
CHAIN = Fills(anchor=Literal("ArmoryUpgBonus"), start='this._DN3 = RoyalG("ArmoryUpgBonus", $row, 0)')

#: The chain's rows: one row, or an inclusive range.
ROW_TESTS = Pieces(
    pieces=(Each(f"{ROW} == $row"), Each(f"{ROW} >= $low && $high >= {ROW} && $_")),
    holes={"row": ROWS, "low": ROWS, "high": ROWS},
)

#: The constants the chain's formulas stand on, wherever the code keeps them.
CONSTANTS = Pieces(
    anchor=Literal("ArmoryUpgBonus"),
    pieces=(
        # Kingdom Sovereignty: the next unit's kind and world, by level.
        Same("RoyalG[2][68] == $all_recruited"),
        Same(
            '$_ = $kind_by_level, $_ = $world_by_level, $_ = $_.replace($_, "$", '
            '$kinds[$_.split(",")[RoyalG[2][68]]] + ("_for_World_" + $_.split(",")[RoyalG[2][68]]))'
        ),
        # Compounding Outposting: the choices' names, and each one's curve.
        # The names joined onto the multiplier, not the screen's own labels.
        Same('$$$ + "" + $outpost_names[RoyalG[3][2]]'),
        Each(f"$choice == $_ ? {CURVE.format('')} * $most + 1 : $_"),
        Each(f"$choice_one == $_ ? {CURVE.format('_one')} + 1 : $_", least=0),
        # Trading Rank's line, and the rank-EXP rows' map.
        Same(f"$rank_head + round($step_from - {BONUS.format(71)}) + $rank_tail"),
        Same('RoyalG("BarExpRate_Base", $rate.split("")[round($_ - $first)], 0)'),
        Same('RoyalG("UnitSpecEffect", $rate_units[$_], 0)'),
        Each(f"$unit == $_ ? {BONUS.format('$unit_row')} : $_"),
        Same('RoyalG("BarExpRate_Base", $peacetime_rate, 0) / $peacetime_divisor'),
        # The RoyalG constants each formula stands on.
        Same(f"$_ == 0 ? {BONUS.format(19)} + $worker_base : $_"),
        Same(f"$_ == 2 ? {BONUS.format(21)} + $guard_base : $_"),
        Same(f"$_ == 4 ? $militia_base * (1 + {BONUS.format('$militia_row')} / 100) * $$$ : $_"),
        Same(
            'if ($_ == "SupportEXP" || $_ == "SupportCollection") '
            f"{{ return $support_base * (1 + {BONUS.format('$support_row')} / 100) + $$$ }}"
        ),
        Same(
            'if ($_ == "SavageCollection") '
            f"{{ return $savage_base * (1 + {BONUS.format('$savage_row')} / 100) }}"
        ),
        Same(f'if ($_ == "OutpostPurifyBonus") {{ return {BONUS.format(1)} + $purify_base }}'),
        Same('if ($_ == "ResNodes_LVUPbon") { return $grade_bonus }'),
        Same(
            f'if ($_ == "ParchmentDrop") {{ return {BONUS.format("$parchment_row")} >= 1 '
            f"? $parchment_chance * (1 + ({BONUS.format('$surplus_row')} + $$$) / 100) : $_ }}"
        ),
        Same('if ($_ == "ParchmentRecycle") { return min($recycle_cap, $_) }'),
        Same("1 / ($marble_base + $marble_growth * pow($_, 2))"),
    ),
    holes={
        "all_recruited": Int(),
        "kind_by_level": Words(","), "world_by_level": Words(","), "kinds": Strings(),
        "outpost_names": Strings(),
        "choice": Int(), "offset": Int(), "half": Int(), "most": Number(),
        "choice_one": Int(), "offset_one": Int(), "half_one": Int(),
        "rank_head": Text(), "step_from": Int(), "rank_tail": Text(),
        "rate": Text(), "first": ROWS,
        "rate_units": Strings(),
        "unit": Int(), "unit_row": ROWS,
        "peacetime_rate": Int(), "peacetime_divisor": CONSTANT,
        "worker_base": CONSTANT, "guard_base": CONSTANT,
        "militia_base": CONSTANT, "militia_row": ROWS,
        "support_base": CONSTANT, "support_row": ROWS,
        "savage_base": CONSTANT, "savage_row": ROWS,
        "purify_base": CONSTANT, "grade_bonus": CONSTANT,
        "parchment_row": ROWS, "parchment_chance": Number(), "surplus_row": ROWS,
        "recycle_cap": Number(), "marble_base": CONSTANT, "marble_growth": CONSTANT,
    },  # fmt: skip
)


ARMORY_FILLS = Fact(
    name="armory_fills",
    at=WHOLE_FILE,
    about="what the Royal Armory's upgrade texts are filled with",
    read=Join({"rows": Following(CHAIN, ROW_TESTS), "constants": CONSTANTS}, flat=True, record=_record),
    gives=ArmoryFills,
    place=Place("Royal Armory"),
)


#: A kill rolls the Royal Marble of its map's world: ``MarbleDrop`` at
#: ``floor(map / span)``, times ``max(1, early - marbles found)``, and drops
#: the item named by the stem and that world.
MARBLE_DROPS = Fact(
    name="marble_drops",
    at=WHOLE_FILE,
    about="how a kill rolls a Royal Marble",
    read=Variants(tuple(
        Pieces(
            anchor=(Literal("MarbleDrop"),),
            pieces=(
                f'random.randomFloat() < {factor}RoyalG("MarbleDrop", floor(CurrentMap / $map_span), 0)'
                " * max(1, $early - RoyalG[3][5])",
                "DropSomething($item_stem + floor(CurrentMap / $map_span), $$$)",
            ),
            holes={"map_span": Int(), "early": Number(), "item_stem": Text(), **scale},
            record=lambda holes: {name: holes[name] for name in ("map_span", "early", "item_stem", "scale") if name in holes},
        )
        # The roll as written, then with a factor on it (1.20c to 1.21).
        for factor, scale in (("", {}), ("$scale * ", {"scale": Number()}))
    )),
    gives=MarbleDrops,
    place=Place("Royal Armory"),
)
