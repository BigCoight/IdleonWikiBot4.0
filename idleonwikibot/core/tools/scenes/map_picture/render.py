"""One map drawn whole: layers back to front, actors on them, regions and labels over the top."""

from __future__ import annotations

from PIL import Image, ImageDraw

from idleonwikibot.core.export.images import Source
from idleonwikibot.core.extract.maps import Actor, Map
from idleonwikibot.core.extract.mbs_resources import Catalogue
from idleonwikibot.core.tools.scenes.map_picture.backdrops import _paste_background
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn, Reader
from idleonwikibot.core.tools.scenes.map_picture.created import _paste_created
from idleonwikibot.core.tools.scenes.map_picture.paste import _paste_actor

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
    _paste_layers(canvas, found, catalogue, read, drawn, player, leave_out, frame_of, only)
    for one in found.created if only is None else ():
        _paste_created(canvas, one, catalogue, read, drawn, growth, found, portals)
    if plain:
        return drawn
    _outline_regions(canvas, found, drawn)
    _label_actors(canvas, found)
    drawn.picture = _bannered(canvas)
    return drawn


def _paste_layers(
    canvas: Image.Image,
    found: Map,
    catalogue: Catalogue,
    read: Source,
    drawn: Drawn,
    player: Reader | None,
    leave_out: frozenset[str],
    frame_of: dict[str, int] | None,
    only: frozenset[str] | None,
) -> None:
    """Each layer back to front: its background picture, then its actors in file order."""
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
