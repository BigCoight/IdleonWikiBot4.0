"""How the Research page writes what gives a player each lens."""

from __future__ import annotations

import re
from collections.abc import Mapping

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.max_levels import Counted, counted_level
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import needs
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.research.research_lens_count import (
    LensGiver,
    LensSource,
    ResearchLensSources,
)
from idleonwikibot.subjects._core.bonus_shown import BonusShown
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views

#: The repository the bonus pages list each kind of source from; a Research level is no bonus of its own.
LISTED_FROM = {
    LensGiver.GRID: "ResearchGridBonusRepo", LensGiver.EVENT_SHOP: "EventShopUpgradeRepo",
    LensGiver.OPPONENT: "MineheadOpponent", LensGiver.COMPANION: "CompanionRepo", LensGiver.SUSHI: "Sushi",
}

#: What the page calls a Research level's system, and the page it is on.
LEVEL_NAMED = {"system": "Posty Notes", "page": "Research"}


def lenses_given(text: str) -> str:
    """The sentence of a grid square's text that counts the lenses it gives, its ``|`` (the square's level) as the
    ``{`` a source's own amount fills. The square's own ``{`` is another bonus's figure, so its sentence is left out."""
    sentences: list[str] = re.split(r"(?<=[.!?])\s+", text)
    counting = next((one for one in sentences if "|" in one), None)
    found: str = needs(counting, f"the lenses counted in {text!r}")
    return found.replace("|", "{")


def lens_source_named(one: LensSource, source: Source) -> Mapping[str, object]:
    """A source as the bonus pages list it: its system, page, words and picture, under its own name."""
    if one.giver not in LISTED_FROM:
        return {"name": str(one.name), **LEVEL_NAMED}
    row = (LISTED_FROM[one.giver], one.key)
    found = next((each for each in source.repo(bonus_views.BonusListing).as_list if (each.repository, each.key) == row), None)
    listed = BonusShown.of(needs(found, f"the bonus of {row}"), source)
    text = listed.text if one.words is None else lenses_given(spaced(one.words))
    return {"name": str(one.name), "system": listed.system, "page": listed.page, "text": text, "picture": listed.picture}


class LensShown(d.Shown[ResearchLensSources]):
    """A lens's sources as ``Module:Max Level`` draws a max level's: the base, each source, their sum and the most."""

    base: float
    adds: float | None
    most: int | None
    sources: list[dict[str, object]]

    @classmethod
    def of(cls, one: ResearchLensSources, source: Source, **given: object) -> LensShown:
        named = {each.key + each.giver: lens_source_named(each, source) for each in one.sources}
        counted = {each.key + each.giver: Counted(each.each, each.times, reached=each.reached) for each in one.sources}
        return super().of(one, source, **counted_level(named, one.base, counted, one.total))
