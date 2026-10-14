"""Gathering asset-family evidence, and reporting it reproducibly."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.tools.assets import asset_families
from idleonwikibot.core.tools.assets.asset_family_report import (
    _claim,
    _preamble,
    _toml,
    answered_outright,
    write_report,
)


def test_tables_near_reads_both_shapes_of_attribute_access() -> None:
    source = b'getGameAttribute("HolesInfo")[3] + q.h.BellCosts[1]'
    assert asset_families._tables_near(source, 0) == ["BellCosts", "HolesInfo"]


def test_uninformative_containers_are_not_reported_as_tables() -> None:
    # `CustomLists` is the container every shipped section lives in, so naming it
    # says nothing at all about which table an index counts through.
    source = b'getGameAttribute("CustomLists").h.HolesInfo[3]'
    assert asset_families._tables_near(source, 0) == ["HolesInfo"]


def test_tables_are_returned_in_a_fixed_order() -> None:
    # These go into a Counter, and `most_common` breaks ties on insertion order.
    # A set here made `reports/asset-families.md` depend on string hash
    # randomisation: two runs of identical code over the same bundle produced
    # different documents, which is indistinguishable from the game changing.
    source = b'q.h.Zebra[0] + q.h.Alpha[1] + q.h.Mango[2]'
    assert asset_families._tables_near(source, 0) == ["Alpha", "Mango", "Zebra"]


def test_a_family_must_be_big_enough_to_cover_the_table() -> None:
    # The summoning UI reads `SummonUPG` while drawing eight button sprites,
    # which are not the 82 upgrades. Reading a section next to the filename is
    # not on its own evidence that the pictures are that section's rows.
    assert not asset_families._covers(files=8, rows=82)
    assert asset_families._covers(files=82, rows=82)
    assert asset_families._covers(files=86, rows=82), "a little spare art is normal"
    assert not asset_families._covers(files=200, rows=82)


def test_a_family_named_another_way_is_not_proposed(tmp_path: Path) -> None:
    """Ten of the round's twenty slots went on families already 100% named.

    Where the filename *is* an item's internal name, `AssetRepo` has already
    said what the picture is, so a family binding could only restate it or
    override it with something worse. Excluding them is not cosmetic: the round
    is capped at twenty, so every settled family in it displaces a real one.
    """
    found = {
        "Settled": asset_families.Family("Settled", indexes=set(range(8))),
        "Open": asset_families.Family("Open", indexes=set(range(8))),
    }
    found["Settled"].sites["Somewhere"] = 1
    found["Open"].sites["Elsewhere"] = 1

    report = tmp_path / "families.md"
    left = write_report(found, confirmed=set(), path=report, settled={"Settled": 8})

    assert left == 1
    text = report.read_text(encoding="utf-8")
    assert "### `Open`" in text
    assert "### `Settled`" not in text


def test_the_two_kinds_of_settled_family_are_counted_apart() -> None:
    """A count that falls with no explanation reads as evidence disappearing.

    The two exclusions are settled by different things -- one by a human editing
    the override file, one by another naming route already covering every file
    -- so they are reported apart. Folding them into one number would hide which
    of the two is doing the work, and hide it in the direction that flatters us.
    """
    text = "\n".join(
        _preamble(
            confirmed={"Bound"},
            pending=[],
            covered=12,
            settled={"Settled": 8, "AlsoSettled": 5},
        )
    )
    assert "**1 families confirmed**, covering 12 assets" in text
    assert "**2 families**, covering 13 assets" in text
    assert "already named some other way" in text


def test_no_exclusion_is_claimed_when_there_is_none() -> None:
    # The report is read on every round; a standing sentence about nothing is
    # noise that trains the reader to skip the paragraph that matters.
    text = "\n".join(_preamble(confirmed=set(), pending=[], covered=0, settled={}))
    assert "already named some other way" not in text


def test_a_family_larger_than_its_table_is_a_question_not_an_answer() -> None:
    # `_covers` lets a family run four files past its table, which on a six-row
    # table is two thirds too many. Calling that "the game's own answer, wants
    # only a sanity check" is how a size coincidence gets confirmed by a reader
    # who trusted the wording.
    family = asset_families.Family(
        prefix="ChestB",
        indexes=set(range(1, 11)),
        by_section=["Colosseum"],
        by_section_rows={"Colosseum": 6},
    )

    assert not answered_outright(family)
    assert "What are the extra 4 pictures?" in _claim(family)[0]
    assert 'repo = "?"' in _toml(family)


def test_one_file_per_row_is_still_offered_outright() -> None:
    # The surplus test must not demote the candidates the game really has
    # answered, or a round of four becomes a round of none.
    family = asset_families.Family(
        prefix="Sushi",
        indexes=set(range(63)),
        by_section=["Sushi"],
        by_section_rows={"Sushi": 63},
    )

    assert answered_outright(family)
    assert 'repo = "SushiRepo"' in _toml(family)


def test_a_repository_whose_section_the_build_lacks_is_reported_not_raised(monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.core.extract.errors import SectionNotFound

    class FakeRepo:
        pass

    class Loader:
        @staticmethod
        def for_version(version: object) -> Loader:
            return Loader()

        def get(self, cls: type) -> None:
            raise SectionNotFound("_server_leaderboard_history", "1.22")

    monkeypatch.setattr(asset_families, "Loader", Loader)
    monkeypatch.setattr(asset_families, "all_repositories", lambda: [FakeRepo])
    unbuilt = asset_families.match_repositories({}, None)  # type: ignore[arg-type]
    assert list(unbuilt) == ["Fake"]
    assert "_server_leaderboard_history" in unbuilt["Fake"]
