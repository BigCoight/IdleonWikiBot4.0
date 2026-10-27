"""What a map's drawing shares: what one render put on the canvas, how a save is asked, and opening a picture."""

from __future__ import annotations

import io
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from PIL import Image

from idleonwikibot.core.export.images import Source

#: How a map asks the player a question: one value out of a save, by the
#: container the game keeps it in and the path into it.
Reader = Callable[[str, tuple[int | str, ...]], Any]


@dataclass
class Drawn:
    """What one render put on the canvas, and what it could not."""

    picture: Image.Image
    actors: int = 0
    #: Actors whose sprite ships no sheet for its default animation.
    missing: dict[str, str] = field(default_factory=dict)
    #: Actors drawn as an animation the map's own code names for them.
    from_code: int = 0
    #: Actors drawn as their sprite's default, because nothing names one.
    from_default: int = 0
    #: ``actor name -> the animation named for it that its sprite has not got``.
    #: A scene can call `getActor(n)` on an actor it makes while it runs rather
    #: than one the map file placed, so a name can arrive for the wrong thing.
    #: Drawn as the default, and never as a name that does not fit.
    unmatched: dict[str, tuple[str, ...]] = field(default_factory=dict)
    #: ``actor name -> the animations named for it``, where more than one is.
    conditional: dict[str, tuple[str, ...]] = field(default_factory=dict)
    #: ``actor name -> the animation it was drawn as``, for the page.
    drawn_as: dict[str, str] = field(default_factory=dict)
    #: ``actor name -> which call took it out``. The map's own `init` hides or
    #: recycles these as it loads, so a player never sees them. Left out on
    #: purpose, and named so that on purpose is what the page says.
    removed: dict[str, str] = field(default_factory=dict)
    #: ``actor name -> what its map's `init` did to it``, for the page.
    arranged: dict[str, str] = field(default_factory=dict)
    #: ``actor name -> the frame `setCurrentFrame` stopped it on``.
    on_frame: dict[str, int] = field(default_factory=dict)
    backgrounds: int = 0
    regions: int = 0
    #: The terrain picture drawn behind everything, where the map named one.
    terrain: str = ""
    #: The parallax picture hung on the map's `StaticBG`, where it has one.
    sky: str = ""
    #: ``actor name -> what the map asks about the player before drawing
    #: it, and what this save answered``. Named rather than counted: a
    #: reader whose own game differs has to be able to see the question.
    gated: dict[str, str] = field(default_factory=dict)
    #: Which save the answers came from, empty where none was given.
    player: str = ""
    #: The camera the parallax sky was drawn for, where the map has one. A
    #: whole-map picture cannot show a parallax layer at every camera at once,
    #: so the page says which one it chose rather than leaving a reader to
    #: wonder why the sky does not reach the end of the map.
    camera: tuple[int, int] | None = None
    #: ``actor type name -> how many of it the map's `init` created``.
    #: Portals are almost all of these, and none of them is in the map file.
    made: dict[str, int] = field(default_factory=dict)
    #: How many of those the scene named no picture for, so the sprite's
    #: default was drawn. Counted apart, as it is for the actors the file
    #: places: a default is what the engine starts an actor on and not
    #: something anybody said about this one.
    made_on_default: int = 0

    @property
    def settled(self) -> int:
        """Actors whose picture the game's own code states outright."""
        return self.from_code - len(self.conditional)


def _picture(identifier: str, read: Source) -> Image.Image | None:
    """One packed picture, or ``None`` where the game does not ship it."""
    try:
        raw = read(identifier)
    except (KeyError, OSError):
        return None
    try:
        return Image.open(io.BytesIO(raw)).convert("RGBA")
    except OSError:
        return None
