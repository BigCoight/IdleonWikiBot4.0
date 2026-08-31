"""Draw one map from its own file, and say what is not in the picture.

A rendered map is persuasive whether or not it is right, so this draws only what
``scene-<id>.mbs`` states and writes the rest down beside it:

**Placed from the file.** The map's own size; the colour behind it; which image
background each layer draws and in what order; every actor's position, scale,
angle, layer and order within that layer; every region's outline. All of it is
read at the address the engine's own type declarations put it at.

**An actor's position is its origin, not its corner.** Each animation declares an
``originX``/``originY``, and it is where the actor's stated position sits *inside*
the frame -- half the width and the full height for most things that stand on the
ground. Pasting the frame's corner there instead puts every actor up and to the
left of where it belongs, by a different amount per sprite, and the result is a
map whose furniture floats: it looks like a rendering problem and it is a
placement one.

**From the game's code: the ground.** A map is one painted image -- the earth,
the platforms, the trees -- and the map file does not mention it. The scene names
it by number and the ``Backgrounds`` actor turns that into ``Plat13.png``. It is
drawn **where that actor stands, in that actor's place in the draw order**, which
is what puts it in front of the parallax sky and behind everything else. Every
map places a ``Backgrounds``, and until this it was the one actor that came out
blank.

**From the game's code, not the file, and counted separately.** *Which picture
an actor shows.* An actor instance names an actor type and nothing else, so the
picture comes from the map's own compiled behaviour --
``c.getActor(7).setAnimation("Furnace")`` -- read by
:mod:`extract.scene_code`. Three things can happen, and the page says how
many of each:

* the code names one animation, and that is what is drawn;
* the code names two, because the call is conditional -- the first is drawn and
  the other is listed, since the game chooses between them while it runs;
* nothing names one, and the sprite's **declared default** is drawn instead. That
  is what the engine starts an actor on and not a statement about this instance,
  so it is counted apart from the rest.

Nothing is invented to fill a hole. An actor whose sprite ships no sheet is left
out and counted, which is the one thing a picture cannot say for itself.

**A drawn map is the map as it loads, not as a given player sees it.** The
terrain picture carries the level requirement of each way out of the map --
``Lv 22``, ``Lv 7`` -- painted into it, and a player past those levels does not
see them. Whatever hides them is not in the behaviour that draws the terrain,
which chooses between the plain and the event picture and then only tints it,
and it has not been found. So a rendered map shows every sign the artwork has.
"""

from __future__ import annotations

import argparse
import io
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from PIL import Image, ImageDraw
from tree_sitter import Tree

from idleonwikibot import paths
from idleonwikibot.core.export.images import Source, from_pak
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.maps import Actor, Map, read_map
from idleonwikibot.core.extract.mbs_resources import (
    Animation,
    Catalogue,
    Sprite,
    read_catalogue,
)
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.scene_code import (
    find_scene_animations,
    find_scene_platforms,
)
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry

#: Where the picture and the note beside it go.
REPORT = paths.REPORTS_ROOT / "maps.md"
PICTURES = paths.REPORTS_ROOT / "maps"

#: The maps drawn by default: one town per world. A town has more kinds of
#: thing on it than a corridor does, and being recognisable is the point --
#: these are what a person compares against the game to see whether the reading
#: is right.
DEFAULT_MAPS = (
    "GrasslandaTown",
    "zDesertaTown",
    "ySnowaTown",
    "xSpaceaaTown",
    "wLavaaTown",
    "vSpiritaTown",
    "uAquaaTown",
)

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
    "Positions, scales, layers and regions are the map file's. The ground, and "
    "the picture on each actor, are what the map's own code names; where it "
    "names no picture, the sprite's default is drawn instead."
)

#: What the game makes of the terrain number the scene states, and the actor
#: type that makes it. ``scripts.ActorEvents_67`` is the ``Backgrounds``
#: behaviour and it is the one place the number becomes a filename.
TERRAIN = "assets/data/Plat{number}.png"
TERRAIN_ACTOR = "Backgrounds"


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
    backgrounds: int = 0
    regions: int = 0
    #: The terrain picture drawn behind everything, where the map named one.
    terrain: str = ""

    @property
    def settled(self) -> int:
        """Actors whose picture the game's own code states outright."""
        return self.from_code - len(self.conditional)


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
            _paste_actor(canvas, actor, catalogue, read, drawn, found.platform)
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


