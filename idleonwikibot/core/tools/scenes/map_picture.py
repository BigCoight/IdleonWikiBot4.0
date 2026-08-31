"""Draw one map from its own file, and say what is not in the picture.

A rendered map is persuasive whether or not it is right, so this draws only what
``scene-<id>.mbs`` states and writes the rest down beside it:

**Placed from the file.** The map's own size; the colour behind it; which image
background each layer draws and in what order; every actor's position, scale,
angle, layer and order within that layer; every region's outline. All of it is
read at the address the engine's own type declarations put it at.

**Not from the file, and marked as such.** *Which picture an actor shows.* An
actor instance names an actor type and nothing else, the actor type names one
sprite, and the sprite has up to 121 animations -- so every instance of a type is
drawn here as that sprite's declared **default animation, frame 0**, and every
``NPCs`` on a map therefore comes out as the same NPC. The game decides the rest
at run time from code this does not read. The count is printed with the picture:
a map drawn from 17 actors of 4 types shows 4 different pictures, and knowing
that is the difference between reading the render as the map and reading it as
the map's layout.

Nothing is invented to fill a hole. An actor whose sprite ships no sheet is left
out and counted, which is the one thing a picture cannot say for itself.
"""

from __future__ import annotations

import argparse
import io
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw

from idleonwikibot import paths
from idleonwikibot.core.export.images import Source, from_pak
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.maps import Actor, Map, read_map
from idleonwikibot.core.extract.mbs_resources import Catalogue, read_catalogue
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry

#: Where the picture and the note beside it go.
REPORT = paths.REPORTS_ROOT / "maps.md"
PICTURES = paths.REPORTS_ROOT / "maps"

#: The map drawn by default: the one the scoping pass used, and a town, so it
#: has more kinds of actor on it than a corridor does.
DEFAULT_MAP = "GrasslandaTown"

#: Region outlines, drawn over everything so they can be seen at all.
REGION_COLOUR = (255, 64, 64, 200)

#: Every actor is labelled with what it is, and the picture carries a line of
#: text saying what the pictures are. Both are burned into the PNG rather than
#: left to the page beside it: an image gets separated from its caption, and
#: this one reads as a screenshot of the game if nothing on it says otherwise.
LABEL_COLOUR = (16, 16, 16, 255)
LABEL_BACKING = (255, 255, 255, 190)
BANNER_HEIGHT = 22
BANNER = (
    "Positions, scales, layers and regions are the file's. Each actor is drawn "
    "as its sprite's default animation -- the file states no picture per "
    "instance."
)


@dataclass
class Drawn:
    """What one render put on the canvas, and what it could not."""

    picture: Image.Image
    actors: int = 0
    #: Actors whose sprite ships no sheet for its default animation.
    missing: dict[str, str] = field(default_factory=dict)
    #: Actor type name -> how many instances got the same picture, and which
    #: animation that is. Every instance of a type shares one, which is the
    #: whole of what the file cannot say.
    repeated: dict[str, tuple[int, str]] = field(default_factory=dict)
    backgrounds: int = 0
    regions: int = 0

    @property
    def types(self) -> int:
        return len(self.repeated)


def render(found: Map, catalogue: Catalogue, read: Source) -> Drawn:
    """Draw one map.

    Args:
        found: The decoded map.
        catalogue: The resource table, for each actor type's sprite and grid.
        read: Reads one asset's bytes by its manifest id.

    Layers are drawn back to front by their ``order``, which counts down, and
    the actors on a layer in the order the file lists them within it. Both are
    the file's own orderings; nothing here re-sorts by position or by size.
    """
    canvas = Image.new("RGBA", (found.width, found.height), _colour(found))
    drawn = Drawn(picture=canvas)
    layers = sorted(found.layers, key=lambda one: -one.order)
    for layer in layers:
        if layer.resource_id is not None and _paste_background(
            canvas, layer.resource_id, read
        ):
            drawn.backgrounds += 1
        for actor in _on_layer(found, layer.id):
            _paste_actor(canvas, actor, catalogue, read, drawn)
    _outline_regions(canvas, found, drawn)
    _label_actors(canvas, found)
    drawn.picture = _bannered(canvas)
    return drawn


