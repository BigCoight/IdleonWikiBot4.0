"""The rows of ``overrides/sprites/sprite_groups``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SpriteGroupsGroup(OverrideRow):
    """A row of ``[[group]]``."""

    name: str
    monsters: list[str]


class SpriteGroupsFile(OverrideFile):
    """``overrides/sprites/sprite_groups``."""

    stem: ClassVar[str] = "sprite_groups"

    group: list[SpriteGroupsGroup] = []
