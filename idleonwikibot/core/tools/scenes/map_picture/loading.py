"""The named maps of one capture, with everything drawing them needs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tree_sitter import Tree

from idleonwikibot import paths
from idleonwikibot.core.export.images import Source, from_pak
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.facts import remembering
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import Asset
from idleonwikibot.core.extract.maps import Map, read_map
from idleonwikibot.core.extract.mbs_resources import Catalogue
from idleonwikibot.core.extract.mbs_types import Typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.runner import load_section
from idleonwikibot.core.extract.scene_code.animations import (
    find_scene_animations,
    find_scene_platforms,
)
from idleonwikibot.core.extract.scene_code.arrangement import find_scene_arrangement
from idleonwikibot.core.extract.scene_code.backgrounds import find_map_backgrounds
from idleonwikibot.core.extract.scene_code.creations import find_scene_creations
from idleonwikibot.core.extract.scene_code.events import Event, find_event
from idleonwikibot.core.extract.scene_code.growth import (
    find_actor_animation_growth,
    find_actor_growth,
)
from idleonwikibot.core.extract.scene_code.portals import find_portal_pictures
from idleonwikibot.core.extract.scene_code.questions import EVENT
from idleonwikibot.core.save.state import load_save
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.bundle_reading import catalogue_of, layout, types_of
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn, Reader
from idleonwikibot.core.tools.scenes.map_picture.render import render
from idleonwikibot.repos._core.version import Version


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
    assets = layout(source)
    pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    tree = parse(source)
    typedefs = types_of(source)
    catalogue = catalogue_of(source, _packed(assets, pak, "resources.mbs"))
    # Each reader walks the whole bundle, and several ask it the same questions.
    with remembering():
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
