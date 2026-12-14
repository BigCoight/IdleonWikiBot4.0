"""The Jelly Operation's slots: the code fact and the three repositories drawn from it.

The fact is checked on code written the way the minified bundle writes it, in
each form the game has had; the repositories on literal sections.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_7.jelly_operation.jelly_slots import JELLY_SLOTS
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.jelly_operation.jelly_free_slot_repo import (
    JellyFreeSlotRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_plot_repo import (
    PLOTS,
    JellyPlotRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_slot_purchase_repo import (
    JellySlotPurchaseRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_slot_source_view import (
    JellySlotSourceView,
)

JO = "q._customBlock_JellyOperation"
DNSM = 'a.engine.getGameAttribute("DNSM")'
RESEARCH = 'a.engine.getGameAttribute("Research")'
PUSH = f"{DNSM}.h.JellySlotz.push"
PLOT = (
    '(""+h.string(a.engine.getGameAttribute("CustomLists").h.Research[50]'
    f'[0|c.asNumber({DNSM}.h.JellyDN1)])).split(",")'
)

#: The two terms the newest builds add to the purchases the player is allowed.
SPELUNK = (
    'Math.min(3,Math.ceil(c.asNumber(a.engine.getGameAttribute("Spelunk")[18][41])/2))'
)
SHOP = '3*m._customBlock_Summoning("EventShopOwned",57,0)'


def slot_code(allowance: str) -> bytes:
    """``SlotUnlocked`` and ``SlotPurchasesLeft`` with ``allowance`` for the Thingies term onward."""
    unlocked = (
        f'if("SlotUnlocked"==e){{if(i={DNSM},!Object.prototype.hasOwnProperty.call(i.h,"JellySlotz")){{var s=[];'
        f'for(({DNSM}).h.JellySlotz=s,e=0,i=a.engine.getGameAttribute("CustomLists").h.Research[50].length;e<i;)'
        f"if(s=e++,{DNSM}.h.JellyDN1=s,D.contains({RESEARCH}[18],s)){{s=0;"
        f"for(var r=0|c.asNumber({PLOT}[2]);s<r;){{var _=s++;{DNSM}.h.JellyDN2=_,_=0;"
        f"for(var o=0|c.asNumber({PLOT}[1]);_<o;){{var u=_++;"
        f"{PUSH}(Math.round(c.asNumber({PLOT}[0])+u+18*c.asNumber({DNSM}.h.JellyDN2)))}}}}}}"
        f"{PUSH}(77),{PUSH}(95),{PUSH}(78),{PUSH}(96),"
        f"0<c.asNumber({RESEARCH}[7][9])&&({PUSH}(76),{PUSH}(94)),"
        f"1<c.asNumber({RESEARCH}[7][9])&&({PUSH}(75),{PUSH}(93))}}"
        f"return D.contains({DNSM}.h.JellySlotz,t)?1:0}}"
    )
    purchases = (
        f'if("SlotPurchasesLeft"==e)return Math.round({JO}("UpgradeQTY",9,0)+({JO}("UpgradeQTY",8,0)'
        f'+({JO}("RoG_BonusQTY",44,0)+{allowance}))-{RESEARCH}[18].length);'
    )
    return f"function f(e,t,i){{{unlocked}{purchases}}}".encode()


THINGIES = 'm._customBlock_Thingies("Have_ban_j",0,0)'
WITH_SHOP = f"({THINGIES}+({SPELUNK}+{SHOP}))"
WITH_SPELUNK = f"({THINGIES}+{SPELUNK})"


def read(allowance: str) -> dict[str, Json]:
    source = slot_code(allowance)
    return table(JELLY_SLOTS.read(parse(source).root_node, source))


def test_the_slots_are_read() -> None:
    record = read(WITH_SHOP)
    assert (record["plot_width"], record["start_slots"]) == (18, [77, 95, 78, 96])
    assert (record["tier_after"], record["tier_slots"]) == ([0, 1], [[76, 94], [75, 93]])
    assert (
        record["plot_start_field"],
        record["plot_across_field"],
        record["plot_down_field"],
    ) == (0, 1, 2)
    assert (
        record["allowance_upgrades"],
        record["allowance_obstruction"],
        record["allowance_item"],
    ) == ([9, 8], 44, "Have_ban_j")
    assert (
        record["spelunk_index"],
        record["spelunk_cap"],
        record["shop_item"],
        record["shop_each"],
    ) == (41, 3, 57, 3)


def test_every_older_form_of_the_purchases_is_read() -> None:
    spelunk = read(WITH_SPELUNK)
    assert (spelunk["spelunk_index"], spelunk["shop_item"]) == (41, None)
    oldest = read(THINGIES)
    assert (oldest["spelunk_index"], oldest["shop_item"], oldest["allowance_item"]) == (
        None,
        None,
        "Have_ban_j",
    )


def test_a_plot_whose_values_are_read_in_another_order_is_refused() -> None:
    source = slot_code(WITH_SHOP).replace(b"[2]", b"[3]", 1)
    with pytest.raises(FactNotFound):
        JELLY_SLOTS.read(parse(source).root_node, source)


class BuildVersion(Protocol):
    """``tmp_build``: a throwaway build holding each keyword as a section."""

    def __call__(self, **sections: object) -> Version: ...


def record_of(allowance: str) -> dict[str, Json]:
    """The ``jelly_slots`` record as a build holds it."""
    return read(allowance)


def test_free_slots_are_the_start_and_each_tier(tmp_build: BuildVersion) -> None:
    version = tmp_build(_customblocks={"jelly_slots": record_of(WITH_SHOP)})
    found = JellyFreeSlotRepo.load(version)
    assert [(one.source, one.number, one.slots) for one in found.as_list] == [
        ("start", 0, [77, 95, 78, 96]),
        ("obstruction", 1, [76, 94]),
        ("obstruction", 2, [75, 93]),
    ]


def test_a_plot_opens_its_block_of_the_board(tmp_build: BuildVersion) -> None:
    empty: list[str] = []
    research = [empty] * PLOTS + [["0,5,1", "67,1,4", "72,3,2"]]
    version = tmp_build(
        _customblocks={"jelly_slots": record_of(WITH_SHOP)}, Research=research
    )
    plots = JellyPlotRepo.load(version).as_list
    assert [one.slots for one in plots] == [
        [0, 1, 2, 3, 4],
        [67, 85, 103, 121],
        [72, 73, 74, 90, 91, 92],
    ]
    assert [one.number for one in plots] == [1, 2, 3]


def test_the_purchase_terms_follow_the_code(tmp_build: BuildVersion) -> None:
    full = JellySlotPurchaseRepo.load(
        tmp_build(
            _customblocks={"jelly_slots": record_of(WITH_SHOP)},
        )
    )
    assert [(one.kind, one.reference) for one in full.as_list] == [
        ("upgrade", "9"),
        ("upgrade", "8"),
        ("obstruction", "44"),
        ("bundle", "ban_j"),
        ("legend talent", "41"),
        ("event shop", "57"),
    ]
    oldest = JellySlotPurchaseRepo.load(
        tmp_build(_customblocks={"jelly_slots": record_of(THINGIES)})
    )
    assert [one.kind for one in oldest.as_list] == [
        "upgrade",
        "upgrade",
        "obstruction",
        "bundle",
    ]


def test_every_purchase_term_is_named(newest: Callable[[], Version]) -> None:
    version = newest()
    terms = JellySlotPurchaseRepo.load(version).items()
    sources = dict(JellySlotSourceView.load(version).items())
    # Every term the code adds is joined to the row it reads, and says when it gives.
    assert sorted(sources) == sorted(key for key, _ in terms)
    for one in sources.values():
        assert one.title and one.how in {"level", "levels", "removed", "bought", "owned"}
        assert (one.picture is not None) == (one.kind == "bundle")
