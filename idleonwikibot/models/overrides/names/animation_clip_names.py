"""The rows of ``overrides/names/animation_clip_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class AnimationClipNames(OverrideRow):
    """A row of ``[[animation]]``."""

    actor: str
    animation: str
    subjects: list[str]
    poses: list[str]

    @property
    def names(self) -> list[str]:
        """Each clip's name, in clip order."""
        return [f"{subject} {pose}" for subject in self.subjects for pose in self.poses]


class AnimationClipNamesFile(OverrideFile):
    """``overrides/names/animation_clip_names``."""

    stem: ClassVar[str] = "animation_clip_names"

    animation: list[AnimationClipNames] = []
