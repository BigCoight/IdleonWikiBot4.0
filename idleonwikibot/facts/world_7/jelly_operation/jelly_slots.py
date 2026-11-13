"""The Jelly Operation's slots, which the game keeps in ``_customBlock_JellyOperation``.

``SlotUnlocked`` collects the slots open into a list, and ``SlotPurchasesLeft``
counts the plots the player may still buy::

    for each plot bought, Research[18]:  start + across + width * down
    JellySlotz.push(77),push(95),push(78),push(96)
    0<Research[7][9]&&(push(76),push(94)),  1<Research[7][9]&&(push(75),push(93))
    SlotPurchasesLeft: Q(9)+(Q(8)+(RoG_BonusQTY(44)+(Thingies("Have_ban_j")
        +(min(3,ceil(Spelunk[18][41]/2)) [+3*EventShopOwned(57)])))) - Research[18].length

A plot is a row of ``CustomLists.Research[50]`` (a section), ``"start,across,down"``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_7.jelly_operation.jelly_slots import JellySlotsRecord
from idleonwikibot.repos._core.places import Place

PUSH = "DNSM.h.JellySlotz.push"
PLOT = '("" + CustomLists.h.Research[50][DNSM.h.JellyDN1]).split(",")'
QTY = 'JellyOperation("UpgradeQTY", ${}, 0)'


def _record(holes: dict[str, Json]) -> dict[str, Json]:
    tiers = rows(holes, "tiers")
    loops = rows(holes, "loops")
    if len(loops) != 2:
        raise FactNotFound(f"Jelly slots: {len(loops)} loops over a plot's values, not 2")
    return {
        "plot_width": holes["width"],
        "start_slots": [holes["s0"], holes["s1"], holes["s2"], holes["s3"]],
        "tier_after": [one["tier"] for one in tiers],
        "tier_slots": [[one["first"], one["second"]] for one in tiers],
        "plot_start_field": holes["f0"], "plot_across_field": loops[1]["field"], "plot_down_field": loops[0]["field"],
        "allowance_upgrades": [holes["up_a"], holes["up_b"]],
        "allowance_obstruction": holes["rog"],
        "allowance_item": holes["item"],
        "spelunk_index": holes.get("spelunk_index"), "spelunk_cap": holes.get("spelunk_cap"), "spelunk_per": holes.get("spelunk_per"),
        "shop_item": holes.get("shop_item"), "shop_each": holes.get("shop_each"),
    }


def _read(spelunk: bool, shop: bool) -> Pieces:
    """The shape of a build that adds the Spelunking term (``spelunk``) and the Event Shop's (``shop``)."""
    tail = ""
    if spelunk:
        tail = " + min($spelunk_cap, ceil(Spelunk[18][$spelunk_index] / $spelunk_per))"
    if shop:
        tail = f' + ({tail[3:]} + $shop_each * Summoning("EventShopOwned", $shop_item, 0))'
    held = f"(Thingies($item, 0, 0){tail})" if spelunk else "Thingies($item, 0, 0)"
    return Pieces(
        pieces=(
            f"{PUSH}($s0), {PUSH}($s1), {PUSH}($s2), {PUSH}($s3)",
            Each(f"$tier < Research[7][9] && ({PUSH}($first), {PUSH}($second))", least=2, into="tiers"),
            f"{PUSH}(round(DNSM.h.JellyDN2 * $width + {PLOT}[$f0] + $_))",
            Each(f"for ($_ = {PLOT}[$field]; $_ > $_; ) $$$", least=2, into="loops"),
            f'round({QTY.format("up_a")} + ({QTY.format("up_b")} + (JellyOperation("RoG_BonusQTY", $rog, 0)'
            f" + {held})) - Research[18].length)",
        ),
        holes={
            **{f"s{i}": Int() for i in range(4)}, "tier": Int(), "first": Int(), "second": Int(), "f0": Int(0, 2), "field": Int(0, 2), "width": Int(),
            "up_a": Int(), "up_b": Int(), "rog": Int(), "item": Text(),
            **({"spelunk_index": Int(), "spelunk_cap": Int(), "spelunk_per": Int()} if spelunk else {}),
            **({"shop_item": Int(), "shop_each": Int()} if shop else {}),
        },
        record=_record,
    )


JELLY_SLOTS = Fact(
    name="jelly_slots",
    at=Block("JellyOperation"),
    about="the Jelly Operation's free slots, its plots and the purchases it allows",
    read=Variants((_read(True, True), _read(True, False), _read(False, False))),
    gives=JellySlotsRecord,
    place=Place("Jelly Operation"),
)
