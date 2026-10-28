"""The map files and the behaviour catalogue, against a real capture.

A real capture is genuinely the subject here. The declarations these are read
with come out of the same bundle, so a hand-built fixture would only ever prove
that this code agrees with itself; what is worth pinning is that **the game's
own two statements about a map agree** -- the scene table's name for an id, and
the name inside the file with that id -- and that every actor on every map
reaches a sprite.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath

import pytest

from idleonwikibot.core.extract.behaviours import Behaviour, read_behaviours
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.maps import Map, read_map
from idleonwikibot.core.extract.mbs_resources import Catalogue, read_catalogue
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.scene_code.animations import (
    find_scene_animations,
    find_scene_platforms,
)
from idleonwikibot.core.extract.scenes import read_scenes
from idleonwikibot.core.store.archive import Archive

#: Builds the bonus index (every repository) over a cut: about 30 seconds once per worker.
pytestmark = pytest.mark.bonus_index


@dataclass(frozen=True)
class Capture:
    """One archived build, decoded far enough to ask questions of."""

    label: str
    assets: list[Asset]
    typedefs: Typedefs
    catalogue: Catalogue
    maps: list[Map]
    behaviours: list[Behaviour]
    #: What ``scenes.mbs`` calls each id, which is the other statement.
    table: dict[int, str]


@pytest.fixture(scope="module")
def capture() -> Capture:
    """The newest archived capture that still has its pak.

    No test names a build. A capture is chosen from what the archive holds, so
    losing or relabelling one costs this file its subject and not its meaning.
    """
    archive = Archive()
    for entry in reversed(archive.entries()):
        path = archive.pak_path(entry.sha256)
        if not path.is_file():
            continue
        source = archive.read_bundle(entry.sha256)
        assets = read_manifest(source)
        pak = Pak(data=path.read_bytes(), origin=entry.label)
        if not pak.matches(assets):
            continue
        tree = parse(source)
        typedefs = read_typedefs(tree)
        catalogue = read_catalogue(_read(assets, pak, "resources.mbs"), typedefs)
        art = catalogue.art()
        shown = find_scene_animations(tree)
        platforms = find_scene_platforms(tree)
        return Capture(
            label=entry.label,
            assets=assets,
            typedefs=typedefs,
            catalogue=catalogue,
            maps=[
                read_map(pak.read(one), typedefs, art, shown, platforms)
                for one in _map_files(assets)
            ],
            behaviours=read_behaviours(
                _read(assets, pak, "behaviors.mbs"), typedefs
            ),
            table={
                one.id: one.name
                for one in read_scenes(_read(assets, pak, "scenes.mbs"))
            },
        )
    pytest.skip("no archived capture has a pak to read the containers out of")


def _map_files(assets: list[Asset]) -> list[Asset]:
    found = []
    for asset in assets:
        stem = PurePosixPath(asset.id).stem
        if (
            asset.id.endswith(".mbs")
            and stem.startswith("scene-")
            and stem.removeprefix("scene-").isdigit()
        ):
            found.append(asset)
    return found


def _read(assets: list[Asset], pak: Pak, name: str) -> bytes:
    for asset in assets:
        if asset.id == f"assets/data/{name}":
            return pak.read(asset)
    raise AssertionError(f"assets/data/{name} is not packed")


def test_every_packed_map_file_decodes(capture: Capture) -> None:
    assert len(capture.maps) == len(_map_files(capture.assets))
    assert capture.maps


def test_a_map_and_the_scene_table_agree_on_its_name(capture: Capture) -> None:
    # The two statements are independent: one is a table of names, the other is
    # a field inside each file. Reading the file at the wrong address gives a
    # name from the wrong place in its own string table, and this is what
    # catches it -- it is the check that overturned the first reading of the
    # scene table itself.
    disagree = [
        (one.id, one.name, capture.table.get(one.id))
        for one in capture.maps
        if capture.table.get(one.id) != one.name
    ]
    assert disagree == []


def test_every_map_has_a_distinct_id(capture: Capture) -> None:
    ids = [one.id for one in capture.maps]
    assert len(set(ids)) == len(ids)


def test_an_actor_is_named_after_its_type_and_its_own_number(capture: Capture) -> None:
    # `id` is the actor type and `aid` the instance, which is the opposite of
    # how they read. The instance's name is built from both, so it is the file
    # corroborating the two fields against each other.
    wrong = [
        one.name
        for found in capture.maps
        for one in found.actors
        if one.name and one.name != f"{one.type_name} {one.instance_id}"
    ]
    assert wrong == []


def test_every_actor_on_every_map_reaches_a_sprite(capture: Capture) -> None:
    unresolved = [
        (found.name, one.name, one.type_id)
        for found in capture.maps
        for one in found.actors
        if not one.resolved
    ]
    assert unresolved == []


def test_a_layer_an_actor_stands_on_is_a_layer_that_map_has(capture: Capture) -> None:
    orphans = [
        (found.name, one.name, one.layer_id)
        for found in capture.maps
        for one in found.actors
        if one.layer_id not in {layer.id for layer in found.layers}
    ]
    assert orphans == []


def test_a_declared_animation_id_is_the_number_in_its_filename(
    capture: Capture,
) -> None:
    # `sprite-84-37.png` is animation 37, not the 37th animation. Seven of the
    # NPC animations were deleted in the editor and their ids never reused, so
    # numbering by position would put a name on the next picture along for
    # every one after the first gap.
    shipped: dict[int, set[int]] = {}
    for asset in capture.assets:
        parts = PurePosixPath(asset.id).stem.split("-")
        if (
            len(parts) == 3
            and parts[0] == "sprite"
            and parts[1].isdigit()
            and parts[2].isdigit()
            and "/1x/" in asset.id
        ):
            shipped.setdefault(int(parts[1]), set()).add(int(parts[2]))
    missing = []
    for sprite in capture.catalogue.sprites.values():
        have = shipped.get(sprite.id, set())
        declared = {one.id for one in sprite.animations}
        if declared - have:
            missing.append((sprite.id, sorted(declared - have)[:4]))
    assert missing == []


def test_almost_every_animation_a_map_names_is_one_its_actor_has(
    capture: Capture,
) -> None:
    # The join is on the instance number, and this is what checks it rather
    # than assuming it. A handful do not join, and both shapes are understood:
    # a scene can call `getActor(n)` on an actor it makes while it runs rather
    # than one the map file placed, and one call names an animation no sprite
    # in the game has. Neither is drawn -- the renderer falls back and counts
    # it. What this pins is the *size*: if it grows, the join has drifted, and
    # a drifted join puts a real name on the wrong picture.
    wrong = []
    named = 0
    for found in capture.maps:
        for actor in found.actors:
            sprite = capture.catalogue.sprites.get(actor.sprite_id or -1)
            if sprite is None or not actor.animations:
                continue
            named += 1
            have = {one.name for one in sprite.animations}
            wrong += [
                (found.name, actor.name, name)
                for name in actor.animations
                if name not in have
            ]
    assert len(wrong) * 20 < named, wrong


def test_most_things_on_a_map_are_given_a_picture_by_its_own_code(
    capture: Capture,
) -> None:
    # Not a threshold anybody chose: it is the difference between a map drawn
    # as itself and a map drawn as one repeated picture per actor type. If a
    # build ever moves these calls somewhere this route does not look, the
    # pictures go quietly wrong and only this says so.
    settled = sum(one.settled for one in capture.maps)
    total = sum(len(one.actors) for one in capture.maps)
    assert settled > total // 3


def test_nearly_every_map_names_the_ground_it_is_drawn_on(capture: Capture) -> None:
    # The map file says nothing about the ground, so without this every map is
    # its furniture and its people on an empty background. A few name none and
    # are drawn without one; what this pins is that it is a few.
    named = [one for one in capture.maps if one.platform is not None]
    assert len(named) > len(capture.maps) * 9 // 10


def test_a_behaviour_numbers_its_attributes_within_itself(capture: Capture) -> None:
    # The ids restart at 1 for each behaviour, which is what makes a map's
    # configured values readable and what makes these names useless as names for
    # anything the game stores.
    repeated = [
        one.name
        for one in capture.behaviours
        if len({held.id for held in one.attributes}) != len(one.attributes)
    ]
    assert repeated == []


def test_a_value_a_map_carries_names_an_attribute_of_that_behaviour(
    capture: Capture,
) -> None:
    definitions = {one.id: one for one in capture.behaviours}
    unnamed: list[tuple[str, int, object]] = []
    for found in capture.maps:
        for attached in found.behaviours:
            definition = definitions.get(attached.id)
            if definition is None:
                unnamed.append((found.name, attached.id, "no such behaviour"))
                continue
            known = {held.id for held in definition.attributes}
            unnamed += [
                (found.name, attached.id, held.id)
                for held in attached.properties
                if held.id not in known
            ]
    assert unnamed == []


def test_the_lists_this_does_not_model_are_counted_and_empty(capture: Capture) -> None:
    # Joints, terrain and terrain regions are all the format allows and none of
    # them is used. Counting them means a build that starts using one shows up
    # as a number that moved rather than as a picture with something missing.
    used = [
        (found.name, name, count)
        for found in capture.maps
        for name, count in found.unmodelled
        if count
    ]
    assert used == []
