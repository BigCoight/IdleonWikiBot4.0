"""What stands behind the actors: the ground the map's code names, the parallax sky and its camera, and the layers' background pictures."""

from __future__ import annotations

import math
from pathlib import PurePosixPath

from PIL import Image

from idleonwikibot.core.export.images import Source
from idleonwikibot.core.extract.maps import Actor
from idleonwikibot.core.extract.scene_code.questions import EVENT
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn, Reader, _picture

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


#: The other hanger, and what it hangs. `StaticBG`'s own sprite is two
#: pixels square; the sky, the far hills and the trees behind the ground are
#: all in this one picture, and the map file mentions none of it.
SKY = "assets/data/{number}bg.png"


SKY_ACTOR = "StaticBG"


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
