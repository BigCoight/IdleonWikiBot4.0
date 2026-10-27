"""One map's own scene file: what stands on it, and where.

``scenes.mbs`` says which map ``scene-3.mbs`` is (:mod:`extract.scenes`); this
reads the map itself. Every field below is a field the engine declares, read at
the address it declares -- see :mod:`extract.mbs_types` -- so nothing here is a
stride anybody measured off the bytes.

**Two names in an actor record mean the opposite of what they look like.** ``id``
is the *actor type*, the same number ``resources.mbs`` gives a name and a sprite
to; ``aid`` is the instance's own number within the scene, and it is the number
in the instance's name -- ``Scenery 7`` is instance 7 of type 53. Reading them
the other way round produces a scene full of actor types that do not exist and
positions that all look plausible.

**The file does not say how the map looks.** An actor instance carries a
position, a scale, an angle, a layer and an order within that layer, and nothing
about its appearance beyond which actor type it is; and nothing anywhere in the
file names the ground it all stands on. The map's own compiled behaviour says
both -- :mod:`extract.scene_code` reads it -- and that is a **different
source**, so it arrives on :attr:`Actor.animations` and :attr:`Map.platform` and
never on a field that reads as something the map file states.

The engine allows joints, terrain and terrain regions in a scene and this build
uses none of them. They are counted rather than dropped, so a build that starts
using one is a number that changed rather than a silence.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.extract.mbs import TYPE_KEY, MbsError, read_mbs
from idleonwikibot.core.extract.mbs_resources import Art
from idleonwikibot.core.extract.mbs_types import Typedefs
from idleonwikibot.core.extract.scene_code.arrangement import Arrangement
from idleonwikibot.core.extract.scene_code.creations import Creation

#: The root type of a ``scene-<id>.mbs``.
SCENE = "MbsScene"

#: The two entries in a scene's layer list that are not layers: they carry no
#: id, name or order, only the colour behind everything else.
BACKDROPS = ("MbsColorBackground", "MbsGradientBackground")

#: Lists the format allows in a scene that this does not model. Counted, so a
#: build that starts using one shows up as a number rather than as nothing.
UNMODELLED = ("joints", "terrain", "terrainRegions", "atlasMembers")


@dataclass(frozen=True, slots=True)
class Actor:
    """One actor placed on a map."""

    #: The actor type. ``resources.mbs`` names it and gives it its sprite.
    type_id: int
    #: The instance's own number within this scene, and the number in its name.
    instance_id: int
    #: ``Scenery 7`` -- the actor type's name and the instance number.
    name: str
    x: int
    y: int
    #: Which layer it is on, matching :attr:`Layer.id`. The field is called
    #: ``z`` in the file and is a layer id, not a depth.
    layer_id: int
    order_in_layer: int
    angle: float
    scale_x: float
    scale_y: float
    group_id: int
    #: Whether the editor gave this instance settings of its own.
    customized: bool
    #: The actor type's name, empty where the resource table has no such type.
    type_name: str = ""
    #: The sprite the actor type draws itself with. ``None`` where the type is
    #: not in the resource table, which is said rather than filled in.
    sprite_id: int | None = None
    sprite_name: str = ""
    #: Which of that sprite's animations the map's own **code** puts on this
    #: instance -- not something the map file states. Empty where nothing names
    #: one; more than one where the call that names it is conditional, and both
    #: are kept because the game chooses between them while it runs.
    animations: tuple[str, ...] = ()
    #: What the map's own ``init`` does to this instance as the map loads: moves
    #: it, resizes it, stops it on a frame, takes it out of the picture, changes
    #: where it sits in the draw order. ``None`` where nothing reaches it. The
    #: same **different source** as :attr:`animations`, kept apart from the
    #: file's own fields for the same reason -- the file's ``x`` stays what the
    #: file says even where the code moves the actor somewhere else.
    arrangement: Arrangement | None = None
    #: What every actor of this **type** does to its own size, from the type's
    #: own behaviour rather than from this map. The NPCs double themselves, so
    #: a picture that leaves this out draws all 121 of them at half size.
    type_growth: tuple[float, float] = (1.0, 1.0)

    @property
    def resolved(self) -> bool:
        return self.sprite_id is not None

    @property
    def settled(self) -> bool:
        """Whether exactly one animation is named for this instance."""
        return len(self.animations) == 1

    @property
    def placed_x(self) -> float:
        """Where the actor is once its map's ``init`` has run.

        The file's position is a starting value, and 173 actors have it
        overwritten before a player ever sees the map.
        """
        if self.arrangement is not None and self.arrangement.x is not None:
            return self.arrangement.x
        return float(self.x)

    @property
    def placed_y(self) -> float:
        """As :attr:`placed_x`, for the 256 the code moves vertically."""
        if self.arrangement is not None and self.arrangement.y is not None:
            return self.arrangement.y
        return float(self.y)

    @property
    def grown(self) -> tuple[float, float]:
        """The size the actor ends up, from whichever source last set it.

        **``growTo`` sets a scale, it does not multiply one**, so these are not
        combined: the last call wins. An actor's own type resizes it as it is
        created and the map's ``init`` runs afterwards, so where both speak --
        two actors in the game -- the map is what a player sees. Multiplying
        them would draw those two at four times their size.

        A negative result is a flip rather than a negative size; whoever draws
        it has to mirror the frame and use the size.
        """
        one = self.arrangement
        if one is not None and (one.grow_x, one.grow_y) != (1.0, 1.0):
            return one.grow_x, one.grow_y
        if self.type_growth != (1.0, 1.0):
            return self.type_growth
        return self.scale_x, self.scale_y

    @property
    def grown_x(self) -> float:
        """The width factor of :attr:`grown`."""
        return self.grown[0]

    @property
    def grown_y(self) -> float:
        """The height factor of :attr:`grown`."""
        return self.grown[1]

    @property
    def visible(self) -> bool:
        """Whether a player arriving on this map sees this actor at all.

        54 actors are hidden or recycled by their map's ``init``. Drawing them
        puts furniture in a picture that the game does not show.
        """
        return self.arrangement is None or self.arrangement.drawn


@dataclass(frozen=True, slots=True)
class Layer:
    """One drawing layer of a map.

    :attr:`order` is what settles depth between layers, and it counts down: the
    layer drawn in front has the lowest number. :attr:`id` is what an actor's
    ``layer_id`` names and says nothing about depth.
    """

    id: int
    name: str
    order: int
    opacity: int
    blend_mode: str
    visible: bool
    locked: bool
    #: ``MbsInteractiveLayer`` or ``MbsImageBackground``.
    kind: str
    #: The background resource an image layer draws, where it is one.
    resource_id: int | None = None
    #: The colour the editor tints this layer with, where it has one. Editor
    #: furniture rather than anything the game draws.
    colour: int | None = None


@dataclass(frozen=True, slots=True)
class Backdrop:
    """What is behind every layer: one colour, or two for a gradient."""

    kind: str
    colours: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class Region:
    """One region: a named polygon the game can test against.

    The points are relative to :attr:`x` and :attr:`y`, which is how the file
    stores them -- every region's first point is the origin.
    """

    id: int
    name: str
    x: int
    y: int
    shape: str
    width: int
    height: int
    points: tuple[tuple[float, float], ...]


@dataclass(frozen=True, slots=True)
class Attribute:
    """One value a behaviour was configured with on this map."""

    id: int
    type: str
    value: Any


@dataclass(frozen=True, slots=True)
class Behaviour:
    """One behaviour attached to a map, and what it was configured with.

    :attr:`id` names a definition in ``behaviors.mbs``; the attribute ids inside
    it are that definition's own numbering, which is the only thing that gives
    them names.
    """

    id: int
    enabled: bool
    properties: tuple[Attribute, ...]


@dataclass(frozen=True, slots=True)
class Map:
    """One map, as its own file records it."""

    id: int
    name: str
    width: int
    height: int
    tile_width: int
    tile_height: int
    #: The area the camera may reach beyond the map proper.
    extended_x: int
    extended_y: int
    extended_width: int
    extended_height: int
    gravity_x: float
    gravity_y: float
    #: The editor's own labels -- ``standard`` and a format number such as
    #: ``4.0.1``. Kept because they are what would change first if the layout
    #: this reader assumes ever moved.
    type: str
    format: str
    backdrop: Backdrop | None
    #: The number of the terrain picture the map's own **code** draws it on --
    #: ``13`` is ``Plat13.png``. Not something the map file states, and ``None``
    #: where the code names none or names two.
    platform: int | None
    layers: tuple[Layer, ...]
    actors: tuple[Actor, ...]
    regions: tuple[Region, ...]
    behaviours: tuple[Behaviour, ...]
    #: ``joints`` and the other lists this does not model, with how many the
    #: file held. Every one is empty on the builds measured.
    unmodelled: tuple[tuple[str, int], ...]
    #: Actors the map's own ``init`` makes that its file never placed, at the
    #: position it states for each. Portals are almost all of these -- 2 are
    #: placed across every map file and 303 are created -- so without them a
    #: picture of a map has no way out of it. A **different source** again, and
    #: kept in its own field for the same reason as the rest.
    #: The number of the parallax picture the map's own **code** hangs on
    #: its `StaticBG` -- ``9`` is ``9bg.png``. The sky, the far mountains and
    #: the trees behind the ground are all in it, and nothing in the map file
    #: mentions any of it. ``None`` where no group names this map.
    background: int | None = None
    created: tuple[Creation, ...] = ()
    #: The number the game's own code calls this map by, which is **not**
    #: :attr:`id`: `GrasslandaTown` is scene 3 and map 0. `MapName` is that
    #: numbering, and the behaviours that decide a sky or a portal's colour
    #: test it rather than the scene id.
    number: int | None = None

    @property
    def resolved(self) -> int:
        """How many actors reach a sprite through the resource table."""
        return sum(1 for actor in self.actors if actor.resolved)

    @property
    def settled(self) -> int:
        """How many actors have exactly one animation named by the map's code."""
        return sum(1 for actor in self.actors if actor.settled)


