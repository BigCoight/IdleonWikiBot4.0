"""Draw one map from its own file, and say what is not in the picture.

A rendered map is persuasive whether or not it is right, so this draws only what
``scene-<id>.mbs`` states and writes the rest down beside it:

**Placed from the file.** The map's own size; the colour behind it; which image
background each layer draws and in what order; every actor's position, scale,
angle, layer and order within that layer; every region's outline. All of it is
read at the address the engine's own type declarations put it at.

**Where an actor stands** is three things together, and getting two of them
right still puts the furniture in the wrong place::

    left = x + origin0X - originX - (grow - 1) * width / 2

The actor's own point is its stated position plus the origin of its sprite's
**default** animation; whatever animation is shown hangs from that point by its
own origin; and growth happens about the shown frame's centre.

Measured against seven screenshots, one town per world: of 34 actors found in
them by a template search, **31 land within 2 pixels and 24 within 1**, with the
camera measured off the painted ground and nothing else fitted. The other three
are not placement errors and neither is a rule that would move them --
`GrasslandaTown`'s anvil is one of two animations the ``init`` names, so the
picture shows the other one, and `wLavaaTown`'s three volcanoes are stopped on a
frame by a handler that is not ``init``, whose plume is the same shape 25 pixels
higher. **A picture drawn from ``init`` shows the map, and a screenshot shows a
moment**; where those differ the difference is the answer rather than an error.

The middle term is the one that hides. An actor is built from its type's sprite
and takes the default animation's origin, and the ``setAnimation`` in the map's
``init`` changes the picture afterwards **without moving the actor** -- so
leaving it out costs nothing whenever the default is what gets drawn, and is
wrong by a whole sprite whenever it is not. Left out, it reads as a residual
constant per sprite once everything else is right: every actor of sprite 54 out
by (+26.5, +60), which is where ``Sewer``'s origin is, and every actor of sprite
359 by (+35.8, +25.2), which is ``BoxTrap``'s.

The growth term is not fitted either: the engine's own ``createActor`` moves a
scaled actor by ``(origin - centre) * (scale - 1)``, and its ``setOriginPoint``
defines that offset as ``origin - centre``.

**From the game's code: the ground.** A map is one painted image -- the earth,
the platforms, the trees -- and the map file does not mention it. The scene names
it by number and the ``Backgrounds`` actor turns that into ``Plat13.png``. It is
drawn **where that actor stands, in that actor's place in the draw order**, which
is what puts it in front of the parallax sky and behind everything else. Every
map places a ``Backgrounds``, and without this it is the one actor that comes
out blank.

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

**How the map arranges itself, which the file does not say either.**
``setAnimation`` is one of twelve calls a map's ``init`` makes on an actor its
file placed -- 265 are moved, 63 grown, 46 stopped on a chosen frame, 351 sent
to the back of their layer, 10 tinted, and 3 put next to a named neighbour in
the draw order. All of them are read (:mod:`extract.scene_code`) and all of them
are counted on the page, because each is a statement the map file does not make.

**Two of the twelve say something a number cannot.** A tint is
``setFilter([createHueFilter(200)])``, a rotation round the hue circle, and it
is applied -- an actor the map recolours and a picture draws in the sprite's own
colour is wrong in the same way as one drawn at half size. A depth is
``setZIndex(getActor(6).getZIndex() + 1)``, which is a place in the order rather
than a number: **no ``setZIndex`` in the game gives one**, and the five that
measure from ``OriginPixelActor`` measure from the player, who is not in the map
file and not in a picture of it, so those are named on the page and not obeyed.

Only ``init`` is followed. The same calls appear in the handlers that run while
the game is played, where they are animation rather than layout: of 309 ``setY``
calls, 277 are in ``init`` and the rest move something mid-play. And a call
inside a branch is kept as a candidate rather than applied -- **51 of the 54
actors some ``init`` hides or recycles are hidden conditionally**, so obeying
them all empties maps of furniture a player can plainly see.

**Whose map it is.** Most of what a map hides, it hides for some players and not
others: of the 54 actors a map takes out, **51 it takes out conditionally**, on
a quest, an account option or whether an event is running. Given a save
(``--save``) those questions are put and answered, and the picture is that
player's -- 20 of the 51 removed, 18 kept, 12 the save cannot answer. Without
one every conditional removal is drawn and the page says no save was read, which
is a picture of what the map holds rather than of what anybody sees.

Each of them is named on the page with the question and the answer, in the
values it reads -- ``0 == OptionsListAccount[249]`` -- because a reader whose own
game differs needs to see what was asked. A save that does not carry the value
answers **nothing rather than no**: "this account has not got that far" and "the
question does not hold" are different facts and only one may hide an actor.

**A drawn map is the map as it loads, not as a given player sees it.** The
terrain picture carries the level requirement of each way out of the map --
``Lv 22``, ``Lv 7`` -- painted into it, and a player past those levels does not
see them. Nothing switches them off: **an actor is drawn over them**, which is
why the draw order below follows the order the ``init`` makes its calls in
rather than the file's alone. A rendered map shows the signs wherever the actor
that covers them is one the map only sometimes places.
"""

from __future__ import annotations

import argparse
import io
import math
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

from PIL import Image, ImageDraw
from tree_sitter import Tree

