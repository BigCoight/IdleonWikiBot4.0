"""The rows of ``overrides/wiki/animation_files``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class AnimationFilesFile(OverrideFile):
    """``overrides/wiki/animation_files``."""

    stem: ClassVar[str] = "animation_files"

    files: dict[str, str] = {}
    left: dict[str, str] = {}