def read_map(
    blob: bytes,
    typedefs: Typedefs,
    art: dict[int, Art],
    shown: dict[int, dict[int, tuple[str, ...]]] | None = None,
    platforms: dict[int, int] | None = None,
    arranged: dict[int, dict[int, Arrangement]] | None = None,
    growth: dict[int, tuple[float, float]] | None = None,
    animation_growth: dict[int, dict[str, tuple[float, float]]] | None = None,
    creations: dict[int, tuple[Creation, ...]] | None = None,
    backgrounds: dict[str, int] | None = None,
    numbers: dict[str, int] | None = None,
) -> Map:
    """Decode one ``scene-<id>.mbs``.

    Args:
        blob: The file's bytes, gzipped as the game packs it or already plain.
        typedefs: The types this build declares.
        art: What each actor type draws itself with, from
            :meth:`extract.mbs_resources.Catalogue.art`. An actor type absent
            from it gives an actor with no sprite, said rather than guessed.
        shown: ``scene id -> instance id -> animation names``, from the maps'
            own compiled behaviour (:mod:`extract.scene_code`). Keyed by
            scene rather than handed this map's share, because which scene this
            is only becomes known once the file has been read. Omit it and every
            actor comes back with no animation, which is what the file alone
            says.
        platforms: ``scene id -> terrain picture number``, from the same place
            and keyed the same way.
        arranged: ``scene id -> instance id -> what that map's ``init`` does to
            it``, from the same place and keyed the same way. Omit it and every
            actor comes back where the file puts it, at the file's size, drawn
            -- which is what the file alone says and is not what a player sees.

    Raises:
        MbsError: If the file is not a scene, or cannot be read.
    """
    root = read_mbs(blob, typedefs).root
    if not isinstance(root, dict) or root.get(TYPE_KEY) != SCENE:
        raise MbsError(f"This file's root is not a {SCENE}, so it is not a map.")
    return Map(
        id=root["id"],
        name=root["name"],
        width=root["width"],
        height=root["height"],
        tile_width=root["tileWidth"],
        tile_height=root["tileHeight"],
        extended_x=root["extendedX"],
        extended_y=root["extendedY"],
        extended_width=root["extendedWidth"],
        extended_height=root["extendedHeight"],
        gravity_x=root["gravityX"],
        gravity_y=root["gravityY"],
        type=root["type"],
        format=root["format"],
        backdrop=_backdrop(root["layers"] or []),
        platform=(platforms or {}).get(root["id"]),
        background=(backgrounds or {}).get(root["name"]),
        number=(numbers or {}).get(root["name"]),
        layers=tuple(_layer(one) for one in root["layers"] or [] if _is_layer(one)),
        actors=tuple(
            _actor(
                one,
                art,
                (shown or {}).get(root["id"], {}),
                (arranged or {}).get(root["id"], {}),
                growth or {},
                animation_growth or {},
            )
            for one in root["actorInstances"] or []
        ),
        created=(creations or {}).get(root["id"], ()),
        regions=tuple(_region(one) for one in root["regions"] or []),
        behaviours=tuple(_behaviour(one) for one in root["snippets"] or []),
        unmodelled=tuple((name, len(root[name] or [])) for name in UNMODELLED),
    )


