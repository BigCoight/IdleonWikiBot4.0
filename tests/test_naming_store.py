"""Writing one decision into the file a person would have edited."""

from __future__ import annotations

import shutil
import tomllib
from collections.abc import Iterator
from pathlib import Path

import pytest
from conftest import fake_overrides

from idleonwikibot.core.naming import store
from idleonwikibot.repos._core import overrides

HOLES = """# What each numbered slot of `save.Holes` holds.
#
# WRITTEN BY CODE: no.

[[entry]]
container = "Holes"
index = 1
name = "Villager levels"
verdict = "proposed"
source = "idleon-efficiency"
evidence = "`villager.level = holeData[1][villager.index]`, hole.tsx:778."

# A comment between entries, which is what a hand-maintained file is for.

[[entry]]
container = "Holes"
path = [11, 37]
name = "Jar types owned"
verdict = "proposed"
source = "idleon-efficiency"
evidence = "`holeData[11][37]`, hole.tsx:640."
"""


@pytest.fixture
def store_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    fake = fake_overrides(tmp_path, copy=("logic_inputs", "asset_families"))
    folder = fake / "names" / "save_indexes"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "Holes.toml").write_text(HOLES, encoding="utf-8")
    shutil.copytree(
        overrides.path_of("section_indexes"),
        fake / "names" / "section_indexes",
        dirs_exist_ok=True,
    )
    monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake)
    overrides.forget_everything_read()
    yield folder
    overrides.forget_everything_read()


def entries(path: Path, table: str = "entry") -> list[dict[str, object]]:
    with path.open("rb") as handle:
        data: dict[str, list[dict[str, object]]] = tomllib.load(handle)
    return data.get(table, [])


def test_confirming_changes_one_line_and_leaves_the_rest_alone(store_tree: Path) -> None:
    store.decide("save slot", "save.Holes[1]", "confirmed", "Villager levels")
    text = (store_tree / "Holes.toml").read_text(encoding="utf-8")
    # The comments are the reason this edits text rather than rewriting parsed
    # entries. A writer that rebuilt the file would take them all out, and they
    # are what a hand-maintained file is for.
    assert "# A comment between entries" in text
    assert "# WRITTEN BY CODE: no." in text
    assert text.count("[[entry]]") == 2
    written = entries(store_tree / "Holes.toml")
    assert written[0]["verdict"] == "confirmed"
    assert written[0]["source"] == "idleon-efficiency"
    assert written[1]["verdict"] == "proposed"


def test_a_rejection_keeps_the_name_that_was_rejected(store_tree: Path) -> None:
    # Without the name, the next regeneration proposes exactly the same thing
    # again and the review queue never shrinks. That is the whole reason the
    # verdict exists.
    store.decide("save slot", "save.Holes[1]", "rejected", "Villager levels")
    written = entries(store_tree / "Holes.toml")[0]
    assert written["verdict"] == "rejected"
    assert written["name"] == "Villager levels"


def test_a_decision_records_the_evidence_it_was_taken_on(store_tree: Path) -> None:
    # A confirmed name beside an older run's evidence cannot be checked against
    # its own name. `save.AnvilPA[0]` was confirmed as `Thread` while the entry
    # still said only `CraftMat1`, and nothing in the file connected the two.
    store.decide(
        "save slot",
        "save.Holes[1]",
        "confirmed",
        "Villager levels",
        evidence="the game reads both at one index, 9 times",
    )
    written = entries(store_tree / "Holes.toml")[0]
    assert written["evidence"] == "the game reads both at one index, 9 times"


def test_a_decision_with_nothing_to_add_leaves_the_evidence_alone(
    store_tree: Path,
) -> None:
    # A caller that has no evidence must not blank what is there: the entry's
    # line may be somebody's own words, and an empty one is what a reviewer
    # cannot act on either way.
    store.decide("save slot", "save.Holes[1]", "confirmed", "Villager levels")
    written = entries(store_tree / "Holes.toml")[0]
    assert written["evidence"] == (
        "`villager.level = holeData[1][villager.index]`, hole.tsx:778."
    )


