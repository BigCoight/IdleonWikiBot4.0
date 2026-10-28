"""The ``pack_mule_resets`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.account.pack_mule.pack_mule_resets import (
    PACK_MULE_RESETS,
    PackMuleResetsRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class PackMuleResetsRecordFacts(OneRowFacts[PackMuleResetsRecord]):
    """``pack_mule_resets``, published as one row, ``pack_mule``: the handlers that set the Pack Mule
    Crafter count back to 0.
    """

    source_fact = PACK_MULE_RESETS
    key = "pack_mule"
    place = Place("Pack Mule")