def _is_layer(one: dict[str, Any]) -> bool:
    return one[TYPE_KEY] not in BACKDROPS


def _backdrop(layers: list[dict[str, Any]]) -> Backdrop | None:
    """The colour behind everything, where the map has one."""
    for one in layers:
        if one[TYPE_KEY] == "MbsColorBackground":
            return Backdrop(kind=one[TYPE_KEY], colours=(one["color"],))
        if one[TYPE_KEY] == "MbsGradientBackground":
            return Backdrop(kind=one[TYPE_KEY], colours=(one["color1"], one["color2"]))
    return None


def _layer(one: dict[str, Any]) -> Layer:
    return Layer(
        id=one["id"],
        name=one["name"],
        order=one["order"],
        opacity=one["opacity"],
        blend_mode=one["blendmode"],
        visible=one["visible"],
        locked=one["locked"],
        kind=one[TYPE_KEY],
        resource_id=one.get("resourceID"),
        colour=one.get("color"),
    )


def _actor(
    one: dict[str, Any],
    art: dict[int, Art],
    shown: dict[int, tuple[str, ...]],
    arranged: dict[int, Arrangement],
    growth: dict[int, tuple[float, float]],
    animation_growth: dict[int, dict[str, tuple[float, float]]],
) -> Actor:
    drawn = art.get(one["id"])
    return Actor(
        type_id=one["id"],
        instance_id=one["aid"],
        name=one["name"],
        x=one["x"],
        y=one["y"],
        layer_id=one["z"],
        order_in_layer=one["orderInLayer"],
        angle=one["angle"],
        scale_x=one["scaleX"],
        scale_y=one["scaleY"],
        group_id=one["groupID"],
        customized=one["customized"],
        type_name="" if drawn is None else drawn.name,
        sprite_id=None if drawn is None else drawn.sprite_id,
        sprite_name="" if drawn is None else drawn.sprite_name,
        animations=shown.get(one["aid"], ()),
        arrangement=arranged.get(one["aid"]),
        type_growth=_type_growth(one, shown, growth, animation_growth),
    )


