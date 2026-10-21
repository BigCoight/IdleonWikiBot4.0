"""Every repository and subject has one place in the taxonomy."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from idleonwikibot.repos import places
from idleonwikibot.repos.places import ALL_SYSTEMS, Place, PlaceError, resolve
from idleonwikibot.repos.registry import all_repositories, by_name
from idleonwikibot.repos.renamed import current_key


def test_every_repository_has_a_place_the_taxonomy_lists() -> None:
    assert places.faults(all_repositories()) == []


def test_every_world_is_named_once_in_order() -> None:
    worlds = [one for one in places.areas() if one.name.startswith("World ")]
    assert [one.name for one in worlds] == [f"World {n}" for n in range(1, len(worlds) + 1)]
    names = places.world_names()
    assert len(set(names)) == len(names) == len(worlds)
    assert all(one.title != one.name for one in worlds)


def test_a_place_outside_the_taxonomy_is_refused() -> None:
    with pytest.raises(PlaceError):
        resolve(Place("No Such System"))
    system, subsystems = next(
        (s, subs) for one in places.areas() for s, subs in one.systems.items() if subs
    )
    with pytest.raises(PlaceError):
        resolve(Place(system, "No Such Subsystem"))
    assert resolve(Place(system, subsystems[0])).folder.endswith(f"/{system}/{subsystems[0]}")


def test_a_system_named_as_its_area_files_under_the_area() -> None:
    for one in places.areas():
        if one.name in one.systems:
            assert resolve(Place(one.name)).folder == one.name


def test_plumbing_is_not_gameplay() -> None:
    plumbing = places.area("Plumbing")
    assert not resolve(Place(next(iter(plumbing.systems)))).gameplay
    system = next(iter(places.areas()[0].systems))
    assert resolve(Place(system)).gameplay
    assert not resolve(Place(system, plumbing=True)).gameplay


def test_an_archived_key_is_read_under_todays_folder() -> None:
    repository = by_name("JadeEmporiumUpgradeRepo")
    assert current_key(f"Old/Folder/{repository.__name__}") == (
        f"{places.folder_of(repository)}/{repository.__name__}"
    )
    assert current_key("Old/Folder/NoSuchRepo") == "Old/Folder/NoSuchRepo"


def _one_in(area: str) -> tuple[str, str]:
    """A repository of a non-shared system in ``area``, and that system."""
    for one in all_repositories():
        placed = places.place_of(one)
        if placed.area.name == area and not placed.area.shared:
            return one.__name__, placed.system
    raise AssertionError(area)


def test_a_subject_is_filed_under_the_system_it_reads_most() -> None:
    (a, system_a), (b, _) = _one_in("World 1"), _one_in("World 2")
    items = places.folder_of(by_name("ItemRepo"))
    assert places.area(items.partition("/")[0]).shared
    assert places.subject_place([a, a, b, "ItemRepo", "NoSuchFacts"]) == ("World 1", system_a)
    assert places.subject_place([a, b]) == ("World 1", system_a)
    assert places.subject_place(["ItemRepo"])[0] == items.partition("/")[0]
    assert places.subject_place([]) == (ALL_SYSTEMS, ALL_SYSTEMS)


def test_three_systems_read_evenly_are_all_systems() -> None:
    picked = [_one_in(f"World {n}")[0] for n in (1, 2, 3)]
    assert places.subject_place(picked) == (ALL_SYSTEMS, ALL_SYSTEMS)


def _traces() -> list[Path]:
    root = Path(__file__).resolve().parents[1]
    found = sorted((root / "generated" / "exported").glob("*/wiki/_reads.json"))
    main = root.parent / "IdleonWikiBot4.0" / "generated" / "exported"
    return found or sorted(main.glob("*/wiki/_reads.json"))


@pytest.mark.parametrize("trace", _traces()[-1:], ids=lambda one: one.parent.parent.name)
def test_every_traced_subject_page_has_a_place(trace: Path) -> None:
    pages = json.loads(trace.read_text(encoding="utf-8"))["pages"]
    assert pages
    for read in pages.values():
        area, system = places.subject_place(read["repositories"])
        if area != ALL_SYSTEMS:
            assert system in places.area(area).systems


def _squashed(text: str) -> str:
    return re.sub(r"[\s_\-']", "", text).lower()


def test_every_world_name_is_in_the_build() -> None:
    from idleonwikibot.core.extract.source import load_bundle

    try:
        data = load_bundle().data
    except (FileNotFoundError, OSError) as error:
        pytest.skip(f"no bundle: {error}")
    text = _squashed(data.decode("utf-8", "replace") if isinstance(data, bytes) else data)
    missing = [one for one in places.world_names() if _squashed(one) not in text]
    assert missing == []
