"""A talent's card: the wiki file the picture index finds for it, its card on the page that explains
it, and its description with the curves its marks stand for.

A class's talents are explained on the class's article and a special tab's on Special Talents; each
talent's card there carries the talent's name as its anchor, so the link lands on that card.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.talents.super_talent import SuperTalentRow

#: The article holding the special tabs' talents.
SPECIAL_TALENTS = "Special Talents"


class TalentCard(Shown[SuperTalentRow]):
    """A talent's wiki picture (the picture index's ``TalentRepo`` rule), its card on the page
    explaining it (empty for a talent no tab lays out), and its description: ``{`` is ``curve`` at
    each level, ``}`` is ``second_curve``."""

    picture: str = ""
    link: str = ""
    description: DisplayText = ""
    curve: LevelCurve | None = None
    second_curve: LevelCurve | None = None

    @classmethod
    def of(cls, one: SuperTalentRow, source: Source) -> Self:
        page = SPECIAL_TALENTS if one.special else one.tab
        return cls(
            picture=PictureIndex.for_version(source.version).of("TalentRepo", str(one.id)).file,
            link=f"{page}#{one.name}" if page else "",
            description=one.detail.description,
            curve=one.detail.bonus_curve,
            second_curve=one.detail.second_curve,
        )
