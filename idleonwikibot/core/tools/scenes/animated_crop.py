"""A map's animated actor as a GIF, cut from the map drawn around it.

    python -m idleonwikibot.core.tools.scenes.animated_crop [--version 1.23] [--out DIR]

**A shop is its town, and its keeper moves.** The building is painted into the
map's ground picture and the keeper is an actor standing in it, so the GIF is the
map drawn once per frame the keeper shows -- the whole map, so whatever the map
draws in front of the keeper stays in front -- cut to one box, :data:`BOX`,
centred on the keeper.

**Killroy is two actors**, his head (``Skull``) on his pile (``Skulls``), drawn
alone on a clear canvas where the map places them, cut to what they draw.

The keeper's frames are the ones its code shows, in the order and for the time
:func:`~core.store.frame_replay.shown` gives, none held past the export's
longest hold. Every other actor stays on the frame the map starts it on.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from idleonwikibot.core.extract.maps import Map
from idleonwikibot.core.sprites.animate import framed
from idleonwikibot.core.sprites.transparent_gif import save_transparent_gif
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.frame_replay import shown
from idleonwikibot.core.store.npcs import LONGEST_HOLD, frame_rules
from idleonwikibot.core.tools.scenes.map_picture import (
    Loaded,
    _entry,
    actor_frames,
    load_maps,
    render,
)
from idleonwikibot.models.misc.frame_rules import FrameRules
from idleonwikibot.paths import GENERATED_ROOT


@dataclass(frozen=True, slots=True)
class Cut:
    """One GIF: the map, the animation that moves, and, for actors drawn alone, which."""

    map: str
    animation: str
    #: The animations drawn on a clear canvas, without the map; empty draws the whole map.
    alone: tuple[str, ...] = ()


#: The shopkeepers, each in the town it keeps shop in.
KEEPERS = (
    Cut("GrasslandaTown", "GrassShopKeep"),
    Cut("ForestB", "ShopTiki"),
    Cut("zFishingB", "FishShoppe"),
    Cut("ySnowaTown", "Shop"),
    Cut("wLavaaTown", "Moleoo"),
    Cut("xSpaceaaTown", "Shop4"),
    Cut("uAquaaTown", "Shoppy7"),
    Cut("vSpiritaTown", "W6shop"),
    Cut("zDesertaTown", "DesShop"),
)

#: Killroy, his head on his pile.
KILLROY = Cut("zDesertaTown", "Skull", alone=("Skulls", "Skull"))

#: The box a shop is cut to, centred on its keeper.
BOX = (300, 240)

#: Where the GIFs go under a build's export.
FOLDER = Path("images") / "Scenery" / "Towns"


def cut(loaded: Loaded, found: Map, one: Cut, rules: FrameRules | None) -> tuple[list[Image.Image], list[int]]:
    """The frames and their durations of one cut.

    Raises:
        LookupError: If the map has no actor showing the animation, or one of those drawn alone.
    """
    actor = next((a for a in found.actors if one.animation in a.animations), None)
    if actor is None:
        raise LookupError(f"{found.name} has no actor showing {one.animation}")
    placed = actor_frames(actor, loaded.catalogue, loaded.read)
    if placed is None:
        raise LookupError(f"{found.name}'s {actor.name} has no sheet to cut")
    animation, frames = placed
    stated = list(animation.durations)[: animation.frames]
    stated += [100] * (animation.frames - len(stated))
    rule = next((r for r in rules.rules if r.animation == one.animation), None) if rules else None
    order = shown(rule, stated)
    only = None
    if one.alone:
        only = frozenset(a.name for a in found.actors if set(a.animations) & set(one.alone))
        if len(only) != len(one.alone):
            raise LookupError(f"{found.name} has not one actor for each of {', '.join(one.alone)}")
    pictures = [
        render(found, loaded.catalogue, loaded.read, loaded.growth, loaded.portals, loaded.player,
               plain=True, frame_of={actor.name: step.frame}, only=only).picture
        for step in order
    ]
    durations = [min(step.ms, LONGEST_HOLD) for step in order]
    if only is not None:
        return framed(pictures), durations
    left, top, right, bottom = _drawn_box(frames)
    centre_x, centre_y = (left + right) // 2, (top + bottom) // 2
    width, height = BOX
    x = min(max(0, centre_x - width // 2), max(0, found.width - width))
    y = min(max(0, centre_y - height // 2), max(0, found.height - height))
    return [one_picture.crop((x, y, x + width, y + height)) for one_picture in pictures], durations


def _drawn_box(frames: list[tuple[Image.Image, tuple[int, int]]]) -> tuple[int, int, int, int]:
    """The map box every frame of an actor draws in, together."""
    boxes = []
    for picture, (x, y) in frames:
        box = picture.getchannel("A").getbbox()
        if box is not None:
            boxes.append((x + box[0], y + box[1], x + box[2], y + box[3]))
    if not boxes:
        x, y = frames[0][1]
        return x, y, x + 1, y + 1
    return min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="animated_crop", description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="1.23")
    parser.add_argument("--out", type=Path, default=None, help="The folder written; the build's export by default.")
    args = parser.parse_args(argv)
    archive = Archive()
    entry = _entry(archive, args.version)
    cuts = (*KEEPERS, KILLROY)
    loaded = load_maps(archive, entry, sorted({one.map for one in cuts}))
    rules, refused = frame_rules(loaded.source)
    if refused:
        print(f"frame rules not read, every animation in its sheet's order: {refused}")
    by_name = {found.name: found for found in loaded.maps}
    out = args.out or GENERATED_ROOT / "exported" / entry.label / FOLDER
    out.mkdir(parents=True, exist_ok=True)
    for one in cuts:
        try:
            frames, durations = cut(loaded, by_name[one.map], one, rules)
        except LookupError as error:
            print(f"  not cut: {error}")
            continue
        target = out / f"{one.map} {one.animation}.gif"
        save_transparent_gif(frames, durations, target)
        print(f"  {target.name}: {len(frames)} frames, {frames[0].size[0]}x{frames[0].size[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