def _type_growth(
    one: dict[str, Any],
    shown: dict[int, tuple[str, ...]],
    growth: dict[int, tuple[float, float]],
    animation_growth: dict[int, dict[str, tuple[float, float]]],
) -> tuple[float, float]:
    """What this actor's own type does to its size.

    Some types resize every instance of themselves and some only the instances
    showing a named picture -- `Scenery3` doubles a `Event_cardo` and leaves a
    `filler` alone -- so the animation the map's code names for this instance
    decides it. The per-animation answer wins where there is one, being the more
    specific of the two.
    """
    per = animation_growth.get(one["id"], {})
    for name in shown.get(one["aid"], ()):
        if name in per:
            return per[name]
    return growth.get(one["id"], (1.0, 1.0))


def _region(one: dict[str, Any]) -> Region:
    shape = one["shape"] or {}
    points = shape.get("points") or []
    return Region(
        id=one["id"],
        name=one["name"],
        x=one["x"],
        y=one["y"],
        shape=shape.get(TYPE_KEY, ""),
        width=shape.get("width", 0),
        height=shape.get("height", 0),
        points=tuple((point["x"], point["y"]) for point in points),
    )


def _behaviour(one: dict[str, Any]) -> Behaviour:
    return Behaviour(
        id=one["id"],
        enabled=one["enabled"],
        properties=tuple(
            Attribute(id=held["id"], type=held["type"], value=held["value"])
            for held in one["properties"] or []
        ),
    )
