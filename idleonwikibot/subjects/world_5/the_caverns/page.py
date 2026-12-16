"""``Module:Caverns/data.json``: every Caverns section, on one page."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_bar_repo import (
    FountainBarFills,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_marble_price_repo import (
    FountainMarbleCosts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_sword_repo import (
    BraverySwordRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_chest_repo import (
    MonumentChestRepo,
)
from idleonwikibot.subjects.world_5.the_caverns import (
    buff_caverns,
    camp,
    monuments,
    workshop,
)
from idleonwikibot.subjects.world_5.the_caverns.bravery_sword import (
    BraverySwordCalculator,
)
from idleonwikibot.subjects.world_5.the_caverns.layers import MOST_LAYER, layer_rows
from idleonwikibot.subjects.world_5.the_caverns.monument_chest import (
    MonumentChestCalculator,
)
from idleonwikibot.subjects.world_5.the_caverns.scaling import grid_rows
from idleonwikibot.subjects.world_5.the_caverns.villagers import MOST_LEVEL, villager_rows


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The Caverns' data page, a key per section.

    - ``villagers``: the EXP each villager's levels take, levels 2 to ``MOST_LEVEL``;
    - ``layers``: each layered cavern's efficiency and resource per layer;
    - ``grids``: each rule-per-step table, by name, a row per step;
    - ``measurements``, ``studies``, ``sediments``: the villagers' own tables;
    - ``schematics``, ``majiks``, ``fountain``, ``cove``: the shops;
    - ``monuments``, ``braveryLines``, ``amplifiers``;
    - ``justiceCases``: every case the Justice monument can bring;
    - ``justiceEndings``: its judge's two end-of-run lines, with no chest and with some;
    - ``justiceChanges``: the Justice changes no one case makes (a speaker's arrival, a mark, each case);
    - ``harp``, ``lamp``, ``jars``, ``gambit``, ``bellActions``, ``bellMethods``, ``bellBonuses`` (what a
      ring raises), ``bellOdds`` (a clean's chance to unlock a method):
      the buff caverns.
    """
    villagers, layers = villager_rows(), layer_rows()
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "villagers": len(villagers),
            "villagerMostLevel": MOST_LEVEL,
            "layeredCaverns": len(layers),
            "mostLayer": MOST_LAYER,
        },
        "villagers": villagers,
        "layers": layers,
        "grids": grid_rows(),
        "measurements": camp.measurement_rows(source),
        "studies": camp.study_rows(source),
        "sediments": camp.sediment_rows(source),
        "schematics": workshop.schematic_rows(source),
        "majiks": workshop.majik_rows(source),
        "fountain": workshop.fountain_rows(source),
        "cove": workshop.cove_rows(source),
        "monuments": monuments.monument_rows(source),
        "braveryLines": monuments.bravery_lines(source),
        "amplifiers": monuments.amplifier_rows(source),
        "justiceCases": monuments.justice_case_rows(source),
        "justiceEndings": monuments.justice_endings(source),
        "justiceChanges": monuments.justice_change_rows(source),
        "harp": buff_caverns.harp_rows(source),
        "lamp": buff_caverns.lamp_rows(source),
        "jars": buff_caverns.jar_rows(source),
        "gambit": buff_caverns.gambit_rows(source),
        "bellActions": buff_caverns.bell_action_rows(source),
        "bellMethods": buff_caverns.bell_method_rows(source),
        "bellBonuses": buff_caverns.bell_bonus_rows(source),
        "bellOdds": buff_caverns.bell_odds(source),
    }


class Caverns(Subject):
    """``Module:Caverns/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Caverns`` draws them itself."""

    place = Place("The Caverns")

    villagers = Table("_villagers_rows", key="villager", notes=False)
    layers = Table("_layers_rows", key="cavern", notes=False)
    measurements = Table("_measurements_rows", key="position", notes=False)
    studies = Table("_studies_rows", key="name", notes=False)
    sediments = Table("_sediments_rows", key="sediment", notes=False)
    schematics = Table("_schematics_rows", key="name", notes=False)
    cove = Table("_cove_rows", key="name", notes=False)
    monuments = Table("_monuments_rows", key="name", notes=False)
    amplifiers = Table("_amplifiers_rows", key="name", notes=False)
    justiceCases = Table("_justiceCases_rows", key="case", notes=False)  # noqa: N815 - the module's name for the table
    justiceChanges = Table("_justiceChanges_rows", key="at", notes=False)  # noqa: N815 - the module's name for the table
    lamp = Table("_lamp_rows", key="name", notes=False)
    gambit = Table("_gambit_rows", key="bonus", notes=False)
    bellActions = Table("_bellActions_rows", key="name", notes=False)  # noqa: N815 - the module's name for the table
    bellMethods = Table("_bellMethods_rows", key="method", notes=False)  # noqa: N815 - the module's name for the table
    bellBonuses = Table("_bellBonuses_rows", key="bonus", notes=False)  # noqa: N815 - the module's name for the table
    values = Table("_no_rows", key="key", notes=False, values="_page_values")
    braverySword = Values(BraverySwordRepo, row=BraverySwordCalculator)  # noqa: N815 - the module's name for the table
    monumentChests = Values(MonumentChestRepo, row=MonumentChestCalculator)  # noqa: N815 - the module's name for the table
    fountainMarble = Values(FountainMarbleCosts, group="group")  # noqa: N815 - the module's name for the table
    fountainBars = Values(FountainBarFills)  # noqa: N815 - the module's name for the table

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _villagers_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["villagers"])

    def _layers_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["layers"])

    def _measurements_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["measurements"])

    def _studies_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["studies"])

    def _sediments_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["sediments"])

    def _schematics_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["schematics"])

    def _cove_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["cove"])

    def _monuments_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["monuments"])

    def _amplifiers_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["amplifiers"])

    def _justiceCases_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["justiceCases"])

    def _justiceChanges_rows(self) -> list[dict[str, Any]]:  # noqa: N802 - the table's name
        return list(self._found()["justiceChanges"])

    def _lamp_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["lamp"])

    def _gambit_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["gambit"])

    def _bellActions_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["bellActions"])

    def _bellMethods_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["bellMethods"])

    def _bellBonuses_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["bellBonuses"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("grids", "majiks", "fountain", "braveryLines", "justiceEndings", "harp", "jars",
                                               "bellOdds")}
