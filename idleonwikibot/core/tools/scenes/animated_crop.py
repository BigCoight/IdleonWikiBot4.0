"""The shops and Killroy as GIFs, cut from the maps they stand in.

    python -m idleonwikibot.core.tools.scenes.animated_crop [--version 1.23] [--out DIR]

Run by ``sprites`` with the rest of the export. Which cuts there are, and each
shop's box, is ``overrides/wiki/shop_cuts.toml``; a new vendor is one entry there.

**A shop is its map's painted ground and its keeper.** The building is painted
into the ground picture and the keeper is an actor standing in it, so the GIF is
the ground and the keeper drawn once per frame the keeper shows -- without the
sky or the map's other actors -- cut to the shop's box. A box the keeper no
longer stands in is refused: the map has moved under it.

**Killroy is two actors** (``alone``), his head on his pile, drawn by themselves
where the map places them and cut to what they draw.

The moving actor's frames are the ones its code shows, in the order and for the
time :func:`~core.store.frame_replay.shown` gives, none held past the export's
longest hold. Every other actor stays on the frame the map starts it on.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image

from idleonwikibot.core.extract.maps import Map
from idleonwikibot.core.sprites.animate import framed
from idleonwikibot.core.sprites.transparent_gif import save_transparent_gif
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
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
from idleonwikibot.repos.overrides import load

#: The data file naming every cut.
CUTS = "shop_cuts"

#: The actor type a map's painted ground is drawn as.
GROUND = "Backgrounds"

#: Where the GIFs go under a build's export.
FOLDER = Path("images") / "Scenery" / "Towns"


@dataclass(frozen=True, slots=True)
class Cut:
    """One GIF: the map, the animation that moves, and its box or the actors drawn alone."""

    map: str
    animation: str
    #: ``(left, top, right, bottom)`` in map pixels; None for actors drawn alone.
    box: tuple[int, int, int, int] | None = None
    #: The animations drawn by themselves, without the map.
    alone: tuple[str, ...] = ()
    #: The wiki file it is uploaded as.
    file: str = ""

    @property
    def name(self) -> str:
        """The exported file's name: the map and the animation, as the game names them."""
        return f"{self.map} {self.animation}.gif"


@dataclass
class CutExport:
    """What one run wrote, and what it refused."""

    root: Path
    written: list[str] = field(default_factory=list)
    refused: dict[str, str] = field(default_factory=dict)
    rules_refused: str = ""

    def render(self) -> str:
        lines = [f"{len(self.written)} shop and map cuts written to {self.root}; {len(self.refused)} refused"]
        lines += [f"  refused {name}: {why}" for name, why in self.refused.items()]
        if self.rules_refused:
            lines.append(f"  frame rules not read, every animation in its sheet's order: {self.rules_refused}")
        return "\n".join(lines)


def cuts() -> list[Cut]:
    """Every cut the data file names."""
    return [
        Cut(one["map"], one["animation"], tuple(one["box"]) if "box" in one else None,
            tuple(one.get("alone", ())), one.get("file", ""))
        for one in load(CUTS).get("cut", [])
    ]


def cut(loaded: Loaded, found: Map, one: Cut, rules: FrameRules | None) -> tuple[list[Image.Image], list[int]]:
    """The frames and their durations of one cut.

    Raises:
        LookupError: If the map has no actor showing the animation or one drawn
            alone, or the keeper no longer stands in its box.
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
    if one.alone:
        only = frozenset(a.name for a in found.actors if set(a.animations) & set(one.alone))
        if len(only) != len(one.alone):
            raise LookupError(f"{found.name} has not one actor for each of {', '.join(one.alone)}")
    else:
        if one.box is None:
            raise LookupError(f"{one.name} names neither a box nor the actors drawn alone")
        only = frozenset([actor.name, *(a.name for a in found.actors if a.type_name == GROUND)])
        left, top, right, bottom = _drawn_box(frames)
        if not (one.box[0] <= left and one.box[1] <= top and right <= one.box[2] and bottom <= one.box[3]):
            raise LookupError(f"{actor.name} draws in {(left, top, right, bottom)}, outside its box {one.box}")
    pictures = [
        render(found, loaded.catalogue, loaded.read, loaded.growth, loaded.portals, loaded.player,
               plain=True, frame_of={actor.name: step.frame}, only=only).picture
        for step in order
    ]
    durations = [min(step.ms, LONGEST_HOLD) for step in order]
    if one.box is None:
        return framed(pictures), durations
    return [picture.crop(one.box) for picture in pictures], durations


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


def export_version_cuts(archive: Archive, entry: VersionEntry, destination: Path) -> CutExport:
    """Write every cut of one build under ``destination`` (the build's export root)."""
    wanted = cuts()
    loaded = load_maps(archive, entry, sorted({one.map for one in wanted}))
    rules, refused = frame_rules(loaded.source)
    by_name = {found.name: found for found in loaded.maps}
    result = CutExport(root=destination / FOLDER, rules_refused=refused)
    result.root.mkdir(parents=True, exist_ok=True)
    for one in wanted:
        try:
            frames, durations = cut(loaded, by_name[one.map], one, rules)
        except LookupError as error:
            result.refused[one.name] = str(error)
            continue
        save_transparent_gif(frames, durations, result.root / one.name)
        result.written.append(one.name)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="animated_crop", description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="1.23")
    parser.add_argument("--out", type=Path, default=None,
                        help="The build's export root; generated/exported/<v> by default.")
    args = parser.parse_args(argv)
    archive = Archive()
    entry = _entry(archive, args.version)
    result = export_version_cuts(archive, entry, args.out or GENERATED_ROOT / "exported" / entry.label)
    print(result.render())
    return 1 if result.refused else 0


if __name__ == "__main__":
    raise SystemExit(main())
