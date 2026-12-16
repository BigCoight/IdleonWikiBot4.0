"""What each Arcade reward hands out, from the code that grants it."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.facts.world_2.arcade.arcade_grants import (
    ARCADE_GRANTS,
    ArcadeGrantsRecord,
    Grant,
)
from idleonwikibot.models.world_2.arcade.arcade_grant import ArcadeGrant
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.fact_groups import FactEntries
from idleonwikibot.repos._core.places import Place


def grants_of(record: ArcadeGrantsRecord) -> Mapping[str, Grant]:
    """Each reward's grant by its id, as ``arcade_grants`` reads it."""
    return record.grants


class ArcadeGrantFacts(Repository[ArcadeGrant]):
    """One row per reward id the Arcade's grant event names, keyed by the id."""

    grants = FactEntries(ARCADE_GRANTS, grants_of, ArcadeGrant, key="id")
    place = Place("Arcade")
    row_key = "id"
