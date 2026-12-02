"""The Silver Jellyfish upgrades' most levels, read from the Menagerie screen's purchase.

The reader is checked on a snippet written the way the minified bundle writes it.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_7.luminous_menagerie.silver_jelly_max_levels import (
    SILVER_JELLY_MAX_LEVELS,
)

FRAGMENTS = 'c.asNumber(a.engine.getGameAttribute("CurrenciesOwned").h.ObolFragments)'
SLOT = 'a.engine.getGameAttribute("Menagerie")[0][{}]'


def purchase(at: int, most: int, tested: int, raised: int) -> str:
    level, raise_ = SLOT.format(tested), SLOT.format(raised)
    return (f'{FRAGMENTS}>=q._customBlock_MenagerieStuff("SilverJellyCosts",{at},0)&&{most}>c.asNumber({level})'
            f'&&(r=1,{raise_}=Math.round(c.asNumber({raise_})+1))')


def read(body: str) -> dict[str, Json]:
    source = f'function f(){{if(4==this._PersonalNUM){{{body}}}}}'.encode()
    return table(SILVER_JELLY_MAX_LEVELS.read(parse(source).root_node, source))


def test_each_upgrade_takes_the_most_its_purchase_tests() -> None:
    record = read(f"{purchase(1, 190, 10, 10)},{purchase(0, 100, 9, 9)}")
    assert record == {"upgrades": [{"at": 0, "slot": 9, "most": 100}, {"at": 1, "slot": 10, "most": 190}]}


def test_a_purchase_testing_another_slot_than_it_raises_refuses() -> None:
    with pytest.raises(FactNotFound):
        read(purchase(0, 100, 9, 10))