def _colour(found: Map) -> tuple[int, int, int, int]:
    """The colour behind everything, as the file states it.

    White where the map has no backdrop at all, because a transparent canvas
    saved as a PNG reads as a map that draws nothing rather than as one whose
    background this could not find.
    """
    if found.backdrop is None or not found.backdrop.colours:
        return (255, 255, 255, 255)
    packed = found.backdrop.colours[0] & 0xFFFFFFFF
    return (
        (packed >> 16) & 0xFF,
        (packed >> 8) & 0xFF,
        packed & 0xFF,
        (packed >> 24) & 0xFF or 255,
    )


def _on_layer(found: Map, layer_id: int) -> list[Actor]:
    return sorted(
        (one for one in found.actors if one.layer_id == layer_id),
        key=lambda one: one.order_in_layer,
    )


def _paste_background(canvas: Image.Image, resource: int, read: Source) -> bool:
    """Draw one image-background layer at the map's origin."""
    picture = _picture(f"assets/graphics/1x/background-{resource}-0.png", read)
    if picture is None:
        return False
    canvas.alpha_composite(picture, (0, 0))
    return True


def _paste_actor(
    canvas: Image.Image,
    actor: Actor,
    catalogue: Catalogue,
    read: Source,
    drawn: Drawn,
) -> None:
    """Draw one actor as its sprite's default animation, frame 0."""
    sprite = catalogue.sprites.get(actor.sprite_id or -1)
    animation = None if sprite is None else sprite.animation(sprite.default_animation)
    if sprite is None or animation is None:
        drawn.missing[actor.name] = "the resource table has no sprite for this type"
        return
    stem = f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png"
    sheet = _picture(stem, read)
    if sheet is None:
        drawn.missing[actor.name] = f"{stem} is not packed"
        return
    frame = sheet.crop(Grid(animation.across, animation.down).boxes(sheet.size, 1)[0])
    if actor.scale_x != 1.0 or actor.scale_y != 1.0:
        frame = frame.resize(
            (
                max(1, round(frame.width * actor.scale_x)),
                max(1, round(frame.height * actor.scale_y)),
            )
        )
    if actor.angle:
        frame = frame.rotate(-actor.angle, expand=True)
    canvas.alpha_composite(frame, (actor.x, actor.y))
    drawn.actors += 1
    key = actor.type_name or str(actor.type_id)
    seen, _drawn_as = drawn.repeated.get(key, (0, animation.name))
    drawn.repeated[key] = (seen + 1, animation.name)


def _outline_regions(canvas: Image.Image, found: Map, drawn: Drawn) -> None:
    """Trace each region where the file puts it, over everything else."""
    pen = ImageDraw.Draw(canvas)
    for region in found.regions:
        if len(region.points) < 2:
            continue
        points = [(region.x + x, region.y + y) for x, y in region.points]
        pen.line([*points, points[0]], fill=REGION_COLOUR, width=2)
        drawn.regions += 1


def _label_actors(canvas: Image.Image, found: Map) -> None:
    """Write each actor's name where it stands.

    The name is the file's own -- ``Scenery 7`` -- so the picture says which
    instance is which even though it cannot say what any of them looks like.
    """
    pen = ImageDraw.Draw(canvas)
    for actor in found.actors:
        box = pen.textbbox((actor.x, actor.y), actor.name)
        pen.rectangle(box, fill=LABEL_BACKING)
        pen.text((actor.x, actor.y), actor.name, fill=LABEL_COLOUR)


def _bannered(canvas: Image.Image) -> Image.Image:
    """The map with one line under it saying what the pictures are."""
    banner = Image.new(
        "RGBA", (canvas.width, canvas.height + BANNER_HEIGHT), (255, 255, 255, 255)
    )
    banner.alpha_composite(canvas, (0, 0))
    pen = ImageDraw.Draw(banner)
    pen.text((6, canvas.height + 6), BANNER, fill=LABEL_COLOUR)
    return banner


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


