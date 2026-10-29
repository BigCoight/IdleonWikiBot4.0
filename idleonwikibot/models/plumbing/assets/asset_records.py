"""The asset pass's tables as the extractor writes them: each shipped file, and Stencyl's resource records."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class AssetRecord(Model):
    """One file the build ships (``_assets``): its path, kind, size and hashes."""

    id: str
    kind: str
    bytes: int
    preload: bool
    hash: str | None
    image_hash: str | None = None
    path_group: list[str] = []


class ResourceAnimation(Model):
    """One animation of a sprite resource; a record written before the id was carried has none."""

    name: str = ""
    durations: list[int] = []
    id: int | None = None
    frames: int | None = None
    across: int | None = None
    down: int | None = None
    width: int | None = None
    height: int | None = None


class ResourceRecord(Model):
    """One of Stencyl's resource records (``_resources``): a sound, a background, an actor type or a sprite.

    ``type`` names the record's kind as the row declares it; a section written before it was carried has
    none, and the asset names refuse it.
    """

    id: int
    kind: int
    name: str = ""
    type: str | None = None
    sprite_id: int | None = None
    animations: list[ResourceAnimation] = []
    aligned: int | None = None
    default_animation: int | None = None
