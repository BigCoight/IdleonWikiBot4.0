"""The two Stencyl containers nothing read before: the maps and the behaviours.

One pass rather than two because both need the same expensive thing -- the
format's own type declarations, read out of the bundle by
:mod:`extract.mbs_types` -- and reading them twice would cost a walk of a 25 MB
tree for nothing. Each section still reports separately, so a failure in one is
not a silence in the other.

Failed rather than raised for the same reasons as the resource and scene tables:
a bundle handed over without its ``default.pak`` should cost the maps and the
behaviour catalogue, not the whole extraction.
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
from idleonwikibot.core.extract.mbs_resources import read_catalogue
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.scenes import read_scenes

#: Every map the game ships, decoded from its own file.
MAPS_SECTION = "_maps"

#: The behaviour scripts and what each can be configured with.
BEHAVIOURS_SECTION = "_behaviours"

#: Where the packed containers live, and the two this pass reads.
DATA = "assets/data"
BEHAVIOURS_FILE = f"{DATA}/behaviors.mbs"
RESOURCES_FILE = f"{DATA}/resources.mbs"
SCENE_TABLE = f"{DATA}/scenes.mbs"
MAP_PREFIX = "scene-"

#: What the errors this pass turns into a failed section can be.
BROKEN = (ExtractionError, ValueError, KeyError, struct.error)


@dataclass
class _Sources:
    """What both sections need, gathered once."""

    assets: list[Asset]
    typedefs: Typedefs


def mbs_pass(
    source: bytes, tree: Tree, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write the map files and the behaviour catalogue.

    Args:
        source: The bundle, for the asset manifest and the type declarations.
        tree: That same bundle, already parsed.
        destination: The version's section directory.
        indent: JSON indentation.
        pak: The packed asset blob. Without it neither section can be read.
    """
    results = [
        SectionResult(
            name=name, owner=owner, module=None, offset=0, status="extracted"
        )
        for name, owner in (
            (MAPS_SECTION, "StencylMaps"),
            (BEHAVIOURS_SECTION, "StencylBehaviours"),
        )
    ]
    try:
        gathered = _sources(source, tree, pak)
    except BROKEN as error:
        for result in results:
            result.status = "failed"
            result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return results
    _write(results[0], destination, indent, lambda: _maps(gathered, pak))
    _write(results[1], destination, indent, lambda: _behaviours(gathered, pak))
    return results


def _sources(source: bytes, tree: Tree, pak: Pak | None) -> _Sources:
    """The manifest and the type declarations, or a reason neither is usable.

    Raises:
        ExtractionError: If there is no pak, or it does not match the bundle.
            Checked here rather than per section: a mismatched blob would be
            read at every asset's wrong offset, so both sections are lost the
            same way and for the same reason.
    """
    assets = read_manifest(source)
    if pak is None or not pak.matches(assets):
        raise ExtractionError(
            "No packed asset blob matching this bundle, so the map files and "
            "the behaviour catalogue could not be read."
        )
    return _Sources(assets=assets, typedefs=read_typedefs(tree))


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


def _maps(gathered: _Sources, pak: Pak | None) -> tuple[dict[str, Any], int]:
    """Every ``scene-<id>.mbs``, with its actors resolved to a sprite.

    A file that will not decode is named in ``problems`` with what stopped it
    rather than left out: a map absent from the list and nothing beside it reads
    as a map the game does not ship.
    """
    assert pak is not None
    art = read_catalogue(_read(gathered, pak, RESOURCES_FILE), gathered.typedefs).art()
    table = read_scenes(_read(gathered, pak, SCENE_TABLE))
    names = {one.id: one.name for one in table}
    decoded: list[dict[str, Any]] = []
    problems: dict[str, str] = {}
    for asset in sorted(_map_files(gathered.assets), key=lambda one: one.id):
        try:
            found = read_map(pak.read(asset), gathered.typedefs, art)
        except BROKEN as error:
            problems[asset.id] = f"{type(error).__name__}: {error}"
            continue
        decoded.append(_map_payload(found, names.get(found.id, "")))
    decoded.sort(key=lambda one: int(one["id"]))
    return {"maps": decoded, "problems": problems}, len(decoded)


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


def _map_payload(found: Map, table_name: str) -> dict[str, Any]:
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
        "backdrop": (
            None
            if found.backdrop is None
            else {"kind": found.backdrop.kind, "colours": list(found.backdrop.colours)}
        ),
        "layers": [_layer_payload(one) for one in found.layers],
        "actors": [_actor_payload(one) for one in found.actors],
        "regions": [_region_payload(one) for one in found.regions],
        "behaviours": [_behaviour_payload(one) for one in found.behaviours],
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


def _read(gathered: _Sources, pak: Pak, path: str) -> bytes:
    """One packed file's bytes.

    Raises:
        ExtractionError: If the manifest does not list it.
    """
    for asset in gathered.assets:
        if asset.id == path:
            return pak.read(asset)
    raise ExtractionError(f"The asset manifest does not list {path}.")