def _paste_terrain(
    canvas: Image.Image, actor: Actor, platform: int | None, read: Source, drawn: Drawn
) -> bool:
    """Paint the ground, where this is the actor that draws it.

    A map whose code names no terrain gets none, and the page says so: inventing
    one would be drawing a place the game does not have.
    """
    if actor.type_name != TERRAIN_ACTOR or platform is None:
        return False
    identifier = TERRAIN.format(number=platform)
    picture = _picture(identifier, read)
    if picture is None:
        return False
    # At the actor's stated position and not offset by its origin: the game
    # adds this as an image instance rather than drawing it as the actor's own
    # frame, so the origin of the two-pixel sprite it hangs off says nothing
    # about where the picture goes.
    canvas.alpha_composite(picture, (actor.x, actor.y))
    drawn.terrain = PurePosixPath(identifier).name
    drawn.actors += 1
    drawn.drawn_as[actor.name] = drawn.terrain
    return True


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
    platform: int | None,
) -> None:
    """Draw one actor: the ground, what its code names, or its sprite's default."""
    if _paste_terrain(canvas, actor, platform, read, drawn):
        return
    sprite = catalogue.sprites.get(actor.sprite_id or -1)
    if sprite is None:
        drawn.missing[actor.name] = "the resource table has no sprite for this type"
        return
    animation = _chosen(sprite, actor, drawn)
    if animation is None:
        drawn.missing[actor.name] = "no animation of its sprite could be found"
        return
    stem = f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png"
    sheet = _picture(stem, read)
    if sheet is None:
        drawn.missing[actor.name] = f"{stem} is not packed"
        return
    frame = sheet.crop(Grid(animation.across, animation.down).boxes(sheet.size, 1)[0])
    origin = (animation.origin_x, animation.origin_y)
    if actor.scale_x != 1.0 or actor.scale_y != 1.0:
        frame = frame.resize(
            (
                max(1, round(frame.width * actor.scale_x)),
                max(1, round(frame.height * actor.scale_y)),
            )
        )
        # The origin is a point inside the frame, so it scales with it.
        origin = (
            round(origin[0] * actor.scale_x),
            round(origin[1] * actor.scale_y),
        )
    if actor.angle:
        frame = frame.rotate(-actor.angle, expand=True)
    canvas.alpha_composite(frame, (actor.x - origin[0], actor.y - origin[1]))
    drawn.actors += 1
    drawn.drawn_as[actor.name] = animation.name


def _chosen(sprite: Sprite, actor: Actor, drawn: Drawn) -> Animation | None:
    """The animation to draw, and which of the two ways it was decided.

    The map's own code first. Its default only where nothing names one, and
    counted apart -- the default is what the engine starts an actor on, not
    something anybody said about this instance.
    """
    for name in actor.animations:
        for one in sprite.animations:
            if one.name == name:
                drawn.from_code += 1
                if len(actor.animations) > 1:
                    drawn.conditional[actor.name] = actor.animations
                return one
    if actor.animations:
        drawn.unmatched[actor.name] = actor.animations
    drawn.from_default += 1
    return sprite.animation(sprite.default_animation)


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