from idleonwikibot import paths
from idleonwikibot.core.export.images import Source, from_pak
from idleonwikibot.core.extract.errors import SectionNotFound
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
from idleonwikibot.core.extract.runner import load_section
from idleonwikibot.core.extract.scene_code.animations import (
    find_scene_animations,
    find_scene_platforms,
)
from idleonwikibot.core.extract.scene_code.arrangement import find_scene_arrangement
from idleonwikibot.core.extract.scene_code.backgrounds import find_map_backgrounds
from idleonwikibot.core.extract.scene_code.creations import Creation, find_scene_creations
from idleonwikibot.core.extract.scene_code.events import Event, find_event
from idleonwikibot.core.extract.scene_code.growth import (
    find_actor_animation_growth,
    find_actor_growth,
)
from idleonwikibot.core.extract.scene_code.portals import find_portal_pictures
from idleonwikibot.core.extract.scene_code.questions import EVENT, Gate
from idleonwikibot.core.save.state import load_save
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.repos.version import Version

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

#: What the same actor draws instead while the event runs. The bundle names
#: two maps that have one -- ``13 == Platforms[1] || 10 == Platforms[1]`` --
#: and exactly two ship, `PlatE10.png` and `PlatE13.png`, so the rule and
#: the art agree and a missing variant means the map has none.
EVENT_TERRAIN = "assets/data/PlatE{number}.png"
TERRAIN_ACTOR = "Backgrounds"

#: How a map asks the player a question: one value out of a save, by the
#: container the game keeps it in and the path into it.
Reader = Callable[[str, tuple[int | str, ...]], Any]

#: The other hanger, and what it hangs. `StaticBG`'s own sprite is two
#: pixels square; the sky, the far hills and the trees behind the ground are
#: all in this one picture, and the map file mentions none of it.
SKY = "assets/data/{number}bg.png"
SKY_ACTOR = "StaticBG"

#: A portal faces whichever way the map that made it asked for. Its
#: behaviour reads its own settings out of the list the scene pushes --
#: ``_FlipPortal = dummyActor[1]`` -- and then
#: ``1 == this._FlipPortal && this.actor.growTo(-1, 1, .01)``. **22 of the
#: 40 portals a map states outright are flipped**, so drawing them all one
#: way faces half of them into the wall.
PORTAL = 47
FLIP_SLOT = 1

#: The view the game shows at once, the sizes past which `StaticBG` starts
#: sliding itself against it, and how far it slides across a whole map. All six
#: are its behaviour's own literals::
#:
#:     970 < getSceneWidth()  && setX(round(screenX - screenX/(sceneWidth-960)*240))
#:     550 < getSceneHeight() && setY(round(screenY + _YinitialBG
#:                                         - screenY/(sceneHeight-540)*135))
#:
#: **The slide is exactly the picture's slack.** Every sky the game ships is
#: 1200 by 675 against a 960 by 540 view, and 1200 - 960 is 240 while 675 - 540
#: is 135. So the picture covers the view at every camera position and **never
#: repeats and never runs out**, which is what makes repeating one to fill a
#: wide map a thing the game does not draw.
VIEW_WIDTH = 960
VIEW_HEIGHT = 540
SCROLLS_PAST = 970
SLIDES_PAST = 550
SLIDE_X = 240
SLIDE_Y = 135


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


def render(
    found: Map,
    catalogue: Catalogue,
    read: Source,
    growth: dict[int, tuple[float, float]] | None = None,
    portals: dict[tuple[int, int], str] | None = None,
    player: Reader | None = None,
    plain: bool = False,
    leave_out: frozenset[str] = frozenset(),
    frame_of: dict[str, int] | None = None,
    only: frozenset[str] | None = None,
) -> Drawn:
    """Draw one map.

    Args:
        found: The decoded map.
        catalogue: The resource table, for each actor type's sprite and grid.
        read: Reads one asset's bytes by its manifest id.
        plain: The picture alone, without the regions, the actors' names and
            the banner: a picture to cut from rather than to check.
        leave_out: Actors not drawn, by name, for a caller that draws them itself.
        frame_of: ``actor name -> frame`` to draw in place of the one the map
            starts it on: one frame of an animation, for a caller drawing each.
        only: The actors drawn, by name, on a clear canvas with no ground, sky,
            backdrop or created actors; None draws the whole map.

    Layers are drawn back to front by their ``order``, which counts down, and
    the actors on a layer in the order the file lists them within it. Both are
    the file's own orderings; nothing here re-sorts by position or by size.
    """
    clear = (0, 0, 0, 0)
    canvas = Image.new("RGBA", (found.width, found.height), clear if only is not None else _colour(found))
    drawn = Drawn(picture=canvas)
    layers = sorted(found.layers, key=lambda one: -one.order)
    for layer in layers:
        if only is None and layer.resource_id is not None and _paste_background(
            canvas, layer.resource_id, read
        ):
            drawn.backgrounds += 1
        for actor in _on_layer(found, layer.id):
            if actor.name in leave_out or (only is not None and actor.name not in only):
                continue
            _paste_actor(
                canvas,
                actor,
                catalogue,
                read,
                drawn,
                found.platform,
                found.background,
                player,
                (frame_of or {}).get(actor.name),
            )
    for one in found.created if only is None else ():
        _paste_created(canvas, one, catalogue, read, drawn, growth, found, portals)
    if plain:
        return drawn
    _outline_regions(canvas, found, drawn)
    _label_actors(canvas, found)
    drawn.picture = _bannered(canvas)
    return drawn


