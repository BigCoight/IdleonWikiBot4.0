"""The rows of ``overrides/tables/post_offices``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class PostOfficesFile(OverrideFile):
    """``overrides/tables/post_offices``."""

    stem: ClassVar[str] = "post_offices"

    names: list[str] = []
