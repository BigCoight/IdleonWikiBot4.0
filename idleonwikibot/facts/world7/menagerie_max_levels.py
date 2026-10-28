"""The max levels a Luminous Menagerie unlock raises, read as ``max_level_rules`` reads the rest.

- ``CoralReef.MaxLevel``: the Reef screen sets one coral's (``row``) max level
  from ``base`` to more when a Menagerie unlock is owned::

      MenagerieStuff("UnlockOwned", 9, 0) == 1 && CoralReef[3][1] == 12 && (CoralReef[3][1] = "15", ...)

- ``Breeding.ShinyLevel``: a pet's shiny level counts to ``base`` (the loop's
  bound plus the level it starts at) and the unlock's levels more::

      t = round(MenagerieStuff("UnlockOwned", 11, 0) * 10 + 19)

A build before the Menagerie holds neither, and this fact is then refused alone.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, table
from idleonwikibot.models._core.max_level_rules import MenagerieMaxLevels
from idleonwikibot.repos._core.places import Place

#: The Reef screen rewrites one coral's max level when a Menagerie unlock is owned.
CORAL = Pieces(
    ('MenagerieStuff("UnlockOwned", $unlock, 0) == 1 && CustomLists.h.CoralReef[$coral][1] == $from',
     "CustomLists.h.CoralReef[$coral][1] = $to"),
    holes={"unlock": Int(), "coral": Int(), "from": Int(), "to": Text()},
    anchor=Literal("ReefBGtop.png"),
)

#: A pet's shiny level counts up to a base plus a Menagerie unlock's levels.
SHINY = Pieces(
    ('round($base + $times * MenagerieStuff("UnlockOwned", $unlock, 0))',),
    holes={"base": Int(), "times": Int(), "unlock": Int()},
    anchor=Literal("SpecialPassives"),
)

#: The keys the two read under: a coral's row, and the shiny level.
CORAL_RULE, SHINY_RULE = "CoralReef.MaxLevel", "Breeding.ShinyLevel"


def _unlocked(base: int, times: int, unlock: int) -> dict[str, Json]:
    return {"base": base, "sources": [{"block": "MenagerieStuff", "bonus": "UnlockOwned", "number": unlock, "times": times}]}


def _record(parts: dict[str, Json]) -> Record:
    """The two rules, in ``max_level_rules``' shape.

    Raises:
        FactNotFound: If the reef's new max level is no number.
    """
    coral, shiny = table(parts, "coral"), table(parts, "shiny")
    if not str(coral["to"]).isdigit():
        raise FactNotFound(f"the reef sets a coral's max level to {coral['to']!r}, which is no number")
    return {"rules": {
        CORAL_RULE: {
            **_unlocked(dug(coral, int, "from"), int(dug(coral, str, "to")) - dug(coral, int, "from"), dug(coral, int, "unlock")),
            "row": coral["coral"],
        },
        SHINY_RULE: _unlocked(dug(shiny, int, "base") + 1, dug(shiny, int, "times"), dug(shiny, int, "unlock")),
    }}


MENAGERIE_MAX_LEVELS = Fact(
    name="menagerie_max_levels",
    at=WHOLE_FILE,
    about="the max levels a Luminous Menagerie unlock raises",
    read=Join({"coral": CORAL, "shiny": SHINY}, record=_record),
    gives=MenagerieMaxLevels,
    place=Place("Luminous Menagerie"),
)
