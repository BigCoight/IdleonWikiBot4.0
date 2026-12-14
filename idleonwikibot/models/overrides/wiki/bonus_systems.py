"""The rows of ``overrides/wiki/bonus_systems``, typed."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class BonusSystemsList(OverrideRow):
    """``list``."""

    targets: dict[str, str]
    world_icon: str
    vial_bottle: str
    vial_overlay: str


class BonusSystemsSystem(OverrideRow):
    """A row of ``[[system]]``."""

    repository: str
    page: str
    name: str | None = None
    curve: str | None = None
    formula: str | None = None
    amount: str | None = None
    text: str | None = None
    tiers: str | None = None
    counter: str | None = None
    case: str | None = None
    second: str | None = None
    dollar: str | None = None
    reads_save: bool = False
    strip: str | None = None
    fixed: str | None = None
    pages: list[str] = []
    pages_from: str | None = None
    brace: str | None = None
    mark: str | None = None
    mark_where: str | None = None
    fixed_raw: bool | None = None
    apart_by_text: bool | None = None
    marks: str | None = None
    cut_from: str | None = None
    system: str | None = None
    family: str | None = None
    offset: int | None = None


class BonusSystemsWording(OverrideRow):
    """A row of ``[[wording]]``: what a row's count is called, and the wiki's words for rows
    whose screen draws none."""

    repository: str
    where: str
    text: str = ""
    counter: str = ""
    at: float | None = None


class BonusSystemsFile(OverrideFile):
    """``overrides/wiki/bonus_systems``."""

    stem: ClassVar[str] = "bonus_systems"

    item_types: dict[str, list[str]] = {}
    #: The bonus list page's own settings (`[list]`).
    bonus_list: BonusSystemsList = Field(alias="list")
    system: list[BonusSystemsSystem] = []
    wording: list[BonusSystemsWording] = []
    #: Names for a repository's rows where the game names none, by place (`[names]`).
    names: dict[str, list[str]] = {}
