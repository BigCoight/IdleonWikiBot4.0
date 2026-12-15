"""Each forge upgrade's name and text, as the upgrade tab writes them.

The forge screen pushes one packed text per upgrade, in the upgrade's order
(``FurnaceLevels[n]`` is upgrade ``n``'s level)::

    this._FurnaceUpgradeText.push("NEW_FORGE_SLOT|OPENS_ANOTHER_SLOT|TO_SMELT_ORES_IN")

The first part is the name, the rest the description's lines.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.holes import Words
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ForgeUpgradeText(Model):
    """One of ``ForgeUpgradeTextsRecord.upgrades``: the game's words, underscores and all."""

    name: str
    #: The description's lines, joined with a space.
    description: str


class ForgeUpgradeTextsRecord(Model):
    """The ``forge_upgrade_texts`` record, one entry per upgrade in its order."""

    upgrades: list[ForgeUpgradeText]


def _record(holes: dict[str, Json]) -> Record:
    upgrades: list[Json] = []
    for packed in entries(holes, "text"):
        name, *lines = (dug(one, str) for one in entries(packed))
        upgrades.append({"name": name, "description": "_".join(lines)})
    return {"upgrades": upgrades}


FORGE_UPGRADE_TEXTS = Fact(
    name="forge_upgrade_texts",
    at=WHOLE_FILE,
    about="each forge upgrade's name and text, as the upgrade tab writes them",
    read=Pieces(
        (Each("this._FurnaceUpgradeText.push($text)"),),
        holes={"text": Words("|", least=2)},
        anchor=Screen(named="scripts.ActorEvents_29"),
        record=_record,
    ),
    gives=ForgeUpgradeTextsRecord,
    place=Place("Forge"),
)
