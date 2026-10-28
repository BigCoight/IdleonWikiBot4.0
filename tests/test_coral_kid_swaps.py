"""The Coral Kid upgrades whose text the screen changes for a companion's owner.

The reader is checked on a snippet written the way the minified bundle writes
it; the kid's rows on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_7.coral_reef.coral_kid.coral_kid_swaps import (
    CORAL_KID_SWAPS,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.coral_reef.coral_reef import _kid


def read(body: str) -> dict[str, Json]:
    source = f"function f(){{{body}}}".encode()
    return table(CORAL_KID_SWAPS.read(parse(source).root_node, source))


def test_a_swap_for_a_companion_s_owner() -> None:
    record = read('0==s&&1==m._customBlock_Companions(0)&&(this._DT1=y.replace(this._DT1,"a_b","c_d"));')
    assert record == {"swaps": [{"upgrade": 0, "companion": 0, "phrase": "a_b", "replacement": "c_d"}]}


def test_the_first_kid_upgrade_reads_otherwise_for_king_doot_s_owner(cut: Callable[..., Version]) -> None:
    first = _kid(Source.for_version(cut()))[0]
    assert first["withCompanion"] == "King Doot"
    assert "unlocking Ballthezar who increases Gold Ball gain by 50%!" in first["textWithCompanion"]
