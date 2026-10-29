"""The ``_maps`` section: every map file the game ships, decoded, as the extractor writes it.

Each key the extractor writes is declared, so a key a later build adds refuses the section rather than
going unread. What a map, layer, actor or region cannot be without is required; the rest has a default,
as an absent key always read. `MapLayoutRepo` turns a map into its layout; `NpcRepo` reads which NPC an
actor stands for.
"""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model


class MapFileLayer(Model):
    """A map's layer: tiles, or a picture where ``resource_id`` names one."""

    id: int
    name: str
    order: int
    opacity: int = 100
    blend_mode: str = ""
    visible: bool = True
    kind: str = ""
    locked: bool = False
    colour: int | None = None
    resource_id: int | None = None


class MapFileActor(Model):
    """A thing placed on a map; the ``…FromCode`` fields are what the map's own behaviour does to it."""

    instance_id: int
    name: str
    type_id: int
    type_name: str = ""
    sprite_id: int | None = None
    sprite_name: str = ""
    group_id: int = 0
    layer_id: int
    order_in_layer: int
    x: int
    y: int
    angle: float = 0.0
    scale_x: float = 1.0
    scale_y: float = 1.0
    customized: bool = False
    animation_from_code: list[str] = []
    moved_to_from_code: list[float] = []
    grown_from_code: list[float] = []
    beside_from_code: list[int] = []
    frame_from_code: int | None = None
    order_from_code: str = ""
    removed_from_code: str = ""
    maybe_removed_from_code: str = ""
    tinted_from_code: float | None = None


class MapFileRegion(Model):
    """A named area of a map; ``points`` are its corners."""

    id: int
    name: str
    x: int = 0
    y: int = 0
    width: int = 0
    height: int = 0
    shape: str = ""
    points: list[Json] = []


class MapFileBehaviour(Model):
    """A behaviour attached to the map, with its settings as the file holds them."""

    id: int
    enabled: bool = True
    properties: list[dict[str, Json]] = []


class MapFileCreated(Model):
    """A thing the map's behaviour makes as the map loads."""

    type_id: int
    type_name: str = ""
    x: float = 0.0
    y: float = 0.0
    animation_from_code: str = ""
    settings: list[float] = []


class MapFile(Model):
    """One map file."""

    id: int
    name: str
    width: int
    height: int
    table_name: str = ""
    type: str = ""
    format: str = ""
    number: int | None = None
    tile_width: int = 0
    tile_height: int = 0
    extended_x: int = 0
    extended_y: int = 0
    extended_width: int = 0
    extended_height: int = 0
    gravity_x: float = 0.0
    gravity_y: float = 0.0
    platform_from_code: int | None = None
    background_from_code: int | None = None
    backdrop: dict[str, Json] = {}
    layers: list[MapFileLayer] = []
    actors: list[MapFileActor] = []
    regions: list[MapFileRegion] = []
    behaviours: list[MapFileBehaviour] = []
    created_from_code: list[MapFileCreated] = []
    #: What the decoder read and no field above names, kept as it reads.
    unmodelled: dict[str, Json] = {}


class MapFiles(Model):
    """The section: the maps that decoded, and the reason each file that did not."""

    maps: list[MapFile] = []
    problems: dict[str, str] = {}
