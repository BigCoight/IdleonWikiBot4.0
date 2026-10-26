"""One placed actor onto the canvas: the animation chosen for it, where its frame sits and which way it faces."""

from __future__ import annotations

from PIL import Image

from idleonwikibot.core.export.images import Source
from idleonwikibot.core.extract.maps import Actor
from idleonwikibot.core.extract.mbs_resources import Animation, Catalogue, Sprite
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.tools.scenes.map_picture.backdrops import (
    _paste_sky,
    _paste_terrain,
)
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn, Reader, _picture
from idleonwikibot.core.tools.scenes.map_picture.gates import _gated_away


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
    canvas.alpha_composite(
        _shaped(frame, actor),
        _corner(actor, animation, _anchor(sprite, read), frame.width, frame.height),
    )
    drawn.actors += 1
    drawn.drawn_as[actor.name] = animation.name
    if actor.arrangement is not None and actor.arrangement.touched:
        drawn.arranged[actor.name] = _describe(actor)


def _shaped(frame: Image.Image, actor: Actor) -> Image.Image:
    """``frame`` grown, flipped, turned and recoloured as the map places ``actor``.

    The growth is measured about the frame's size before it, which :func:`_corner` is given.
    """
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
    return frame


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
