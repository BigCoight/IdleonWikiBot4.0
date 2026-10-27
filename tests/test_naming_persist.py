"""Writing every proposal that carries a name into the file that can print it."""

from __future__ import annotations

import shutil
import tomllib
from collections.abc import Iterator
from pathlib import Path

import pytest
from conftest import fake_overrides

from idleonwikibot.core.naming import persist
from idleonwikibot.core.naming.verdicts import Route, Row, Strength, Verdict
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


def proposal(key: str, name: str | None, confidence: float = 0.7) -> Row:
    return Row(
        subject="save slot",
        key=key,
        name=name,
        verdict=Verdict.PROPOSED,
        confidence=confidence,
        source="paired index",
        routes=(
            Route(
                origin="paired index",
                strength=Strength.STRONG,
                name=name,
                evidence="read beside `CustomLists.Holes` at the same index",
            ),
        ),
    )


def entries(path: Path, table: str = "entry") -> list[dict[str, object]]:
    with path.open("rb") as handle:
        data: dict[str, list[dict[str, object]]] = tomllib.load(handle)
    return data.get(table, [])


def test_a_named_proposal_is_written_where_a_person_would_have_typed_it(
    store_tree: Path,
) -> None:
    written = persist.persist([proposal("save.Holes[9]", "Well sediment")])
    assert written.written == {"save slot": 1}
    added = [one for one in entries(store_tree / "Holes.toml") if one["index"] == 9]
    assert added == [
        {
            "container": "Holes",
            "index": 9,
            "name": "Well sediment",
            "verdict": "proposed",
            "source": "paired index",
            "confidence": 0.7,
            "evidence": "read beside `CustomLists.Holes` at the same index",
        }
    ]


def test_a_proposal_that_carries_no_name_is_not_written(store_tree: Path) -> None:
    # 1,000 of the save atlas's 1,191 proposals are this: a weak route that says
    # which system the slot belongs to and has nothing to call it. Writing them
    # would put a thousand entries with an empty name into a file a person edits
    # by hand, and bury the 191 that say something.
    written = persist.persist([proposal("save.Holes[9]", None)])
    assert (written.total, written.nameless) == (0, 1)
    assert [one["index"] for one in entries(store_tree / "Holes.toml")] == [1]


def test_an_entry_already_in_the_file_is_left_exactly_as_it_is(
    store_tree: Path,
) -> None:
    # A person may have edited it. A regeneration that overwrites somebody's own
    # words is worse than one that writes nothing, and the evidence line is the
    # part that cannot be worked out again.
    before = (store_tree / "Holes.toml").read_text(encoding="utf-8")
    written = persist.persist([proposal("save.Holes[1]", "Something else")])
    assert (written.total, written.already_there) == (0, 1)
    assert (store_tree / "Holes.toml").read_text(encoding="utf-8") == before


def test_the_comments_between_entries_survive_a_write(store_tree: Path) -> None:
    persist.persist([proposal("save.Holes[9]", "Well sediment")])
    text = (store_tree / "Holes.toml").read_text(encoding="utf-8")
    assert "# A comment between entries" in text
    assert "# WRITTEN BY CODE: no." in text


def test_nothing_is_ever_written_confirmed(store_tree: Path) -> None:
    # Decision 22 is about binding, and this pass is about supply. A proposal
    # written down still binds nothing; if this ever wrote `confirmed` the
    # deciphered logic would start printing names nobody agreed to.
    persist.persist(
        [proposal("save.Holes[9]", "Well sediment", confidence=0.9)]
    )
    assert {one["verdict"] for one in entries(store_tree / "Holes.toml")} == {
        "proposed"
    }


def test_a_written_proposal_keeps_its_confidence_when_it_is_read_back(
    store_tree: Path,
) -> None:
    # Without this the score the route derived is lost the moment it is written
    # down, and the row drops to the bottom of a queue ordered by how unsure it
    # is -- so writing a proposal down would demote it.
    persist.persist([proposal("save.Holes[9]", "Well sediment", confidence=0.9)])
    assert overrides.save_indexes()[("Holes", (9,))].confidence == 0.9


def test_a_row_with_nowhere_to_be_written_is_counted_not_dropped(
    store_tree: Path,
) -> None:
    # Three of the seven subjects keep no hand file. A pass that silently
    # ignored them would report "wrote 4" against a report counting more, and
    # the two numbers are supposed to reconcile.
    row = Row(
        subject="dispatch function",
        key="ArbitraryCode",
        name="Something",
        verdict=Verdict.PROPOSED,
        confidence=0.7,
        source="rule",
    )
    written = persist.persist([row])
    assert (written.total, written.unstorable) == (0, 1)


def test_a_confirmed_or_rejected_row_is_not_this_passs_business(
    store_tree: Path,
) -> None:
    # A confirmed row is already somebody's word and a rejected one is somebody's
    # word against. Rewriting either from a derived table would put a machine's
    # answer over a person's.
    rows = [
        Row(
            subject="save slot",
            key="save.Holes[9]",
            name="Well sediment",
            verdict=verdict,
            confidence=1.0,
            source="idleon-efficiency",
        )
        for verdict in (Verdict.CONFIRMED, Verdict.REJECTED, Verdict.UNREACHABLE)
    ]
    written = persist.persist(rows)
    assert written.total == 0
    assert [one["index"] for one in entries(store_tree / "Holes.toml")] == [1]
