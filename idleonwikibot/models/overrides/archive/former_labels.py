"""The rows of ``overrides/archive/former_labels``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class FormerLabelsFile(OverrideFile):
    """``overrides/archive/former_labels``."""

    stem: ClassVar[str] = "former_labels"

    #: The label a build was published under, by the one it has now.
    labels: dict[str, str] = {}