def actor_frames(
    actor: Actor, catalogue: Catalogue, read: Source
) -> tuple[Animation, list[tuple[Image.Image, tuple[int, int]]]] | None:
    """Every frame of the animation an actor shows, each grown, turned and
    tinted as :func:`_paste_actor` draws it, with the corner it goes at.

    None where the actor has no sprite, animation or sheet to cut.
    """
    sprite = catalogue.sprites.get(actor.sprite_id or -1)
    if sprite is None:
        return None
    animation = _chosen(sprite, actor, Drawn(picture=Image.new("RGBA", (1, 1))))
    if animation is None:
        return None
    sheet = _picture(f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png", read)
    if sheet is None:
        return None
    anchor = _anchor(sprite, read)
    placed = []
    for box in Grid(animation.across, animation.down).boxes(sheet.size, animation.frames):
        frame = sheet.crop(box)
        width, height = frame.width, frame.height
        grow_x, grow_y = actor.grown_x, actor.grown_y
        if abs(grow_x) != 1.0 or abs(grow_y) != 1.0:
            frame = frame.resize((max(1, round(width * abs(grow_x))), max(1, round(height * abs(grow_y)))))
        if grow_x < 0:
            frame = frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        if grow_y < 0:
            frame = frame.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        if actor.angle:
            frame = frame.rotate(-actor.angle, expand=True)
        if actor.arrangement is not None and actor.arrangement.hue is not None:
            frame = _turned(frame, actor.arrangement.hue)
        placed.append((frame, _corner(actor, animation, anchor, width, height)))
    return animation, placed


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
    """The actors of one layer, in the order they are drawn.

    The file's own ``orderInLayer``, then whatever the map's ``init`` says about
    it: 351 actors are sent to the back as the map loads and two are brought to
    the front, and an actor that draws over the terrain's painted level signs is
    the reason the signs are not visible in the game.

    **Each call is applied in the order the handler makes it.** ``sendToBack``
    puts that actor behind everything at the moment it runs, so of two actors
    sent back the *later* call ends up further back -- hence the reversal below.
    That is not a detail worth skipping: no map sends exactly one actor back,
    and 148 of the 157 that send any send two, so the order of the calls decides
    every map that does it at all.
    """

    def order(one: Actor) -> tuple[int, int, int]:
        rank, at = 0, 0
        if one.arrangement is not None:
            if one.arrangement.to_back:
                # Later call, further back.
                rank, at = -1, -one.arrangement.ordered_at
            elif one.arrangement.to_front:
                rank, at = 1, one.arrangement.ordered_at
        return rank, at, one.order_in_layer

    here = sorted((one for one in found.actors if one.layer_id == layer_id), key=order)
    return _beside_neighbours(here)


def _beside_neighbours(here: list[Actor]) -> list[Actor]:
    """Put each actor whose depth is measured from another one next to it.

    ``setZIndex(getActor(5).getZIndex() + 1)`` says *immediately in front of
    actor 5*, which is a place in the order rather than a number -- and it is
    the only form the game uses, so an actor's own depth is never stated and
    this is the whole of what ``setZIndex`` can be honoured as.

    An actor whose neighbour is on another layer is left where it is, because a
    layer is drawn as a whole and moving one actor between two would put it in
    front of or behind everything on both.
    """
    order = list(here)
    for one in here:
        arranged = one.arrangement
        if arranged is None or arranged.beside is None:
            continue
        other, step = arranged.beside
        anchor = next((two for two in order if two.instance_id == other), None)
        if anchor is None or anchor is one:
            continue
        order.remove(one)
        where = order.index(anchor)
        order.insert(where + 1 if step > 0 else where, one)
    return order


def _paste_terrain(
    canvas: Image.Image,
    actor: Actor,
    platform: int | None,
    read: Source,
    drawn: Drawn,
    player: Reader | None = None,
) -> bool:
    """Paint the ground, where this is the actor that draws it.

    A map whose code names no terrain gets none, and the page says so: inventing
    one would be drawing a place the game does not have.
    """
    if actor.type_name != TERRAIN_ACTOR or platform is None:
        return False
    identifier = TERRAIN.format(number=platform)
    if player is not None and player(EVENT, ()) == 1:
        # The ground is repainted for the event on the two maps that have a
        # variant, which is what makes `GrasslandaTown` autumn rather than green
        # in a screenshot taken while one is running.
        during = EVENT_TERRAIN.format(number=platform)
        if _picture(during, read) is not None:
            identifier = during
    picture = _picture(identifier, read)
    if picture is None:
        return False
    # At the actor's stated position and not offset by its origin: the game
    # adds this as an image instance rather than drawing it as the actor's own
    # frame, so the origin of the two-pixel sprite it hangs off says nothing
    # about where the picture goes.
    canvas.alpha_composite(picture, (round(actor.placed_x), round(actor.placed_y)))
    drawn.terrain = PurePosixPath(identifier).name
    drawn.actors += 1
    drawn.drawn_as[actor.name] = drawn.terrain
    return True


def _paste_sky(
    canvas: Image.Image,
    actor: Actor,
    background: int | None,
    read: Source,
    drawn: Drawn,
) -> bool:
    """Hang a map's parallax picture where its ``StaticBG`` stands.

    The same trick as the ground: the actor's own sprite is two pixels square
    and the picture is attached to it as the map loads. Without it `zDesertaTown`
    has a white sky -- it declares no background layer at all -- and
    `ySnowaTown` has clouds and no mountains or conifers, both of which live in
    its own `bg.png` rather than in the layer the file does declare.

    **It is drawn once and never repeated.** The picture is 1200 wide against a
    map that can be 2912, and that is not a mistake in it: it is a parallax
    layer whose slide is exactly its slack over the view, so the game covers
    every camera position with it and never shows two copies. Repeating it to
    fill a wide map draws seams the game has not got -- at x 1200 on
    `uAquaaTown` that puts the picture's first column where the game puts its
    147th -- so the rest of the width is left as the map's own backdrop colour
    and the page says which camera this is.
    """
    if actor.type_name != SKY_ACTOR or background is None:
        return False
    identifier = SKY.format(number=background)
    picture = _picture(identifier, read)
    if picture is None:
        return False
    camera = _middle_camera(canvas.width, canvas.height)
    left, top = _slid(camera, canvas.width, canvas.height, actor)
    canvas.alpha_composite(picture, (left, top))
    drawn.sky = PurePosixPath(identifier).name
    drawn.camera = camera
    drawn.actors += 1
    drawn.drawn_as[actor.name] = drawn.sky
    return True


def _middle_camera(width: int, height: int) -> tuple[int, int]:
    """The camera position a picture of a whole map is drawn for.

    A parallax layer has no place on a picture of a whole map, because what is
    behind a given spot depends on where the player is standing: a spot is in
    view from any camera in a 960-wide range, and the sky moves 842 pixels
    across that range on the widest map. **So a still picture has to choose one
    camera and say which**, and this chooses the middle -- the view a player
    standing in the middle of the map has.
    """
    return (max(0, width - VIEW_WIDTH) // 2, max(0, height - VIEW_HEIGHT) // 2)


def _slid(
    camera: tuple[int, int], width: int, height: int, actor: Actor
) -> tuple[int, int]:
    """Where `StaticBG` puts its picture when the camera is there.

    Its own arithmetic, and its own thresholds: a map no wider than 970 does not
    scroll sideways at all, so the sky stays where the file put it, and the same
    downwards at 550. ``_YinitialBG`` is the actor's own y as the map loads,
    which is :attr:`Actor.placed_y`.

    Both halves are confirmed against the town screenshots: the horizontal to a
    tenth of a pixel on three towns, and the vertical **exactly** -- 0 pixels out
    -- on `zDesertaTown`, `wLavaaTown`, `vSpiritaTown` and `uAquaaTown`, whose
    skies sit at three different `_YinitialBG` values and three different
    cameras.

    **`camera` is the game's `getScreenY()`, which a screenshot's top row is
    not.** Every screenshot of this game carries a 32-pixel window title bar, so
    the scene row shown at image row 0 is 32 above the one the engine calls the
    camera. Everywhere else that difference cancels -- an actor is drawn at
    `y - camera`, and measuring the camera off the same image puts the 32 into
    both terms -- but here the camera is an argument to a formula rather than an
    origin, and 32 of it survives as ``32 * SLIDE_Y / (height - VIEW_HEIGHT)``.
    That is 8.9 pixels on a map 1024 tall, which is the nine this was reported
    as being out by before the bar was taken off.
    """
    left, top = _rounded(actor.placed_x), _rounded(actor.placed_y)
    if width > SCROLLS_PAST:
        across = width - VIEW_WIDTH
        left = camera[0] - _rounded(camera[0] * SLIDE_X / across)
    if height > SLIDES_PAST:
        down = height - VIEW_HEIGHT
        top = camera[1] + _rounded(actor.placed_y) - _rounded(camera[1] * SLIDE_Y / down)
    return left, top


def _rounded(value: float) -> int:
    """``Math.round``, which is what the behaviour being copied here uses.

    Python rounds a half to the nearest even number and JavaScript rounds it up,
    so 66.5 is 66 to one and 67 to the other. That is half a pixel on a
    background and it is free to get right, which is the only reason to write
    this rather than call ``round``.
    """
    return math.floor(value + 0.5)


def _paste_background(canvas: Image.Image, resource: int, read: Source) -> bool:
    """Draw one image-background layer, repeated across the map.

    **A background is a tile, not a picture the size of the map.**
    `ySnowaTown` is 1312 by 896 and its background is 600 by 540, so pasting it
    once covers under half the width and leaves the rest empty -- which reads as
    a map whose sky failed to load rather than as one drawn wrong. The game
    repeats it, and so does this.

    Where the tile is as large as the map, which is the common case, the loop
    runs once and this is a single paste.
    """
    picture = _picture(f"assets/graphics/1x/background-{resource}-0.png", read)
    if picture is None:
        return False
    for top in range(0, canvas.height, max(1, picture.height)):
        for left in range(0, canvas.width, max(1, picture.width)):
            canvas.alpha_composite(picture, (left, top))
    return True


def _paste_actor(
    canvas: Image.Image,
    actor: Actor,
    catalogue: Catalogue,
    read: Source,
    drawn: Drawn,
    platform: int | None,
    background: int | None = None,
    player: Reader | None = None,
    shown_frame: int | None = None,
) -> None:
    """Draw one actor: the sky, the ground, what its code names, or a default.

    ``shown_frame`` draws that frame of its animation in place of the map's own.
    """
    if _paste_terrain(canvas, actor, platform, read, drawn, player):
        return
    if _paste_sky(canvas, actor, background, read, drawn):
        return
    if not actor.visible:
        # Hidden or recycled as the map loads. Named rather than dropped: an
        # actor missing from a picture and missing from the page beside it reads
        # as something this could not draw.
        removed = actor.arrangement.removed if actor.arrangement else "removed"
        drawn.removed[actor.name] = removed
        return
    if _gated_away(actor, drawn, player):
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
    boxes = Grid(animation.across, animation.down).boxes(sheet.size, animation.frames)
    if not boxes:
        drawn.missing[actor.name] = f"{stem} holds no frame"
        return
    index = 0
    if actor.arrangement is not None and actor.arrangement.frame is not None:
        index = actor.arrangement.frame % len(boxes)
        drawn.on_frame[actor.name] = index
    if shown_frame is not None:
        index = shown_frame % len(boxes)
    frame = sheet.crop(boxes[index])

    # The size before growth, which is what the growth is measured about.
    width, height = frame.width, frame.height
    grow_x, grow_y = actor.grown_x, actor.grown_y
    if abs(grow_x) != 1.0 or abs(grow_y) != 1.0:
        frame = frame.resize(
            (
                max(1, round(width * abs(grow_x))),
                max(1, round(height * abs(grow_y))),
            )
        )
    # A negative factor is a flip. Three actors in the game are grown by one.
    if grow_x < 0:
        frame = frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if grow_y < 0:
        frame = frame.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    if actor.angle:
        frame = frame.rotate(-actor.angle, expand=True)
    if actor.arrangement is not None and actor.arrangement.hue is not None:
        frame = _turned(frame, actor.arrangement.hue)
    canvas.alpha_composite(
        frame,
        _corner(actor, animation, _anchor(sprite, read), width, height),
    )
    drawn.actors += 1
    drawn.drawn_as[actor.name] = animation.name
    if actor.arrangement is not None and actor.arrangement.touched:
        drawn.arranged[actor.name] = _describe(actor)


def _turned(frame: Image.Image, degrees: float) -> Image.Image:
    """The frame with its colours turned round the hue circle.

    Ten actors are tinted by their map's ``init`` and every one of them is
    ``setFilter([createHueFilter(<degrees>)])`` -- a hue rotation, which leaves
    what is transparent transparent. So the alpha is carried across rather than
    run through the conversion: taking it through `HSV` and back would flatten
    every soft edge the sprite has into a hard one.
    """
    alpha = frame.getchannel("A")
    hue, saturation, value = frame.convert("RGB").convert("HSV").split()
    step = round(degrees / 360 * 256) % 256
    turned = Image.merge(
        "HSV", (hue.point(lambda one: (one + step) % 256), saturation, value)
    ).convert("RGB")
    turned.putalpha(alpha)
    return turned


def _anchor(sprite: Sprite, read: Source) -> tuple[float, float]:
    """The centre of a sprite's default frame, which is where its actors stand.

    Measured off the shipped sheet rather than taken from the animation's own
    ``width``/``height``, because those are the whole sheet's: ``Sewer`` states
    106 by 232 and is a two-by-two grid of 53 by 116 frames.
    """
    default = sprite.animation(sprite.default_animation)
    if default is None:
        return (0.0, 0.0)
    sheet = _picture(f"assets/graphics/1x/sprite-{sprite.id}-{default.id}.png", read)
    if sheet is None:
        return (float(default.origin_x), float(default.origin_y))
    boxes = Grid(default.across, default.down).boxes(sheet.size, default.frames)
    if not boxes:
        return (float(default.origin_x), float(default.origin_y))
    left, top, right, bottom = boxes[0]
    return ((right - left) / 2, (bottom - top) / 2)


def _portal_picture(
    one: Creation, found: Map, portals: dict[tuple[int, int], str] | None
) -> str:
    """What colour a portal is, which is neither the map's word nor its type's.

    Its behaviour picks from the two things known about every portal: which map
    it stands on and which of that map's portals it is. `GrasslandaTown` is map
    0, and its portal 0 is orange where its others are green -- so drawing them
    all as the sprite's default paints one of them the wrong colour.
    """
    if one.type_id != PORTAL or not portals or found.number is None:
        return ""
    if not one.parameters:
        return ""
    return portals.get((found.number, int(one.parameters[0])), "")


def _corner(
    actor: Actor,
    animation: Animation,
    anchor: tuple[float, float],
    width: int,
    height: int,
) -> tuple[int, int]:
    """Where the frame's top-left goes.

    **An actor's point is the centre of its sprite's default frame, and whatever
    animation is shown hangs from that point by its own origin, grown about its
    own centre.**

    Each part is measured. The engine's own ``createActor`` shifts a scaled
    actor by ``(origin - centre) * (scale - 1)`` and its ``setOriginPoint``
    defines ``currOffset`` as ``origin - centre``, which together give the growth
    term without any fitting. That term alone leaves a residual **constant per
    sprite** -- (+26.5, +60) for every actor of sprite 54 across four different
    camera positions, (+35.8, +25.2) for sprite 359 -- and that is the centre of
    each sprite's *default* frame: ``Sewer`` is 53 by 116 and ``BoxTrap`` 70 by
    50.

    That is the engine keeping the actor where its type put it. An actor is
    built from its sprite's default animation, and the ``setAnimation`` in the
    map's ``init`` changes the picture afterwards **without moving the actor**.

    **It is the centre and not the origin, which those two sprites cannot tell
    apart** -- both have their default animation's origin exactly at its centre,
    so either reading fits them. The NPCs separate the two: sprite 84's default
    is ``TP_Pete``, 41 by 33, with its origin at (20, 33) -- the foot, 16.5
    below the centre -- and reading the origin draws every NPC 16 to 17 pixels
    into the ground. That 16.5 is the half-pixel of x error as well.
    """
    grow_x, grow_y = abs(actor.grown_x), abs(actor.grown_y)
    left = actor.placed_x + anchor[0] - animation.origin_x - (grow_x - 1) * width / 2
    top = actor.placed_y + anchor[1] - animation.origin_y - (grow_y - 1) * height / 2
    return round(left), round(top)


def _describe(actor: Actor) -> str:
    """What the map's code does to one actor, for the page."""
    one = actor.arrangement
    assert one is not None
    said = []
    if one.x is not None or one.y is not None:
        said.append(f"moved to ({actor.placed_x:g}, {actor.placed_y:g})")
    if one.grow_x != 1.0 or one.grow_y != 1.0:
        said.append(f"grown by ({one.grow_x:g}, {one.grow_y:g})")
    if one.frame is not None:
        said.append(f"stopped on frame {one.frame}")
    if one.to_back:
        said.append("sent to the back")
    if one.to_front:
        said.append("brought to the front")
    if one.hue is not None:
        said.append(f"tinted {one.hue:g} degrees round the hue circle")
    if one.beside is not None:
        other, step = one.beside
        where = "in front of" if step > 0 else "behind"
        said.append(f"drawn {where} actor {other}")
    return ", ".join(said)


def _paste_created(
    canvas: Image.Image,
    one: Creation,
    catalogue: Catalogue,
    read: Source,
    drawn: Drawn,
    growth: dict[int, tuple[float, float]] | None,
    found: Map,
    portals: dict[tuple[int, int], str] | None,
) -> None:
    """Draw one actor the map's ``init`` made rather than its file placed.

    Nothing names an animation for these -- the call states a type and a place
    and no more -- so each is drawn as its sprite's declared default, which is
    what the engine starts it on. Their type's own growth still applies: a
    `Portal` gives itself ``growTo(-1, 1)``, which is a flip.

    Drawn after everything the file places, because the map makes them while it
    loads and this cannot know which layer they land on. That is a choice and it
    is the one that shows them; a portal behind the ground would be a picture
    that says the map has no way out of it.
    """
    art = catalogue.art().get(one.type_id)
    sprite = catalogue.sprites.get(art.sprite_id or -1) if art else None
    if art is None or sprite is None:
        return
    # What the scene named for it, and its sprite's default only where the
    # scene named nothing. `GrasslandaTown` writes "Smile" into the attribute
    # and then makes a `Scenery3`; drawing that one as its default put a
    # campfire on a map that has none.
    animation = None
    named = one.animation or _portal_picture(one, found, portals)
    if named:
        animation = next((x for x in sprite.animations if x.name == named), None)
    if animation is None:
        animation = sprite.animation(sprite.default_animation)
        drawn.made_on_default += 1
    if animation is None:
        return
    sheet = _picture(f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png", read)
    if sheet is None:
        return
    boxes = Grid(animation.across, animation.down).boxes(sheet.size, animation.frames)
    if not boxes:
        return
    frame = sheet.crop(boxes[0])
    width, height = frame.width, frame.height
    grow_x, grow_y = (growth or {}).get(one.type_id, (1.0, 1.0))
    if (
        one.type_id == PORTAL
        and len(one.parameters) > FLIP_SLOT
        and one.parameters[FLIP_SLOT] == 1
    ):
        grow_x = -grow_x
    if abs(grow_x) != 1.0 or abs(grow_y) != 1.0:
        frame = frame.resize(
            (max(1, round(width * abs(grow_x))), max(1, round(height * abs(grow_y))))
        )
    if grow_x < 0:
        frame = frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if grow_y < 0:
        frame = frame.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    # The animation shown is the default, so its origin is the default's and the
    # two origin terms of the placement rule cancel.
    left = one.x - (abs(grow_x) - 1) * width / 2
    top = one.y - (abs(grow_y) - 1) * height / 2
    canvas.alpha_composite(frame, (round(left), round(top)))
    drawn.made[art.name] = drawn.made.get(art.name, 0) + 1


def _gated_away(actor: Actor, drawn: Drawn, player: Reader | None) -> bool:
    """Whether this player's own save says the map takes this actor out.

    **51 of the 54 actors a map hides, it hides conditionally**, and until a
    save is read there is no answer -- so the picture draws them and says it is
    showing what a map holds rather than what anybody sees. With a save the
    question can be put: `Town_Marble` is gone until that NPC's dialogue passes
    three, and `Scenery 2` until an account option is set.

    Every one is named on the page either way, with the question and this save's
    answer. **Three answers, not two** -- removed, kept, and could not be told:
    12 of the 51 hang on a call into the game's own blocks rather than on a
    value, and treating those as kept would claim an answer nobody has.

    A removal in another handler is reported and **not** applied. The picture is
    the map as it loads; `GrasslandaTown` keeps its marble through `init` and
    ``_event_Updating`` takes it away a frame later, which is why a picture can
    hold something a player never sees.
    """
    one = actor.arrangement
    if one is None:
        return False
    said: list[str] = []
    gone = False
    if one.removed_maybe:
        gone = _answer(one, player, said)
    for handler, asked in one.removed_running:
        said.append(f"removed later by `{handler}` when {asked}")
    if said:
        drawn.gated[actor.name] = "; ".join(said)
    if gone:
        drawn.removed[actor.name] = one.removed_maybe
    return gone


def _answer(one: Any, player: Reader | None, said: list[str]) -> bool:
    """Put each question `init` asks about the player, and record the answers."""
    gates = one.removed_when
    if not gates:
        said.append("drawn; the question it hangs on cannot be read")
        return False
    if player is None:
        asked = "; ".join(_asked(gate) for gate in gates)
        said.append(f"drawn; nothing was read to answer {asked}")
        return False
    # **Any** of them removes it: a map can ask more than one question and take
    # the actor out if either is answered yes.
    answers = [(gate, gate.holds(player) if gate.readable else None) for gate in gates]
    for gate, held in answers:
        if held:
            said.append(f"not drawn; the map removes it when {_asked(gate)}")
            return True
    unknown = [gate for gate, held in answers if held is None]
    if unknown:
        said.append(
            "drawn; this save cannot answer "
            + "; ".join(_asked(gate) for gate in unknown)
        )
        return False
    said.append(
        "drawn; the map would remove it when "
        + "; ".join(_asked(gate) for gate in gates)
    )
    return False


def _asked(gate: Gate) -> str:
    """The question a gate puts, in the words of the values it reads."""
    joined = f" {gate.joiner} ".join(one.render() for one in gate.tests)
    return joined or gate.text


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
        if not actor.visible:
            continue
        # Where it ends up, not where the file put it: a label left at the
        # file's position for an actor the code moves points at empty ground.
        at = (actor.placed_x, actor.placed_y)
        box = pen.textbbox(at, actor.name)
        pen.rectangle(box, fill=LABEL_BACKING)
        pen.text(at, actor.name, fill=LABEL_COLOUR)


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
        "### From the game's code: the sky, and which camera it is",
        "",
        (
            f"`{drawn.sky}`, hung on this map's `StaticBG`. It is a **parallax "
            f"layer**: it slides as the player walks, and its slide is exactly "
            f"its slack over the 960 by 540 view, so the game covers every "
            f"camera position with it and never shows two copies. A picture of "
            f"a whole map has to pick one camera -- what is behind a given spot "
            f"depends on where the player stands -- and this is drawn for the "
            f"camera at **({drawn.camera[0]}, {drawn.camera[1]})**, a player in "
            f"the middle of the map. The rest of the width is the map's own "
            f"backdrop colour rather than a repeat of the picture."
            if drawn.sky and drawn.camera is not None
            else "**Nothing.** This map's code hangs no parallax picture, so "
            "what the file's own layers draw is all there is."
        ),
        "",
        "### Not from the file: how the map arranges itself",
        "",
        "`setAnimation` is one of twelve calls a map's `init` makes on an actor "
        "its file placed. The others move it, resize it, stop it on a frame, "
        "turn its colours, take it out of the picture, or change where it sits "
        "in the draw order -- and a picture built from the file alone gets every "
        "one of them wrong. Only `init` is followed: the same calls elsewhere "
        "run while the game is played and are animation rather than layout.",
        "",
        "| | |",
        "| --- | ---: |",
        f"| actors the map's `init` rearranges | {len(drawn.arranged)} |",
        f"| actors it takes out of the picture | {len(drawn.removed)} |",
        f"| actors it stops on a chosen frame | {len(drawn.on_frame)} |",
        "",
    ]
    if drawn.arranged:
        lines += [
            "| Actor | What its `init` does |",
            "| --- | --- |",
            *[
                f"| `{name}` | {what} |"
                for name, what in sorted(drawn.arranged.items())
            ],
            "",
        ]
    lines += [
        "### What this map asks about the player",
        "",
        (
            "Every actor below is one the map takes out for some players and "
            "not others. **51 of the 54 actors a map hides, it hides "
            "conditionally**, so a picture drawn without answering these shows "
            "what a map holds rather than what anybody sees."
        ),
        "",
    ]
    if not drawn.gated:
        lines += ["Nothing on this map depends on the player.", ""]
    else:
        lines.append(
            f"Answered from `{drawn.player}`."
            if drawn.player
            else "**No save was read**, so every one of these is drawn."
        )
        lines += [
            "",
            "| Actor | What is asked, and the answer |",
            "| --- | --- |",
            *[
                f"| `{name}` | {said} |"
                for name, said in sorted(drawn.gated.items())
            ],
            "",
        ]
    lines += [
        "### Taken out by the map's own code",
        "",
    ]
    if not drawn.removed:
        lines.append("Nothing. Every actor the file lists survives its `init`.")
    else:
        lines += [
            "These are in the map file and a player never sees them: the map "
            "hides or recycles them as it loads. They are absent from the "
            "picture **on purpose**, which is a different thing from an actor "
            "this could not draw.",
            "",
            "| Actor | Which call |",
            "| --- | --- |",
            *[
                f"| `{name}` | `{why}` |"
                for name, why in sorted(drawn.removed.items())
            ],
        ]
    lines += [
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
    parser.add_argument(
        "--save",
        type=Path,
        default=None,
        help=(
            "A save to settle what this player sees. Without one every actor a map hides conditionally is drawn, and the page says so."
        ),
    )
    arguments = parser.parse_args(argv)

    archive = Archive()
    entry = _entry(archive, arguments.version)
    wanted = [one.strip() for one in arguments.map.split(",") if one.strip()]
    drawings = []
    arguments.pictures.mkdir(parents=True, exist_ok=True)
    for found, drawn in draw_maps(archive, entry, wanted, arguments.save):
        drawn.player = _whose(arguments.save)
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


def draw_maps(
    archive: Archive,
    entry: VersionEntry,
    wanted: list[str],
    save: Path | None = None,
) -> list[tuple[Map, Drawn]]:
    """Draw named maps out of one archived capture.

    Kept apart from :func:`main` so a second reader can draw the same map from a
    second capture and hold the two beside each other -- which is what a
    changelog does. Everything a picture needs comes from the capture, so two
    builds never share a resource table or a bundle between them.
    """
    loaded = load_maps(archive, entry, wanted, save)
    return [
        (found, render(found, loaded.catalogue, loaded.read, loaded.growth, loaded.portals, loaded.player))
        for found in loaded.maps
    ]


@dataclass
class Loaded:
    """Named maps and everything drawing them needs, from one capture."""

    maps: list[Map]
    catalogue: Catalogue
    read: Source
    growth: dict[int, tuple[float, float]]
    portals: dict[tuple[int, int], str]
    player: Reader | None
    #: The capture's bundle, for a caller reading its code too.
    source: bytes


def load_maps(archive: Archive, entry: VersionEntry, wanted: list[str], save: Path | None = None) -> Loaded:
    """Decode the named maps of one capture, with its resource table and pictures."""
    source = archive.read_bundle(entry.sha256)
    assets = read_manifest(source)
    pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    tree = parse(source)
    typedefs = read_typedefs(tree)
    catalogue = read_catalogue(_packed(assets, pak, "resources.mbs"), typedefs)
    player, _ = _reader(save, entry.label, find_event(tree))
    maps = _maps_named(assets, pak, typedefs, catalogue, tree, wanted, entry.label)
    return Loaded(maps, catalogue, from_pak(pak, assets), find_actor_growth(tree), find_portal_pictures(tree),
                  player, source)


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


def _reader(
    save: Path | None, version: str, event: Event | None
) -> tuple[Reader, str]:
    """A way to answer what a map asks, and what to call it on the page.

    Two sources, because a map asks two kinds of question. **What this account
    has done** comes from a save. **Whether the event is running** does not: the
    event is the calendar rather than the account, no save carries it, and the
    build states it -- which event it is and when it stops are literals compiled
    in. So that half is answered from the build and the date its capture was
    taken, and it is answered whether or not a save was given.
    """
    state = load_save(save, Version(version)) if save is not None else None
    # A build that names an event is a build made for it. The archive's date is
    # no help here: it records when a build was captured rather than when it was
    # live, and 1.20a and 1.20d were both taken on one afternoon.
    running: float | None = None if event is None else 1.0

    def read(container: str, path: tuple[int | str, ...]) -> Any:
        if container == EVENT:
            return running
        if state is None:
            return None
        return state.read(container, path)  # type: ignore[arg-type]

    whose = save.name if save is not None else ""
    return read, whose


def _whose(save: Path | None) -> str:
    """What to call the account a picture was drawn for."""
    return save.name if save is not None else ""


def _numbers(version: str) -> dict[str, int]:
    """``map name -> the number the game's own code calls it by``.

    `MapName` is that numbering, one name per position. It is **not** the scene
    id: `GrasslandaTown` is scene 3 and map 0, and the behaviours that pick a
    sky or a portal's colour test the second one.

    Returns:
        Empty where `MapName` has not been extracted for this build.
    """
    try:
        names = load_section("MapName", version, paths.SECTIONS_ROOT)
    except SectionNotFound:
        return {}
    if not isinstance(names, list):
        return {}
    return {str(one): index for index, one in enumerate(names)}


def _by_name(backgrounds: dict[int, int], version: str) -> dict[str, int]:
    """Re-key the parallax pictures from the game's map number to the map's name.

    The behaviour tests ``CurrentMap``, which is a **different numbering from
    the scene id**: `GrasslandaTown` is scene 3 and map 0, `ySnowaTown` is scene
    53 and map 100. `MapName` is that numbering, one name per position, so the
    translation is a lookup rather than a guess -- and keying by the scene id
    instead silently draws the desert sky over the snow.

    Returns:
        Empty where `MapName` has not been extracted for this build. The sky is
        then left out and the page says so, rather than a wrong one drawn.
    """
    try:
        names = load_section("MapName", version, paths.SECTIONS_ROOT)
    except SectionNotFound:
        return {}
    if not isinstance(names, list):
        return {}
    return {
        str(one): backgrounds[index]
        for index, one in enumerate(names)
        if index in backgrounds
    }


def _maps_named(
    assets: list[Asset],
    pak: Pak,
    typedefs: Typedefs,
    catalogue: Catalogue,
    tree: Tree,
    wanted: list[str],
    version: str,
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
    arranged = find_scene_arrangement(tree)
    growth = find_actor_growth(tree)
    animation_growth = find_actor_animation_growth(tree)
    creations = find_scene_creations(tree)
    numbers = _numbers(version)
    backgrounds = _by_name(find_map_backgrounds(tree), version)
    found: dict[str, Map] = {}
    for asset in assets:
        name = asset.name
        if not asset.id.endswith(".mbs") or not name.startswith("scene-"):
            continue
        if not name.removeprefix("scene-").isdigit():
            continue
        one = read_map(
            pak.read(asset),
            typedefs,
            art,
            shown,
            platforms,
            arranged,
            growth,
            animation_growth,
            creations,
            backgrounds,
            numbers,
        )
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
