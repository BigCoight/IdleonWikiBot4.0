"""Every coin's spin in one GIF, from the game's dropped-coin animations.

A dropped coin is actor type ``ItemDrop``, whose sprite holds one animation per
coin, named by the coin's number (``1`` copper, ``2`` silver, ...), each a turn
from the full face to its edge and back. The GIF plays every coin the sprite
has, in number order, each turned once, and changes coin at the edge: each
coin's frames start on its narrowest, and the whole runs from coin 1's first
frame. A coin the game adds is in the next export with no change here.

Each coin is centred on one canvas, so coins of different sizes turn about one
point, then trimmed and doubled as every other animation is.
"""

from __future__ import annotations

import io
from pathlib import Path

from PIL import Image

from idleonwikibot.core.export.images import IMAGES_DIR
from idleonwikibot.core.extract.mbs_resources import Animation
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.sprites.animate import framed, upscaled
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.sprites.transparent_gif import save_transparent_gif
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import Pictures, picture_source
from idleonwikibot.core.store.npcs import DEFAULT_DURATION, actor_sprite

#: The actor type a dropped coin is.
COIN_ACTOR = "ItemDrop"

#: Where the GIF is written under a build's export.
COINS = Path(IMAGES_DIR) / "Scenery" / "Sprites" / COIN_ACTOR / "Coins.gif"


def export_version_coins(pictures: Pictures, version: ArchivedVersion, destination: Path) -> Path:
    """Write ``Coins.gif`` for one build and return its path.

    Raises:
        NoNpcs: If the resource table has no ``ItemDrop`` actor type.
        ValueError: If its sprite has no coin animation.
    """
    entry = version.entry
    archive = pictures.archive
    source = archive.read_bundle(entry.sha256)
    pak = pictures.pak or Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    sprite = actor_sprite(source, pak, COIN_ACTOR)
    read = picture_source(pictures, entry, version.read(Artefact.ASSETS)).read
    coins = sorted((one for one in sprite.animations if one.name.isdigit()), key=lambda one: int(one.name))
    if not coins:
        raise ValueError(f"the {COIN_ACTOR} sprite has no animation named by a coin's number")
    cut = [_frames(sprite.id, one, read) for one in coins]
    size = (max(frame.width for frames in cut for frame in frames),
            max(frame.height for frames in cut for frame in frames))
    images: list[Image.Image] = []
    durations: list[int] = []
    lead = 0
    for index, (coin, frames) in enumerate(zip(coins, cut, strict=True)):
        edge = _narrowest(frames)
        if index == 0:
            lead = len(frames) - edge
        order = [*range(edge, len(frames)), *range(edge)]
        stated = list(coin.durations) + [DEFAULT_DURATION] * len(frames)
        for at in order:
            canvas = Image.new("RGBA", size, (0, 0, 0, 0))
            canvas.paste(frames[at], ((size[0] - frames[at].width) // 2, (size[1] - frames[at].height) // 2))
            images.append(canvas)
            durations.append(stated[at])
    # From coin 1's own first frame, which its edge-first order put last.
    images = images[lead:] + images[:lead]
    durations = durations[lead:] + durations[:lead]
    target = destination / COINS
    target.parent.mkdir(parents=True, exist_ok=True)
    save_transparent_gif(upscaled(framed(images)), durations, target)
    return target


def _frames(sprite: int, animation: Animation, read: object) -> list[Image.Image]:
    sheet = Image.open(io.BytesIO(read(f"assets/graphics/1x/sprite-{sprite}-{animation.id}.png"))).convert("RGBA")  # type: ignore[operator]
    return [sheet.crop(box) for box in Grid(animation.across, animation.down).boxes(sheet.size, animation.frames)]


def _narrowest(frames: list[Image.Image]) -> int:
    """The frame showing the coin's edge: the least wide it draws."""
    widths = []
    for frame in frames:
        box = frame.getchannel("A").getbbox()
        widths.append(box[2] - box[0] if box else 0)
    return widths.index(min(widths))
