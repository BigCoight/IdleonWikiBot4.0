"""Which Spelunking haul each World 7 material item counts, read from the code that counts it.

The reader is checked on snippets written the way the minified bundle writes them.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_7.spelunking.spelunking_material_hauls import (
    SPELUNKING_MATERIAL_HAULS,
)

SPELUNK = 'a.engine.getGameAttribute("Spelunk")'
LETTER = 'a.engine.getGameAttribute("Number2Letter").indexOf(this._GenINFO[78][Math.round(2*s)])'
HAUL = (f"function h(){{{SPELUNK}[19][Math.round({LETTER}-8)]=c.asNumber({SPELUNK}[19][Math.round({LETTER}-8)])"
        f"+c.asNumber(this._GenINFO[78][Math.round(2*s+1)])}}")


def counts(slot: str) -> str:
    return (f'function g(){{for(var e=0,i={SPELUNK}[19].length;e<i;)t=e++,s=this._ItemsAndStorageOWNED,'
            f'o=Math.max(0,c.asNumber({SPELUNK}[{slot}][t])),s.h["W7item"+t]=o,_=this._JustStorageOWNED,'
            f'r=Math.max(0,c.asNumber({SPELUNK}[{slot}][t])),_.h["W7item"+t]=r}}')


def read(body: str) -> dict[str, Json]:
    source = body.encode()
    return table(SPELUNKING_MATERIAL_HAULS.read(parse(source).root_node, source))


def test_an_item_counts_the_haul_its_slot_is_offset_to() -> None:
    assert read(HAUL + counts("19")) == {"prefix": "W7item", "offset": 8}


def test_counts_of_another_store_are_refused() -> None:
    with pytest.raises(FactNotFound):
        read(HAUL + counts("18"))
