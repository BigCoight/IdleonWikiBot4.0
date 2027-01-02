"""What the clips of an animation that holds several are called, from ``overrides/names/animation_clip_names``."""

from __future__ import annotations

from idleonwikibot.models.overrides.names.animation_clip_names import (
    AnimationClipNames,
    AnimationClipNamesFile,
)
from idleonwikibot.repos._core.overrides.files import override_file


def clip_entries(actor: str) -> dict[str, AnimationClipNames]:
    """The entries for the actor type ``actor``, by animation."""
    return {one.animation: one for one in override_file(AnimationClipNamesFile).animation if one.actor == actor}


def contradicted(entry: AnimationClipNames, clips: int, source: bytes) -> str:
    """Why a build cut into ``clips`` clips contradicts ``entry``, or "" where it agrees.

    Args:
        source: The build's bundle, whose text holds each subject's name.
    """
    if clips != len(entry.names):
        return f"{entry.animation} has {clips} clips and animation_clip_names names {len(entry.names)}"
    absent = [one for one in entry.subjects if one.encode() not in source]
    return f"{entry.animation}: the build's text does not hold {', '.join(absent)}" if absent else ""
