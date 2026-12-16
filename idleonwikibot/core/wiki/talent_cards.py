"""A talent's card: the wiki file the picture index finds for it, its card on the page that explains
it, and its description with the curves its marks stand for.

A class's talents are explained on the class's article and a special tab's on Special Talents; each
talent's card there carries the talent's name as its anchor, so the link lands on that card.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.talents.super_talent import SuperTalentAnswers
from idleonwikibot.views.picture_index import RowPictures

#: The article holding the special tabs' talents.
SPECIAL_TALENTS = "Special Talents"


class TalentCard(Shown[SuperTalentAnswers]):
    """A talent's wiki picture (the picture index's ``TalentRepo`` rule), its card on the page
    explaining it (empty for a talent no tab lays out), and its description: ``{`` is ``curve`` at
    each level, ``}`` is ``second_curve``."""

    picture: str = ""
    link: str = ""
    description: DisplayText = ""
    curve: LevelCurve | None = None
    second_curve: LevelCurve | None = None

    @classmethod
    def of(cls, one: SuperTalentAnswers, source: Source, **given: object) -> Self:
        page = SPECIAL_TALENTS if one.special else one.tab
        return super().of(
            one, source,
            picture=_picture(source, one),
            link=f"{page}#{one.name}" if page else "",
            description=one.detail.description,
            curve=one.detail.bonus_curve,
            second_curve=one.detail.second_curve,
        )


def _picture(source: Source, one: SuperTalentAnswers) -> str:
    """The wiki file of a talent's picture (`RowPictures`), or "" where the index has none."""
    found = source.repo(RowPictures).get(f"TalentRepo|{one.id}")
    return found.file if found is not None and found.file else ""
