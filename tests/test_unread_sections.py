"""Tests for the sweep that finds tables nothing reads.

The port tracker measures against 3.0. This measures against the game, and the
two answer different questions -- which is the whole reason it exists, so the
tests below pin the difference rather than the arithmetic.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.tools.reports import unread_sections
from idleonwikibot.repos.version import Version


def test_every_declared_section_counts_as_read(
    extracted: Callable[..., Version],
) -> None:
    # A repository that reads two sections must mark both, or the sweep reports
    # a table as unread because whoever reads it also reads something else.
    from idleonwikibot.repos.registry import all_repositories

    read = unread_sections.sections_read(extracted("1.20a").version)
    for repo in all_repositories():
        for name in repo.sections:
            assert name in read, f"{repo.__name__} reads {name}"


def test_a_prefix_reader_marks_every_section_it_covers(
    extracted: Callable[..., Version],
) -> None:
    # `ItemDetailRepo` declares a prefix rather than a list, and the six item
    # definition tables it covers must not come out as unread.
    read = unread_sections.sections_read(extracted("1.20a").version)
    covered = [
        name
        for name in unread_sections.extracted_sections(extracted("1.20a").version)
        if name.startswith("scripts.ItemDefinitions")
    ]
    assert covered
    assert all(name in read for name in covered)


def test_the_sweep_and_the_port_tracker_disagree_on_purpose(
    extracted: Callable[..., Version],
) -> None:
    # The point of the document: 3.0's reader could name a fraction of the
    # game's tables, so finishing the port finishes 3.0's coverage, not the
    # game's. If these ever became the same number the sweep would be pointless.
    sections = unread_sections.extracted_sections(extracted("1.20a").version)
    read = unread_sections.sections_read(extracted("1.20a").version) & sections
    assert len(read) < len(sections)


def test_a_width_is_only_reported_when_every_row_shares_it() -> None:
    # A ragged table has no width, and saying it had one would invite a binding
    # against a shape half its rows do not have.
    ragged = unread_sections.Unread(name="X", rows=2)
    ragged.widths.update([3, 4])
    assert ragged.width is None

    even = unread_sections.Unread(name="Y", rows=2)
    even.widths.update([5, 5])
    assert even.width == 5


def test_the_skill_names_the_game_ships_agree_with_the_enum(
    extracted: Callable[..., Version],
) -> None:
    # `ExpType` is hand-written. `SkillNames` is where those names actually come
    # from, so the two are pinned together rather than one being trusted.
    #
    # The enum is offset by one: the game's skill 0 is Mining, and `ExpType`
    # reserves 0 for the class level, which is not a skill. And `Choppin` is the
    # game's word in its skill panels where `Chopping` is its word in this list
    # -- both are the game's, so the enum keeps the one it already has.
    from idleonwikibot.models.enums.exp_type import ExpType
    from idleonwikibot.repos.misc.skill_repo import SkillRepo

    shipped = [str(skill.name) for skill in SkillRepo.load(extracted("1.20a")).as_list]
    spelled_differently = {"Choppin": "Chopping"}
    for entry in ExpType:
        if entry is ExpType.Class:
            continue
        expected = spelled_differently.get(entry.name, entry.name)
        assert shipped[entry.value - 1] == expected, entry.name


def test_the_game_ships_more_skills_than_the_enum_names(
    extracted: Callable[..., Version],
) -> None:
    # Ten in the enum, twenty in the game. Recorded so the gap is a known one
    # rather than a surprise the next time a level requirement names skill 14.
    from idleonwikibot.models.enums.exp_type import ExpType
    from idleonwikibot.repos.misc.skill_repo import SkillRepo

    named = len(SkillRepo.load(extracted("1.20a")).by_key)
    assert named > len(ExpType) - 1
