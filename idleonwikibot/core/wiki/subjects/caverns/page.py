"""``Module:Caverns/data.json``: every Caverns section, on one page."""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.caverns import (
    buff_caverns,
    camp,
    monuments,
    workshop,
)
from idleonwikibot.core.wiki.subjects.caverns.layers import MOST_LAYER, layer_rows
from idleonwikibot.core.wiki.subjects.caverns.scaling import grid_rows
from idleonwikibot.core.wiki.subjects.caverns.villagers import MOST_LEVEL, villager_rows
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage


def caverns_data(source: Source, version: str) -> DataPage:
    """The Caverns' data page, a key per section.

    - ``villagers``: the EXP each villager's levels take, levels 2 to ``MOST_LEVEL``;
    - ``layers``: each layered cavern's efficiency and resource per layer;
    - ``grids``: each rule-per-step table, by name, a row per step;
    - ``measurements``, ``studies``, ``sediments``: the villagers' own tables;
    - ``schematics``, ``majiks``, ``fountain``, ``cove``: the shops;
    - ``monuments``, ``braveryLines``, ``amplifiers``;
    - ``justiceCases``: every case the Justice monument can bring;
    - ``justiceEndings``: its judge's two end-of-run lines, with no chest and with some;
    - ``harp``, ``lamp``, ``jars``, ``gambit``, ``bellActions``, ``bellMethods``:
      the buff caverns.
    """
    villagers, layers = villager_rows(), layer_rows()
    payload = {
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
        "harp": buff_caverns.harp_rows(source),
        "lamp": buff_caverns.lamp_rows(source),
        "jars": buff_caverns.jar_rows(source),
        "gambit": buff_caverns.gambit_rows(source),
        "bellActions": buff_caverns.bell_action_rows(source),
        "bellMethods": buff_caverns.bell_method_rows(source),
    }
    return DataPage(
        title="Module:Caverns/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Caverns-data.json",
    )
