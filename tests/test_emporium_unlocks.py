"""What a Jade Emporium upgrade unlocks elsewhere, read from the code that tests it.

The reader is checked on a snippet written the way the minified bundle writes
it; the emporium rows on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_6.sneaking.jade_emporium.emporium_unlocks import (
    EMPORIUM_UNLOCKS,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_6.sneaking.sneaking import _payload

LISTS = 'a.engine.getGameAttribute("CustomLists").h'
OWNED = 'm._customBlock_Ninja("EmporiumBonus",{},0)'
SNIPPET = (
    f"for(var t=0;4>t;){{var i=t++;{LISTS}.LabMainBonus.length<15+i&&1=={OWNED.format('Math.round(8+i)')}"
    f"&&{LISTS}.LabMainBonus.push({LISTS}.NinjaInfo[25+i])}}"
    f"1=={OWNED.format(34)}&&({LISTS}.IslandInfobox[14][2]=4);"
    f"(18<=x&&20>=x&&1!={OWNED.format(37)})&&(x=1);"
)


def read(body: str) -> dict[str, Json]:
    source = f"function f(){{{body}}}".encode()
    return table(EMPORIUM_UNLOCKS.read(parse(source).root_node, source))


def test_a_lab_bonus_a_set_value_and_a_range() -> None:
    assert read(SNIPPET) == {
        "lab": [{"upgrade": 8 + at, "row": 25 + at} for at in range(4)],
        "sets": [{"upgrade": 34, "list": "IslandInfobox", "at": [14, 2], "value": 4}],
        "ranges": [{"upgrade": 37, "from": 18, "to": 20}],
    }


def test_the_emporium_rows_carry_what_they_unlock(cut: Callable[..., Version]) -> None:
    build = cut()
    rows = {row["name"]: row for row in _payload(Source.for_version(build), build.version)["emporium"]}
    assert rows["The Artifact Matrix"]["labBonus"] == "Artifact Attraction"
    assert rows["Brighter Lighthouse Bulb"]["artifacts"][1:] == ["The Onyx Lantern", "The Shim Lantern",
                                                                 "The Winz Lantern"]
    assert rows["Laboratory Bling"]["jewels"] == ["Pure Opal Rhinestone", "Pure Opal Navette", "Pure Opal Rhombol"]
    assert rows["MSA Expander I"]["msaPerTenWaves"] == 1.75