def test_a_deep_slot_is_found_by_its_path(store_tree: Path) -> None:
    # `index = 11` and `path = [11]` mean the same thing, so a writer matching
    # on the wrong spelling would append a second entry for a slot that already
    # has one and the loader would then hold two answers for it.
    store.decide("save slot", "save.Holes[11][37]", "confirmed", "Jar types owned")
    written = entries(store_tree / "Holes.toml")
    assert len(written) == 2
    assert written[1]["verdict"] == "confirmed"


def test_a_slot_with_no_entry_yet_is_appended_in_the_files_own_shape(
    store_tree: Path,
) -> None:
    store.decide(
        "save slot",
        "save.Holes[26]",
        "confirmed",
        "Study levels",
        source="idleon-efficiency",
        evidence="hole.tsx:801",
    )
    written = entries(store_tree / "Holes.toml")
    assert len(written) == 3
    assert written[2] == {
        "container": "Holes",
        "index": 26,
        "name": "Study levels",
        "verdict": "confirmed",
        "source": "idleon-efficiency",
        "evidence": "hole.tsx:801",
    }


def test_a_decision_lands_in_the_file_named_after_its_container(
    store_tree: Path,
) -> None:
    # The filename is the key. An entry in the wrong file loads perfectly and is
    # impossible to find, and the next regeneration of the right file leaves a
    # second copy behind.
    store.decide("save slot", "save.Rift[0]", "confirmed", "Rift level")
    assert (store_tree / "Rift.toml").is_file()
    assert entries(store_tree / "Rift.toml")[0]["container"] == "Rift"


def test_a_family_binds_by_repository_rather_than_by_name(store_tree: Path) -> None:
    # What an asset family names is a repository, so the field is `repo`. A
    # `name` there would be an entry the loader refuses.
    path = store.decide("asset family", "Sushi", "confirmed", "SushiRepo")
    written = [e for e in entries(path, "family") if e["prefix"] == "Sushi"]
    assert written and written[0]["repo"] == "SushiRepo"


def test_a_subject_with_no_file_is_refused_rather_than_ignored() -> None:
    # An accept button that quietly did nothing would be worse than no button.
    with pytest.raises(store.NotStorable):
        store.decide("dispatch function", "AFKgains", "confirmed", "x")
    assert not store.storable("unread table")
    assert store.storable("save slot")


def test_a_run_of_slots_is_written_as_a_span_and_never_as_an_index() -> None:
    # A span and the slot at its first index are different claims, and one file
    # holds both kinds of entry. Keyed by `index` a run of eighty would name one
    # slot of it and look answered.
    target = store.target_for("slot span", "save.TowerInfo[66..92]")
    assert target.keyed_by == ('container = "TowerInfo"', "span = [66, 92]")
    with pytest.raises(store.NotStorable):
        store.target_for("slot span", "save.TowerInfo[66]")


def test_only_a_decision_a_person_makes_can_be_written() -> None:
    # `proposed` is what a route produced and `unreachable` is what it failed
    # to. Neither is somebody's word, and writing one here would make the file
    # say a person had spoken when nobody had.
    for verdict in ("proposed", "unreachable", "maybe"):
        with pytest.raises(ValueError, match="not a decision"):
            store.decide("save slot", "save.Holes[1]", verdict, "x")


def test_a_key_of_the_wrong_shape_is_refused(store_tree: Path) -> None:
    # A decision written to the wrong file is a name nobody can find again.
    with pytest.raises(store.NotStorable):
        store.decide("save slot", "HolesInfo[42]", "confirmed", "x")
    with pytest.raises(store.NotStorable):
        store.decide("rule input", "save.Holes[1]", "confirmed", "x")


def test_every_writer_takes_exactly_one_key() -> None:
    # The "no bulk accept" rule as an absent code path rather than a remembered
    # check: there is no function here that takes a list, so nothing above can
    # call one.
    import inspect

    for name in ("decide", "target_for"):
        signature = inspect.signature(getattr(store, name))
        assert "key" in signature.parameters
        assert "keys" not in signature.parameters
