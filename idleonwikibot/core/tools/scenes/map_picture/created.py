"""The actors a map makes as it loads, portals facing the way their map asks."""

from __future__ import annotations

from PIL import Image

from idleonwikibot.core.export.images import Source
from idleonwikibot.core.extract.maps import Map
from idleonwikibot.core.extract.mbs_resources import Animation, Catalogue, Sprite
from idleonwikibot.core.extract.scene_code.creations import Creation
from idleonwikibot.core.extract.scene_code.portals import PORTAL_TYPE
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn, _picture

#: A portal faces whichever way the map that made it asked for. Its
#: behaviour reads its own settings out of the list the scene pushes --
#: ``_FlipPortal = dummyActor[1]`` -- and then
#: ``1 == this._FlipPortal && this.actor.growTo(-1, 1, .01)``. **22 of the
#: 40 portals a map states outright are flipped**, so drawing them all one
#: way faces half of them into the wall.


FLIP_SLOT = 1


def _portal_picture(
    one: Creation, found: Map, portals: dict[tuple[int, int], str] | None
) -> str:
    """What colour a portal is, which is neither the map's word nor its type's.

    Its behaviour picks from the two things known about every portal: which map
    it stands on and which of that map's portals it is. `GrasslandaTown` is map
    0, and its portal 0 is orange where its others are green -- so drawing them
    all as the sprite's default paints one of them the wrong colour.
    """
    if one.type_id != PORTAL_TYPE or not portals or found.number is None:
        return ""
    if not one.parameters:
        return ""
    return portals.get((found.number, int(one.parameters[0])), "")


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
    animation = _created_animation(one, sprite, drawn, found, portals)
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
    grow_x, grow_y = _created_growth(one, growth)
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


def _created_animation(
    one: Creation,
    sprite: Sprite,
    drawn: Drawn,
    found: Map,
    portals: dict[tuple[int, int], str] | None,
) -> Animation | None:
    """What the scene named for a made actor, and its sprite's default only where the
    scene named nothing.

    `GrasslandaTown` writes "Smile" into the attribute and then makes a `Scenery3`;
    drawing that one as its default put a campfire on a map that has none.
    """
    animation = None
    named = one.animation or _portal_picture(one, found, portals)
    if named:
        animation = next((x for x in sprite.animations if x.name == named), None)
    if animation is None:
        animation = sprite.animation(sprite.default_animation)
        drawn.made_on_default += 1
    return animation


def _created_growth(one: Creation, growth: dict[int, tuple[float, float]] | None) -> tuple[float, float]:
    """A made actor's type's own growth, its x factor turned where a portal is flipped."""
    grow_x, grow_y = (growth or {}).get(one.type_id, (1.0, 1.0))
    if (
        one.type_id == PORTAL_TYPE
        and len(one.parameters) > FLIP_SLOT
        and one.parameters[FLIP_SLOT] == 1
    ):
        grow_x = -grow_x
    return grow_x, grow_y
