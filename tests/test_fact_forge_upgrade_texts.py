"""The ``forge_upgrade_texts`` fact reads each pushed upgrade text, in order."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.world_1.forge.forge_upgrade_texts import FORGE_UPGRADE_TEXTS

#: The forge screen's pushes, cut to two upgrades.
SOURCE = (
    'z["scripts.ActorEvents_29"]=fg,fg.__name__="scripts.ActorEvents_29",fg.prototype=E(ta.prototype,{init:function(){'
    'this._FurnaceUpgradeText.push("NEW_FORGE_SLOT|OPENS_ANOTHER_SLOT|TO_SMELT_ORES_IN"),'
    'this._FurnaceUpgradeText.push("BAR_BONANZA|+1%_CHANCE_TO_MAKE|AN_EXTRA_BAR")}});'
)


def test_each_pushed_text_is_one_upgrade_in_order() -> None:
    raw = SOURCE.encode()
    assert FORGE_UPGRADE_TEXTS.read(parse(raw).root_node, raw) == {"upgrades": [
        {"name": "NEW_FORGE_SLOT", "description": "OPENS_ANOTHER_SLOT_TO_SMELT_ORES_IN"},
        {"name": "BAR_BONANZA", "description": "+1%_CHANCE_TO_MAKE_AN_EXTRA_BAR"},
    ]}
