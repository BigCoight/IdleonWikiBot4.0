"""Gathering asset-family evidence, and reporting it reproducibly."""

from __future__ import annotations

from idleonwikibot.tools import asset_families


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
    # A set here made `docs/asset-families.md` depend on string hash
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
