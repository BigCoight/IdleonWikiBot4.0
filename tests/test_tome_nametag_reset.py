"""The length of the Tome's nametag claim interval, and the Tome table that
publishes it.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.account.tome.tome_nametag_reset import TOME_NAMETAG_RESET
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.tome.tome import Tome

ACCOUNT = 'a.engine.getGameAttribute("OptionsListAccount")[448]'
NOW = 'c.asNumber(a.engine.getGameAttribute("TimeAway").h.GlobalTime)'


def test_the_interval_is_read() -> None:
    source = f"function f(){{{ACCOUNT}=Math.floor({NOW}/2628e3)}}".encode()
    assert TOME_NAMETAG_RESET.read(parse(source).root_node, source) == {"seconds": 2628000.0}


def test_another_slot_is_refused() -> None:
    source = f'function f(){{a.engine.getGameAttribute("OptionsListAccount")[447]=Math.floor({NOW}/2628e3)}}'.encode()
    with pytest.raises(FactNotFound):
        TOME_NAMETAG_RESET.read(parse(source).root_node, source)


def test_publishes_the_interval(cut: Callable[..., Version]) -> None:
    tables = json.loads(Tome(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    assert tables["nametagReset"]["rows"] == [{"seconds": 2628000}]
