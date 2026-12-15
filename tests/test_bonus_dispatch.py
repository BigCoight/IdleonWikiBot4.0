"""A source's dispatch names the term's leading arguments, each a choice of values;
a match joins fields with ``:`` as a key joins arguments."""

from __future__ import annotations

from idleonwikibot.core.bonuses.resolve import Source
from idleonwikibot.core.bonuses.row_reads import dispatches
from idleonwikibot.core.bonuses.row_reads import values_at as field_values
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.extract.game_values import JsonLike


def test_a_dispatch_names_one_value_per_leading_argument() -> None:
    assert dispatches("BasketUpgQTY", ("BasketUpgQTY", 99, 6))
    assert dispatches("BasketUpgQTY,1|99", ("BasketUpgQTY", 99.0, 6))
    assert not dispatches("BasketUpgQTY,0", ("BasketUpgQTY", 99, 6))
    assert not dispatches("BasketUpgQTY,0", ("BasketUpgQTY",))


def test_the_market_second_page_reads_the_row_eight_on() -> None:
    page_two = Source(call="FarmingStuffs", dispatch="BasketUpgQTY,1|99", key=2, key_offset=-8,
                      repository="FarmingMarketUpgradeRepo", evidence="e")
    term = Term("call", "FarmingStuffs", ("BasketUpgQTY", 99, 6))
    assert page_two.reads(term)
    assert page_two.key_of(term) == 14
    assert not page_two.reads(Term("call", "FarmingStuffs", ("BasketUpgQTY", 0, 6)))


def test_fields_joined_with_a_colon_are_one_value_as_a_joined_key_is() -> None:
    row: dict[str, JsonLike] = {"group": 2, "position": 5.0, "name": "Come 'ere Critters!"}
    assert field_values(row, "group:position") == [("2:5", None)]
    assert field_values(row, "group:missing") == []
