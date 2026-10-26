"""The Stencyl containers: the resource table, maps, behaviours, game attributes.

One pass rather than four because all of them need the same expensive thing --
the format's own type declarations, read out of the bundle by
:mod:`extract.mbs_types` -- and reading them again would cost a walk of a 25 MB
tree apiece. Each section still reports separately, so a failure in one is not a
silence in the others.

The maps take one more walk of that tree, for the two things a map file does not
state: the animation each actor instance is put on, and the terrain picture the
map is drawn on (:mod:`extract.scene_code`). Both are written under keys naming
where they came from.

Failed rather than raised for the same reasons as the scene table: a bundle
handed over without its ``default.pak`` should cost these sections, not the
whole extraction.
"""

from __future__ import annotations

import json
import struct
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

from tree_sitter import Tree

from idleonwikibot.core.extract.behaviours import Behaviour, read_behaviours
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.maps import Map, read_map
from idleonwikibot.core.extract.mbs import read_mbs
from idleonwikibot.core.extract.mbs_resources import Catalogue, Entry, read_catalogue
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.scene_code.animations import (
    find_scene_animations,
    find_scene_platforms,
)
from idleonwikibot.core.extract.scene_code.arrangement import find_scene_arrangement
from idleonwikibot.core.extract.scene_code.backgrounds import find_map_backgrounds
from idleonwikibot.core.extract.scene_code.creations import find_scene_creations
from idleonwikibot.core.extract.scene_code.growth import (
    find_actor_animation_growth,
    find_actor_growth,
)
from idleonwikibot.core.extract.scenes import read_scenes

#: Stencyl's own table of what the numbered assets are called.
RESOURCES_SECTION = "_resources"

#: Every map the game ships, decoded from its own file.
MAPS_SECTION = "_maps"

#: The behaviour scripts and what each can be configured with.
BEHAVIOURS_SECTION = "_behaviours"

#: Every attribute the game declares, with what it starts as.
ATTRIBUTES_SECTION = "_gameattributes"

#: Where the packed containers live, and the four this pass reads.
DATA = "assets/data"
BEHAVIOURS_FILE = f"{DATA}/behaviors.mbs"
RESOURCES_FILE = f"{DATA}/resources.mbs"
SCENE_TABLE = f"{DATA}/scenes.mbs"
GAME_FILE = f"{DATA}/game.mbs"
MAP_PREFIX = "scene-"

#: What the errors this pass turns into a failed section can be.
BROKEN = (ExtractionError, ValueError, KeyError, struct.error)


@dataclass
class _Sources:
    """What every section here needs, gathered once."""

    assets: list[Asset]
    typedefs: Typedefs
    #: ``scene id -> instance id -> animation names``, from the maps' own code.
    shown: dict[int, dict[int, tuple[str, ...]]]
    #: ``scene id -> terrain picture number``, from the same place.
    platforms: dict[int, int]
    #: What each map's ``init`` does to the actors its file placed.
    arranged: dict[int, dict[int, Any]]
    #: What an actor type does to the size of every instance of itself,
    #: and what it does only to instances showing a named picture.
    growth: dict[int, tuple[float, float]]
    animation_growth: dict[int, dict[str, tuple[float, float]]]
    #: Actors a map makes that its file never placed.
    creations: dict[int, Any]
    #: ``map number -> parallax picture number``, keyed by the numbering
    #: the game calls ``CurrentMap`` rather than by the scene's own id.
    backgrounds: dict[int, int]


