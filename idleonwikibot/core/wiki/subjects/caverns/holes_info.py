"""`HolesInfo`: the Caverns' catch-all table, and the entries the pages read.

`HolesInfo` is a list of 77 lists, each a different thing. The index of every
entry read here is named once, below, with the rule that reads it where the
game's own logic names one. Text is published as the game writes it, with the
underscore made a space; every other mark (``{`` ``}`` ``@`` ``|`` ``$``) is
left for the module to draw.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source

#: The rocks the Well must clear to open each sediment after the first.
SEDIMENT_ROCKS = 21
#: Monument names, and the hours at which each bonus of a monument unlocks.
MONUMENT_HOURS = 30
#: Each monument's unlock bonuses, in hour order, eight per monument.
MONUMENT_UNLOCKS = 31
#: The rewards a monument can give; ``MonumentROGbonuses`` reads them.
MONUMENT_REWARDS = 32
#: The stat each measurement's multi is read from, by `MEASUREMENT_STATS` index.
MEASUREMENT_STAT = 52
#: The names of those stats.
MEASUREMENT_STATS = 53
#: What each measurement gives.
MEASUREMENT_BONUSES = 54
#: What each measurement is paid in, as an index into the Hole's resources.
MEASUREMENT_CURRENCY = 50
#: Each Cosmo majik's enhance cap, one list per group; ``EnhanceMaxLV`` reads it.
ENHANCE_MAX = 56
#: What each cavern's study with Bolaia gives, and its value per level
#: (``StudyBolaiaBonuses``).
STUDY_BONUSES = 69
STUDY_VALUES = 70
#: The caverns' short names, in cavern order.
CAVERN_NAMES = 68

#: A name the game gives a cavern it has not made yet.
UNMADE = "BRUH"


def holes_info(source: Source) -> list[Any]:
    """The whole of `HolesInfo`, for the build ``source`` reads."""
    entries: list[Any] = source.version.section("HolesInfo")
    return entries


def said(text: object) -> str:
    """The game's text with the underscore made a space, and nothing else."""
    return str(text).replace("_", " ")


def number(text: object) -> float | int:
    """A number the game stores as a string: whole where it is whole."""
    value = float(str(text))
    return int(value) if value.is_integer() else value
