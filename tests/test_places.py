"""Every repository and subject has one place in the taxonomy."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

from idleonwikibot import paths
from idleonwikibot import subjects as subjects_package
from idleonwikibot.core.wiki.data_pages import BUILDERS, declared
from idleonwikibot.repos._core import places
from idleonwikibot.repos._core.places import ALL_SYSTEMS, Place, PlaceError, resolve
from idleonwikibot.repos._core.registry import all_repositories, by_name, classes_in
from idleonwikibot.repos._core.renamed import current_key
from idleonwikibot.repos._core.view import View
from idleonwikibot.views.place_index import all_views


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


def _traces() -> list[Path]:
    return [one / "wiki" / "_reads.json" for one in paths.listing(paths.EXPORTED_ROOT) if (one / "wiki" / "_reads.json").is_file()]


def _declared() -> dict[str, Place | None]:
    """Each subject module's declared place, by module name; a subject in a package's
    module also under its package, the module a page's trace names."""
    found: dict[str, Place | None] = {}
    for one in declared():
        found[one.__module__] = one.place
        found.setdefault(one.__module__.rpartition(".")[0], one.place)
    for build in BUILDERS:
        found[build.__module__] = getattr(sys.modules[build.__module__], "PLACE", None)
    return found


def test_every_subject_declares_a_place_the_taxonomy_lists() -> None:
    wrong = []
    for module, place in _declared().items():
        if not isinstance(place, Place):
            wrong.append(f"{module}: no place")
        elif place.system != ALL_SYSTEMS:
            try:
                resolve(place)
            except PlaceError as error:
                wrong.append(f"{module}: {error}")
    assert wrong == []


#: Pages that read their system's rows from another system's repository, each with how.
READ_THROUGH_ANOTHER = {
    "Module:Stamps/data.json": "a stamp is an item: the page reads ItemRepo's stamp rows",
    "Module:PackMule/data.json": "the Pack Mule's bag is the anvil's recipes and the tasks it unlocks",
    "Module:EventPets/data.json": "an event pet is a pet: the page reads the event shop's gambles (Events)",
}


@pytest.mark.parametrize("trace", _traces()[-1:], ids=lambda one: one.parent.parent.name)
def test_a_subject_page_reads_a_repository_of_its_declared_system(trace: Path) -> None:
    read = json.loads(trace.read_text(encoding="utf-8"))
    in_subjects = classes_in(subjects_package.__path__, f"{subjects_package.__name__}.", View)
    system_of = {one.__name__: places.place_of(one).system for one in all_repositories()}
    system_of |= {one.__name__: one.place.system for one in [*all_views(), *in_subjects] if isinstance(one.place, Place)}
    declared_by = _declared()
    wrong = []
    for page, module in read["modules"].items():
        place = declared_by.get(module)
        if place is None or place.system == ALL_SYSTEMS or page in READ_THROUGH_ANOTHER:
            continue
        systems = {system_of[name] for name in read["pages"].get(page, {}).get("repositories", ()) if name in system_of}
        if place.system not in systems:
            wrong.append(f"{page} declares {place.system}, reads {sorted(systems)}")
    assert wrong == []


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