def mbs_pass(
    source: bytes, tree: Tree, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write the resource table, the map files and the behaviour catalogue.

    Args:
        source: The bundle, for the asset manifest and the type declarations.
        tree: That same bundle, already parsed.
        destination: The version's section directory.
        indent: JSON indentation.
        pak: The packed asset blob. Without it no section here can be read.
    """
    results = [
        SectionResult(
            name=name, owner=owner, module=None, offset=0, status="extracted"
        )
        for name, owner in (
            (RESOURCES_SECTION, "StencylResources"),
            (MAPS_SECTION, "StencylMaps"),
            (BEHAVIOURS_SECTION, "StencylBehaviours"),
            (ATTRIBUTES_SECTION, "StencylGame"),
        )
    ]
    try:
        gathered = _sources(source, tree, pak)
    except BROKEN as error:
        for result in results:
            result.status = "failed"
            result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return results
    _write(results[0], destination, indent, lambda: _resources(gathered, pak))
    _write(results[1], destination, indent, lambda: _maps(gathered, pak, destination))
    _write(results[2], destination, indent, lambda: _behaviours(gathered, pak))
    _write(results[3], destination, indent, lambda: _attributes(gathered, pak))
    return results


def _sources(source: bytes, tree: Tree, pak: Pak | None) -> _Sources:
    """The manifest and the type declarations, or a reason neither is usable.

    Raises:
        ExtractionError: If there is no pak, or it does not match the bundle.
            Checked here rather than per section: a mismatched blob would be
            read at every asset's wrong offset, so every section is lost the
            same way and for the same reason.
    """
    assets = read_manifest(source)
    if pak is None or not pak.matches(assets):
        raise ExtractionError(
            "No packed asset blob matching this bundle, so the resource "
            "table, the map files and the behaviour catalogue could not be read."
        )
    return _Sources(
        assets=assets,
        typedefs=read_typedefs(tree),
        shown=find_scene_animations(tree),
        platforms=find_scene_platforms(tree),
        arranged=find_scene_arrangement(tree),
        growth=find_actor_growth(tree),
        animation_growth=find_actor_animation_growth(tree),
        creations=find_scene_creations(tree),
        backgrounds=find_map_backgrounds(tree),
    )


def _write(
    result: SectionResult,
    destination: Path,
    indent: int,
    build: Any,
) -> None:
    """Run one section's build and record what happened to it."""
    try:
        payload, entries = build()
    except BROKEN as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return
    (destination / f"{result.name}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = entries


def _resources(gathered: _Sources, pak: Pak | None) -> tuple[list[dict[str, Any]], int]:
    """Stencyl's table of what the numbered assets are called.

    Every record is listed, whatever kind it is, so a reader can account for the
    table without knowing its types. ``kind`` is the typecode the table names the
    record's type by and ``type`` is that type's declared name; **match on
    ``type``**, because a typecode is a position in the build's own type list and
    a build that declares a new type ahead of this one renumbers it.

    A sprite's animations carry their **own id**, which is the number in the
    shipped filename. Written rather than inferred from position: the list is
    not always in id order, and a sprite may ship spare art with no animation
    behind it, either of which slides an ordinal onto the wrong picture.
    """
    assert pak is not None
    catalogue = read_catalogue(_read(gathered, pak, RESOURCES_FILE), gathered.typedefs)
    payload = [
        {
            "id": entry.id,
            "kind": entry.code,
            "type": entry.type,
            "name": entry.name,
            **_sprite_of(entry, catalogue),
        }
        for entry in catalogue.entries
    ]
    return payload, len(payload)


def _sprite_of(entry: Entry, catalogue: Catalogue) -> dict[str, Any]:
    """What a record holds beyond a name, for the kinds that hold anything.

    An actor type carries the sprite it draws itself with; a sprite carries its
    animations. Everything else adds nothing, so the great majority of rows stay
    a plain id and name and a diff of this section still reads as a list of
    names.
    """
    actor = catalogue.actor_types.get(entry.id)
    if actor is not None:
        return {"spriteId": actor.sprite_id}
    sprite = catalogue.sprites.get(entry.id)
    if sprite is None or not sprite.animations:
        return {}
    return {
        "defaultAnimation": sprite.default_animation,
        "animations": [
            {
                "id": one.id,
                "name": one.name,
                "frames": one.frames,
                "across": one.across,
                "down": one.down,
                # The sheet's size, which is the shipped picture's own size and
                # so is what makes `id` checkable against the file it names.
                "width": one.width,
                "height": one.height,
                "durations": list(one.durations),
            }
            for one in sprite.animations
        ],
    }


def _maps(
    gathered: _Sources, pak: Pak | None, destination: Path
) -> tuple[dict[str, Any], int]:
    """Every ``scene-<id>.mbs``, with its actors resolved to a sprite.

    A file that will not decode is named in ``problems`` with what stopped it
    rather than left out: a map absent from the list and nothing beside it reads
    as a map the game does not ship.
    """
    assert pak is not None
    art = read_catalogue(_read(gathered, pak, RESOURCES_FILE), gathered.typedefs).art()
    table = read_scenes(_read(gathered, pak, SCENE_TABLE))
    names = {one.id: one.name for one in table}
    backgrounds = _backgrounds_by_name(gathered.backgrounds, destination)
    numbers = _map_numbers(destination)
    decoded: list[dict[str, Any]] = []
    problems: dict[str, str] = {}
    for asset in sorted(_map_files(gathered.assets), key=lambda one: one.id):
        try:
            found = read_map(
                pak.read(asset),
                gathered.typedefs,
                art,
                gathered.shown,
                gathered.platforms,
                gathered.arranged,
                gathered.growth,
                gathered.animation_growth,
                gathered.creations,
                backgrounds,
                numbers,
            )
        except BROKEN as error:
            problems[asset.id] = f"{type(error).__name__}: {error}"
            continue
        decoded.append(_map_payload(found, names.get(found.id, ""), art))
    decoded.sort(key=lambda one: int(one["id"]))
    return {"maps": decoded, "problems": problems}, len(decoded)


def _backgrounds_by_name(backgrounds: dict[int, int], destination: Path) -> dict[str, int]:
    """Re-key the parallax pictures from the game's map number to the map's name.

    The behaviour that hangs them tests ``CurrentMap``, which is a **different
    numbering from the scene id**: `GrasslandaTown` is scene 3 and map 0.
    `MapName` is that numbering, one name per position, and the section pass has
    already written it by the time this runs.

    Returns:
        Empty where `MapName` is not there. The picture is then left off the row
        rather than a wrong one written onto it.
    """
    path = destination / "MapName.json"
    if not path.is_file():
        return {}
    try:
        names = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(names, list):
        return {}
    return {
        str(one): backgrounds[index]
        for index, one in enumerate(names)
        if index in backgrounds
    }


def _map_numbers(destination: Path) -> dict[str, int]:
    """``map name -> the number the game's own code calls it by``.

    `MapName` is that numbering, one name per position, and the section pass has
    written it by the time this runs.
    """
    path = destination / "MapName.json"
    if not path.is_file():
        return {}
    try:
        names = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(names, list):
        return {}
    return {str(one): index for index, one in enumerate(names)}


def _map_files(assets: list[Asset]) -> list[Asset]:
    """The packed ``scene-<id>.mbs`` files, and not the scene table beside them."""
    found = []
    for asset in assets:
        name = PurePosixPath(asset.id).stem
        if (
            asset.id.endswith(".mbs")
            and name.startswith(MAP_PREFIX)
            and name.removeprefix(MAP_PREFIX).isdigit()
        ):
            found.append(asset)
    return found


def _map_payload(
    found: Map, table_name: str, art: dict[int, Any]
) -> dict[str, Any]:
    """One map as JSON.

    ``tableName`` is what ``scenes.mbs`` calls this id. It is written beside the
    map's own name rather than instead of it, because the two agreeing is the
    check that the file decoded as the map it claims to be.
    """
    return {
        "id": found.id,
        "name": found.name,
        "tableName": table_name,
        "width": found.width,
        "height": found.height,
        "tileWidth": found.tile_width,
        "tileHeight": found.tile_height,
        "extendedX": found.extended_x,
        "extendedY": found.extended_y,
        "extendedWidth": found.extended_width,
        "extendedHeight": found.extended_height,
        "gravityX": found.gravity_x,
        "gravityY": found.gravity_y,
        "type": found.type,
        "format": found.format,
        # Named for its source, like `animationFromCode` below: the map file
        # says nothing about the ground, and a key called `platform` would read
        # as though it had.
        "platformFromCode": found.platform,
        # The parallax picture the map hangs on its `StaticBG`, from the
        # same source as the ground and named the same way.
        "backgroundFromCode": found.background,
        # The number the game's own code calls this map by, which is not
        # its scene id: `GrasslandaTown` is scene 3 and map 0.
        "number": found.number,
        "backdrop": (
            None
            if found.backdrop is None
            else {"kind": found.backdrop.kind, "colours": list(found.backdrop.colours)}
        ),
        "layers": [_layer_payload(one) for one in found.layers],
        "actors": [_actor_payload(one) for one in found.actors],
        "regions": [_region_payload(one) for one in found.regions],
        "behaviours": [_behaviour_payload(one) for one in found.behaviours],
        # Actors the map makes as it loads that its file never placed --
        # portals, almost all of them. Absent from `actors` on purpose:
        # nothing in the file states any of it.
        "createdFromCode": [_created_payload(one, art) for one in found.created],
        "unmodelled": dict(found.unmodelled),
    }


def _layer_payload(one: Any) -> dict[str, Any]:
    return {
        "id": one.id,
        "name": one.name,
        "order": one.order,
        "opacity": one.opacity,
        "blendMode": one.blend_mode,
        "visible": one.visible,
        "locked": one.locked,
        "kind": one.kind,
        **({} if one.resource_id is None else {"resourceId": one.resource_id}),
        **({} if one.colour is None else {"colour": one.colour}),
    }


def _actor_payload(one: Any) -> dict[str, Any]:
    return {
        "typeId": one.type_id,
        "instanceId": one.instance_id,
        "name": one.name,
        "x": one.x,
        "y": one.y,
        "layerId": one.layer_id,
        "orderInLayer": one.order_in_layer,
        "angle": one.angle,
        "scaleX": one.scale_x,
        "scaleY": one.scale_y,
        "groupId": one.group_id,
        "customized": one.customized,
        "typeName": one.type_name,
        "spriteId": one.sprite_id,
        "spriteName": one.sprite_name,
        # Named for its source. Every other field on this row is what the map
        # file states; this one is what the map's compiled behaviour does, and a
        # key called `animation` would read as the file having said so.
        "animationFromCode": list(one.animations),
        # What the map's `init` does to it, each named for that source. The
        # file's `x` and `y` above stay what the file says even where the code
        # moves the actor somewhere else: a designer moving something in the
        # editor and the code moving it are different events, and a reader has
        # to be able to tell which happened.
        **_arranged_payload(one),
    }


def _arranged_payload(one: Any) -> dict[str, Any]:
    """What a map's `init` does to one actor, where it does anything.

    Every key is left out rather than written as null where the code says
    nothing, so an actor nothing touches carries no more than the file states
    and a diff of two versions does not report a row of absences as a change.
    """
    arrangement = getattr(one, "arrangement", None)
    payload: dict[str, Any] = {}
    if arrangement is not None:
        if arrangement.x is not None or arrangement.y is not None:
            payload["movedToFromCode"] = [one.placed_x, one.placed_y]
        if arrangement.frame is not None:
            payload["frameFromCode"] = arrangement.frame
        if arrangement.removed:
            payload["removedFromCode"] = arrangement.removed
        if arrangement.removed_maybe:
            payload["maybeRemovedFromCode"] = arrangement.removed_maybe
        if arrangement.to_back:
            payload["orderFromCode"] = "back"
        elif arrangement.to_front:
            payload["orderFromCode"] = "front"
        if arrangement.hue is not None:
            payload["tintedFromCode"] = arrangement.hue
        if arrangement.beside is not None:
            payload["besideFromCode"] = list(arrangement.beside)
    grown = one.grown
    if grown != (one.scale_x, one.scale_y):
        payload["grownFromCode"] = list(grown)
    return payload


def _created_payload(one: Any, art: dict[int, Any]) -> dict[str, Any]:
    """One actor a map makes, named by its type where the table has one."""
    drawn = art.get(one.type_id)
    return {
        "typeId": one.type_id,
        "typeName": "" if drawn is None else drawn.name,
        "x": one.x,
        "y": one.y,
        "settings": list(one.parameters),
        # Named for its source, as the placed actors' animation is: the
        # scene writes the picture into an attribute just before making it.
        "animationFromCode": one.animation,
    }


def _region_payload(one: Any) -> dict[str, Any]:
    return {
        "id": one.id,
        "name": one.name,
        "x": one.x,
        "y": one.y,
        "shape": one.shape,
        "width": one.width,
        "height": one.height,
        "points": [[point[0], point[1]] for point in one.points],
    }


def _behaviour_payload(one: Any) -> dict[str, Any]:
    return {
        "id": one.id,
        "enabled": one.enabled,
        "properties": [
            {"id": held.id, "type": held.type, "value": held.value}
            for held in one.properties
        ],
    }


def _behaviours(gathered: _Sources, pak: Pak | None) -> tuple[list[Any], int]:
    """The behaviour catalogue: every script, its settings and its events."""
    assert pak is not None
    found = read_behaviours(_read(gathered, pak, BEHAVIOURS_FILE), gathered.typedefs)
    return [_snippet_payload(one) for one in found], len(found)


def _snippet_payload(one: Behaviour) -> dict[str, Any]:
    return {
        "id": one.id,
        "name": one.name,
        "classname": one.classname,
        "package": one.package,
        "type": one.type,
        "actorId": one.actor_id,
        "sceneId": one.scene_id,
        "description": one.description,
        "drawOrder": one.draw_order,
        "design": one.design,
        "attachedEvent": one.attached_event,
        "attributes": [
            {
                "id": held.id,
                "fullName": held.full_name,
                "name": held.name,
                "type": held.type,
                "order": held.order,
                "hidden": held.hidden,
                "description": held.description,
                "dropdown": held.dropdown,
                "default": held.default,
            }
            for held in one.attributes
        ],
        "events": [
            {
                "id": held.id,
                "name": held.name,
                "displayName": held.display_name,
                "order": held.order,
                "enabled": held.enabled,
                "repeats": held.repeats,
            }
            for held in one.events
        ],
        "blocks": [
            {"id": held.id, "blockId": held.block_id, "type": held.type}
            for held in one.blocks
        ],
    }


def _attributes(gathered: _Sources, pak: Pak | None) -> tuple[list[Any], int]:
    """Every attribute the engine declares, with what it starts as.

    **A starting value is not an extent.** The game grows these while it runs --
    ``MonsterRespawnTime`` starts 12 long and the bundle indexes slot 468 of it
    -- so reading one as how long a container is would cut the rest off. The
    field is called ``startingLength`` for that reason and for no other.
    """
    assert pak is not None
    game = read_mbs(_read(gathered, pak, GAME_FILE), gathered.typedefs).root
    if not isinstance(game, dict):
        raise ExtractionError("The game file's root is not a record.")
    payload = [
        {
            "key": one["key"],
            "starts": one["value"],
            **(
                {"startingLength": len(one["value"])}
                if isinstance(one["value"], list)
                else {}
            ),
        }
        for one in game["gameAttributes"] or []
        if isinstance(one, dict)
    ]
    return payload, len(payload)


def _read(gathered: _Sources, pak: Pak, path: str) -> bytes:
    """One packed file's bytes.

    Raises:
        ExtractionError: If the manifest does not list it.
    """
    for asset in gathered.assets:
        if asset.id == path:
            return pak.read(asset)
    raise ExtractionError(f"The asset manifest does not list {path}.")
