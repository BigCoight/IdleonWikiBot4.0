"""The picture manifest and the shop cuts: every wiki file names a picture the export writes."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.tools.scenes import animated_crop
from idleonwikibot.core.tools.scenes.animated_crop import Cut, cuts
from idleonwikibot.core.wiki import animation_files
from idleonwikibot.core.wiki.animation_files import manifest, npc_file, wiki_file_of
from idleonwikibot.paths import GENERATED_ROOT
from idleonwikibot.repos._core.overrides import load

EXPORTED = GENERATED_ROOT / "exported"


def _labelled(path: Path) -> list[object]:
    """A build's label as a sort key: ``1.9`` before ``1.23``."""
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", path.name)]


def _sprites_export() -> tuple[str, Path]:
    """The newest build on this disk whose ``sprites`` export is there, or a skip that names the command."""
    builds = sorted((one for one in EXPORTED.glob("*") if (one / "images" / "Npc" / "Sprites").is_dir()),
                    key=_labelled)
    if not builds:
        pytest.skip("no build has a sprites export on this disk: run `python -m idleonwikibot sprites --version N`")
    return builds[-1].name, builds[-1] / "images"


def _declared(monkeypatch: pytest.MonkeyPatch, module: Any, data: dict[str, Any]) -> None:
    monkeypatch.setattr(module, "load", lambda name: data)


def test_a_shop_names_a_box_or_none_and_the_actors_drawn_alone_a_file() -> None:
    for one in cuts():
        if one.box is not None:
            left, top, right, bottom = one.box
            assert left < right and top < bottom, one
        if one.alone:
            assert one.box is None and one.file, one


def test_no_wiki_file_is_named_twice_by_a_cut() -> None:
    files = [one.file for one in cuts() if one.file]
    assert len(files) == len(set(files))
    towns = [one.map for one in cuts() if not one.file]
    assert len(towns) == len(set(towns))


def test_a_shop_is_named_by_its_town_unless_the_cut_names_a_file() -> None:
    assert Cut("ZoneB", "Shop").wiki_file("Faraway Piers") == "Faraway Piers Vendor.gif"
    assert Cut("ZoneB", "Shop", file="Elsewhere.gif").wiki_file("Faraway Piers") == "Elsewhere.gif"


def test_actors_drawn_alone_take_a_file_and_no_box(monkeypatch: pytest.MonkeyPatch) -> None:
    _declared(monkeypatch, animated_crop, {"cut": [{"map": "A", "animation": "b", "alone": ["b"]}]})
    with pytest.raises(ValueError, match="alone"):
        cuts()
    _declared(monkeypatch, animated_crop, {"cut": [{"map": "A", "animation": "b", "alone": ["b"], "file": "B.gif",
                                                    "box": [0, 0, 1, 1]}]})
    with pytest.raises(ValueError, match="alone"):
        cuts()


def test_an_npc_sheet_is_uploaded_as_its_npcs_wiki_name(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(animation_files, "wiki_names", lambda: {"npc:Dog_Bone": "Dog Bone (NPC)"})
    assert npc_file("Bandit Bob.gif") == "Bandit Bob.gif"
    assert npc_file("Dog Bone.gif") == "Dog Bone (NPC).gif"


def test_the_manifest_names_every_sheet_but_the_ones_set_aside(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    images = tmp_path / "9.99" / "images"
    for name in ("Npc/Sprites/Alpha.gif", "Npc/Sprites/Beta.gif", "Scenery/Towns/Some Town Vendor.gif"):
        (images / name).parent.mkdir(parents=True, exist_ok=True)
        (images / name).write_bytes(b"GIF89a")
    _declared(monkeypatch, animation_files, {"left": {"Beta.gif": "why"},
                                              "files": {"Forge.gif": "Scenery/Sprites/Scenery/Furnace.gif"}})
    monkeypatch.setattr(animation_files, "wiki_names", dict)
    named = manifest("9.99", tmp_path)
    assert named == {"Alpha.gif": images / "Npc/Sprites/Alpha.gif",
                     "Forge.gif": images / "Scenery/Sprites/Scenery/Furnace.gif",
                     "Some Town Vendor.gif": images / "Scenery/Towns/Some Town Vendor.gif"}
    assert wiki_file_of("Npc/Sprites/Alpha.gif") == "Alpha.gif"
    assert wiki_file_of("Npc/Sprites/Beta.gif") is None
    assert wiki_file_of("Scenery/Sprites/Scenery/Furnace.gif") == "Forge.gif"


def test_every_wiki_file_names_a_picture_the_export_wrote() -> None:
    label, _ = _sprites_export()
    missing = sorted(wiki for wiki, path in manifest(label, EXPORTED).items() if not path.is_file())
    assert missing == []


def test_every_sheet_not_set_aside_has_a_wiki_file() -> None:
    label, images = _sprites_export()
    named = {path.name for path in manifest(label, EXPORTED).values()}
    left = set(load(animation_files.NAME).get("left", {}))
    assert sorted(one.name for one in (images / "Npc" / "Sprites").glob("*.gif") if one.name not in left and one.name not in named) == []


def test_lore_bosses_are_numbered_from_one_without_a_gap() -> None:
    from idleonwikibot.core.store.doubled import members

    label, images = _sprites_export()
    if not (images / "_index.json").is_file():
        pytest.skip(f"the {label} images export has no index")
    files = [one.file for one in members(images, label)]
    assert files, "no lore boss picture is named"
    assert files == [f"Spelunking Lore Boss {n}.png" for n in range(1, len(files) + 1)]