def note(found: Map, drawn: Drawn, picture: Path, version: str) -> str:
    """The page beside the picture, saying what is in it and what is not."""
    repeated = sorted(drawn.repeated.items(), key=lambda one: -one[1][0])
    lines = [
        f"# {found.name}, drawn from its own file",
        "",
        f"`scene-{found.id}.mbs` on **{version}**, {found.width} by {found.height}.",
        "",
        f"![{found.name}]({picture.parent.name}/{picture.name})",
        "",
        "## Placed from the file",
        "",
        f"- **{drawn.actors} of {len(found.actors)} actors**, each at the `x` and "
        "`y` its record states, at its own scale and angle.",
        f"- **{len(found.layers)} layers**, drawn back to front by the `order` "
        f"each one states; {drawn.backgrounds} of them draw a background picture.",
        f"- **{drawn.regions} of {len(found.regions)} regions**, outlined where "
        "their points put them.",
        "- the colour behind everything, from the map's own backdrop.",
        "",
        "## Not from the file",
        "",
        "**Which picture each actor shows.** An actor instance names an actor "
        "type and nothing else, so every instance here is drawn as that type's "
        "sprite's declared default animation, frame 0. That is what the engine "
        "starts an actor on and not what the game ends up showing: "
        f"{drawn.actors} actors on this map are {drawn.types} different "
        "pictures.",
        "",
        "| Actor type | Instances | All drawn as |",
        "| --- | ---: | --- |",
    ]
    for name, (count, animation) in repeated:
        lines.append(f"| `{name}` | {count} | `{animation}` |")
    lines += ["", "## Left out", ""]
    if not drawn.missing:
        lines.append("Nothing. Every actor the file lists is in the picture.")
    else:
        lines.append("| Actor | Why |")
        lines.append("| --- | --- |")
        for name, why in sorted(drawn.missing.items()):
            lines.append(f"| `{name}` | {why} |")
    lines.append("")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="")
    parser.add_argument("--map", default=DEFAULT_MAP)
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument("--pictures", type=Path, default=PICTURES)
    arguments = parser.parse_args(argv)

    archive = Archive()
    entry = _entry(archive, arguments.version)
    source = archive.read_bundle(entry.sha256)
    assets = read_manifest(source)
    pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    typedefs = read_typedefs(parse(source))
    catalogue = read_catalogue(_packed(assets, pak, "resources.mbs"), typedefs)
    found = _map_named(assets, pak, typedefs, catalogue, arguments.map)

    drawn = render(found, catalogue, from_pak(pak, assets))
    arguments.pictures.mkdir(parents=True, exist_ok=True)
    picture = arguments.pictures / f"{found.name}.png"
    drawn.picture.save(picture)
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(note(found, drawn, picture, entry.label), encoding="utf-8")
    print(
        f"{found.name}: {drawn.actors} of {len(found.actors)} actors drawn as "
        f"{drawn.types} pictures, {drawn.regions} regions -> {picture}"
    )
    return 0


def _entry(archive: Archive, label: str) -> VersionEntry:
    """The capture to draw from: the one named, or the newest with a pak.

    Raises:
        SystemExit: If nothing in the archive matches, naming what is there.
    """
    entries = [one for one in archive.entries() if archive.pak_path(one.sha256).is_file()]
    if label:
        for one in entries:
            if one.label == label:
                return one
        known = ", ".join(one.label for one in entries[-8:])
        raise SystemExit(f"No archived capture called {label!r}. Recent ones: {known}.")
    if not entries:
        raise SystemExit("No archived capture has a pak, so no map can be drawn.")
    return entries[-1]


def _map_named(
    assets: list[Asset],
    pak: Pak,
    typedefs: Typedefs,
    catalogue: Catalogue,
    wanted: str,
) -> Map:
    """The map with this name, found by decoding until one answers to it.

    Raises:
        SystemExit: If no map is called that.
    """
    art = catalogue.art()
    for asset in assets:
        name = asset.name
        if not asset.id.endswith(".mbs") or not name.startswith("scene-"):
            continue
        if not name.removeprefix("scene-").isdigit():
            continue
        found = read_map(pak.read(asset), typedefs, art)
        if found.name == wanted:
            return found
    raise SystemExit(f"No map in this capture is called {wanted!r}.")


def _packed(assets: list[Asset], pak: Pak, name: str) -> bytes:
    for asset in assets:
        if asset.id == f"assets/data/{name}":
            return pak.read(asset)
    raise SystemExit(f"The manifest does not list assets/data/{name}.")


if __name__ == "__main__":
    raise SystemExit(main())
