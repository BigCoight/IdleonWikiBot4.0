"""Tests for the sweep that finds tables nothing reads.

The port tracker measures against 3.0. This measures against the game, and the
two answer different questions -- which is the whole reason it exists, so the
tests below pin the difference rather than the arithmetic.
"""

from __future__ import annotations

from idleonwikibot.tools import unread_sections


def test_every_declared_section_counts_as_read() -> None:
    # A repository that reads two sections must mark both, or the sweep reports
    # a table as unread because whoever reads it also reads something else.
    from idleonwikibot.repos.registry import all_repositories

    read = unread_sections.sections_read()
    for repo in all_repositories():
        for name in repo.sections:
            assert name in read, f"{repo.__name__} reads {name}"


def test_a_prefix_reader_marks_every_section_it_covers() -> None:
    # `ItemDetailRepo` declares a prefix rather than a list, and the six item
    # definition tables it covers must not come out as unread.
    read = unread_sections.sections_read()
    covered = [
        name
        for name in unread_sections.extracted_sections()
        if name.startswith("scripts.ItemDefinitions")
    ]
    assert covered
    assert all(name in read for name in covered)


def test_the_sweep_and_the_port_tracker_disagree_on_purpose() -> None:
    # The point of the document: 3.0's reader could name a fraction of the
    # game's tables, so finishing the port finishes 3.0's coverage, not the
    # game's. If these ever became the same number the sweep would be pointless.
    extracted = unread_sections.extracted_sections()
    read = unread_sections.sections_read() & extracted
    assert len(read) < len(extracted)


def test_a_width_is_only_reported_when_every_row_shares_it() -> None:
    # A ragged table has no width, and saying it had one would invite a binding
    # against a shape half its rows do not have.
    ragged = unread_sections.Unread(name="X", rows=2)
    ragged.widths.update([3, 4])
    assert ragged.width is None

    even = unread_sections.Unread(name="Y", rows=2)
    even.widths.update([5, 5])
    assert even.width == 5