def page(drawings: list[tuple[Map, Drawn, Path]], version: str) -> str:
    """The whole page: what every drawing shares, then one section each."""
    lines = [
        "# Maps, drawn from their own files",
        "",
        f"**{version}**, written by `core.tools.scenes.map_picture`; do not "
        "hand-edit. Each picture is built from the map file, except for two "
        "things it does not state: the ground, and which animation each thing "
        "is drawn as. Both come from the map's own compiled behaviour, and "
        "every section says how far that reached.",
        "",
        "| Map | Ground | Actors | Named by its code | On a default | Regions |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for found, drawn, _picture in drawings:
        lines.append(
            f"| `{found.name}` | `{drawn.terrain or '--'}` | {len(found.actors)} | "
            f"{drawn.settled} | {drawn.from_default} | {drawn.regions} |"
        )
    lines.append("")
    for found, drawn, picture in drawings:
        lines += note(found, drawn, picture)
    return "\n".join(lines)


def note(found: Map, drawn: Drawn, picture: Path) -> list[str]:
    """One map's section: the picture, then what is in it and what is not."""
    lines = [
        "---",
        "",
        f"## {found.name}",
        "",
        f"`scene-{found.id}.mbs`, {found.width} by {found.height}.",
        "",
        f"![{found.name}]({picture.parent.name}/{picture.name})",
        "",
        "### Placed from the file",
        "",
        f"- **{drawn.actors} of {len(found.actors)} actors**, each at the `x` and "
        "`y` its record states, at its own scale and angle.",
        f"- **{len(found.layers)} layers**, drawn back to front by the `order` "
        f"each one states; {drawn.backgrounds} of them draw a background picture.",
        f"- **{drawn.regions} of {len(found.regions)} regions**, outlined where "
        "their points put them.",
        "- the colour behind everything, from the map's own backdrop.",
        "",
        "### From the game's code: the ground",
        "",
        (
            f"`{drawn.terrain}`, which is what the map's own behaviour names it. "
            "The map file says nothing about the ground at all."
            if drawn.terrain
            else "**Nothing.** This map's code names no terrain picture, so it "
            "is drawn without one rather than with a guessed one."
        ),
        "",
        "### Not from the file: which picture each actor shows",
        "",
        "An actor instance names an actor type and nothing else. The picture "
        "comes from the map's own compiled behaviour -- "
        "`c.getActor(7).setAnimation(\"Furnace\")` -- which is a different "
        "source and is counted as one.",
        "",
        "| | |",
        "| --- | ---: |",
        f"| named outright by the map's code | {drawn.settled} |",
        f"| named twice, because the call is conditional | "
        f"{len(drawn.conditional)} |",
        f"| nothing names one, so the sprite's default is drawn | "
        f"{drawn.from_default - len(drawn.unmatched)} |",
        f"| named something this actor's sprite has not got | "
        f"{len(drawn.unmatched)} |",
        "",
    ]
    if drawn.unmatched:
        lines += [
            "A scene can call `getActor(n)` on an actor it makes while it runs "
            "rather than one the map file placed, so a name can arrive for "
            "something else. These are drawn as their default instead:",
            "",
            *[
                f"- `{name}` -- named {' or '.join(f'`{one}`' for one in names)}, "
                "which its sprite has not got"
                for name, names in sorted(drawn.unmatched.items())
            ],
            "",
        ]
    if drawn.conditional:
        lines += [
            "The conditional ones are drawn as the first candidate and the "
            "other is listed. Which it is depends on the state of the game:",
            "",
            *[
                f"- `{name}` -- {' or '.join(f'`{one}`' for one in names)}"
                for name, names in sorted(drawn.conditional.items())
            ],
            "",
        ]
    lines += ["| Actor | Drawn as |", "| --- | --- |"]
    for name, animation in drawn.drawn_as.items():
        lines.append(f"| `{name}` | `{animation}` |")
    lines += ["", "### Left out", ""]
    if not drawn.missing:
        lines.append("Nothing. Every actor the file lists is in the picture.")
    else:
        lines.append("| Actor | Why |")
        lines.append("| --- | --- |")
        for name, why in sorted(drawn.missing.items()):
            lines.append(f"| `{name}` | {why} |")
    lines.append("")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="")
    parser.add_argument(
        "--map",
        default=",".join(DEFAULT_MAPS),
        help="Comma-separated map names. Defaults to one town per world.",
    )
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument("--pictures", type=Path, default=PICTURES)
    arguments = parser.parse_args(argv)

    archive = Archive()
    entry = _entry(archive, arguments.version)
    source = archive.read_bundle(entry.sha256)
    assets = read_manifest(source)
    pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    tree = parse(source)
    typedefs = read_typedefs(tree)
    catalogue = read_catalogue(_packed(assets, pak, "resources.mbs"), typedefs)
    wanted = [one.strip() for one in arguments.map.split(",") if one.strip()]
    maps = _maps_named(assets, pak, typedefs, catalogue, tree, wanted)

    read = from_pak(pak, assets)
    arguments.pictures.mkdir(parents=True, exist_ok=True)
    drawings = []
    for found in maps:
        drawn = render(found, catalogue, read)
        picture = arguments.pictures / f"{found.name}.png"
        drawn.picture.save(picture)
        drawings.append((found, drawn, picture))
        print(
            f"{found.name}: {drawn.actors} of {len(found.actors)} actors drawn, "
            f"{drawn.settled} named by the map's code, {drawn.from_default} on "
            f"their sprite's default -> {picture}"
        )
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(page(drawings, entry.label), encoding="utf-8")
    print(f"-> {arguments.out}")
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


def _maps_named(
    assets: list[Asset],
    pak: Pak,
    typedefs: Typedefs,
    catalogue: Catalogue,
    tree: Tree,
    wanted: list[str],
) -> list[Map]:
    """The maps with these names, in the order they were asked for.

    Every map file is decoded, because a map is asked for by name and its name
    is inside it. That is 161 files and under a second.

    Raises:
        SystemExit: If any of the names is not a map in this capture.
    """
    art = catalogue.art()
    shown = find_scene_animations(tree)
    platforms = find_scene_platforms(tree)
    found: dict[str, Map] = {}
    for asset in assets:
        name = asset.name
        if not asset.id.endswith(".mbs") or not name.startswith("scene-"):
            continue
        if not name.removeprefix("scene-").isdigit():
            continue
        one = read_map(pak.read(asset), typedefs, art, shown, platforms)
        found[one.name] = one
    missing = [one for one in wanted if one not in found]
    if missing:
        raise SystemExit(
            f"No map in this capture is called {', '.join(missing)}. "
            f"There are {len(found)} of them."
        )
    return [found[one] for one in wanted]


def _packed(assets: list[Asset], pak: Pak, name: str) -> bytes:
    for asset in assets:
        if asset.id == f"assets/data/{name}":
            return pak.read(asset)
    raise SystemExit(f"The manifest does not list assets/data/{name}.")


if __name__ == "__main__":
    raise SystemExit(main())
