"""The cauldron screen's chain of tab names, read by the ``cauldron_names`` shape."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.world_2.alchemy.cauldron_names import CAULDRON_NAMES

SCREEN = (
    'function draw(e) { -1 == this._GenINFO[72] ? (this._DummyText = "CAULDRONS", e.setFont(c.getFont(253)))'
    ' : 0 == this._GenINFO[72] ? (this._DummyText = "POWER_CAULDRON", e.setFont(c.getFont(247)))'
    ' : 1 == this._GenINFO[72] && (this._DummyText = "QUICC_CAULDRON", e.setFont(c.getFont(248))); }'
)


def test_each_tab_past_the_title_is_a_group() -> None:
    source = SCREEN.encode()
    record = CAULDRON_NAMES.read(parse(source).root_node, source)
    assert record == {"names": {"0": "POWER_CAULDRON", "1": "QUICC_CAULDRON"}}
