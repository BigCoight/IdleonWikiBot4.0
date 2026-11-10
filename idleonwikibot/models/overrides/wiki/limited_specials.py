"""The rows of ``overrides/wiki/limited_specials``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class LimitedSpecialsBanner(OverrideRow):
    """A row of ``[[banner]]``: a period's banner picture, by its first build."""

    period: str
    file: str


class LimitedSpecialsNote(OverrideRow):
    """A row of ``[[note]]``: wikitext after an offer's name, by its period and slot."""

    period: str
    slot: int
    note: str


class LimitedSpecialsPicture(OverrideRow):
    """A row of ``[[picture]]``: the wiki's picture of an offer, by its name."""

    name: str
    file: str


class LimitedSpecialsFile(OverrideFile):
    """``overrides/wiki/limited_specials``."""

    stem: ClassVar[str] = "limited_specials"

    banner: list[LimitedSpecialsBanner] = []
    note: list[LimitedSpecialsNote] = []
    picture: list[LimitedSpecialsPicture] = []

    def banner_of(self, period: str) -> str | None:
        """The period's banner file, where the wiki has one."""
        return next((one.file for one in self.banner if one.period == period), None)

    def note_of(self, period: str, slot: int) -> str:
        """The note after an offer's name; none where the wiki writes none."""
        return next((one.note for one in self.note if one.period == period and one.slot == slot), "")

    def picture_file(self, name: str, otherwise: str) -> str:
        """The offer's picture file: the one named for it, else ``otherwise``'s PNG."""
        return next((one.file for one in self.picture if one.name == name), otherwise) + ".png"
