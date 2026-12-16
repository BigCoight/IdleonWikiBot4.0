"""The rows of ``overrides/wiki/bonus_systems``, typed: how the Bonuses page writes each system."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class BonusSystemsList(OverrideRow):
    """``[list]``: a list's words for a target, and the file a single world's places are pictured by."""

    targets: dict[str, str]
    world_icon: str


class BonusSystemsVial(OverrideRow):
    """``[vial]``: the two sprites a vial's item is drawn between."""

    bottle: str
    overlay: str


class BonusItemType(OverrideRow):
    """An item type's system words and page."""

    system: str = ""
    page: str = ""


class BonusSystem(OverrideRow):
    """A row of ``[[system]]``: one repository's page, words, name pattern, case, family and pages."""

    repository: str
    page: str = ""
    system: str = ""
    #: The name a row is listed by: ``{}`` the row's own; without ``{}``, every row's.
    name: str = "{}"
    case: str = ""
    family: str = ""
    pages: list[str] = []
    pages_from: str = ""
    #: Whether the row's ``{`` is the player's own save, not a curve of the row.
    reads_save: bool = False


class BonusSystemsWording(OverrideRow):
    """A row of ``[[wording]]``: what a row's count is called, and the page's words for rows
    whose screen draws none."""

    repository: str
    where: str
    text: str = ""
    counter: str = ""
    at: float | None = None


class BonusSystemsFile(OverrideFile):
    """``overrides/wiki/bonus_systems``."""

    stem: ClassVar[str] = "bonus_systems"

    bonus_list: BonusSystemsList = Field(alias="list")
    vial: BonusSystemsVial
    item_types: dict[str, BonusItemType] = {}
    system: list[BonusSystem] = []
    #: Names for a repository's rows where the game names none, by place (`[names]`).
    names: dict[str, list[str]] = {}
    #: The page's words for rows whose screen draws none, and what a row's count is called (`[[wording]]`).
    wording: list[BonusSystemsWording] = []

    def entry_for(self, repository: str) -> BonusSystem:
        """``repository``'s entry; one with every default where the file has none."""
        return next((one for one in self.system if one.repository == repository), BonusSystem(repository=repository))
