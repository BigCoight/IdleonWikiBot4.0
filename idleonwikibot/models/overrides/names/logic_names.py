"""The rows of ``overrides/names/logic_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class LogicNamesNames(OverrideRow):
    """``names``."""

    pass


class LogicNamesFile(OverrideFile):
    """``overrides/names/logic_names``."""

    stem: ClassVar[str] = "logic_names"

    names: LogicNamesNames
