"""The tab a talent is laid out on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import TitleText


class TalentTab(Model):
    """The first tab, in the game's order, that lays a talent out: a class's tab or a special tab."""

    #: The tab's name, title-cased: the class's name, or ``Special Talent <n>``.
    tab: TitleText
    #: Whether it is one of the special tabs rather than a class's.
    special: bool

    def render(self) -> str:
        return self.tab
