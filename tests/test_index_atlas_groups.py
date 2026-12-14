"""A rule reading inside a group of parallel lists never names the group's index."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.tools.reports.index_atlas import build
from idleonwikibot.core.tools.reports.index_atlas_groups import selected_sections

SOURCE = (
    b"a.h.Grouped[0|c.asNumber(w)][1];a.h.Grouped[2][0];"
    b"a.h.Flat[Math.round(56+t)];a.h.Flat[3];a.h.Literal[1]"
)


def test_a_section_read_by_a_computed_index_is_one_group_per_member() -> None:
    assert selected_sections(SOURCE, {"Grouped", "Flat", "Literal"}) == {"Grouped"}


def test_an_offset_index_is_a_position_in_one_flat_list() -> None:
    assert (
        selected_sections(b"a.h.Flat[25+i];a.h.Flat[Math.round(2+i)]", {"Flat"}) == set()
    )


def test_a_world_group_index_is_not_named_after_a_rule_reading_inside_it() -> None:
    try:
        data = load_bundle().data
    except OSError as error:
        pytest.skip(f"no bundle: {error}")
    wanted = {"TaskShopDesc", "DeathNoteMobs", "HolesInfo"}
    entries = build(data, wanted)
    for key in [("TaskShopDesc", 0), ("TaskShopDesc", 2), ("DeathNoteMobs", 3)]:
        assert not entries[key].rules, key
    assert entries["HolesInfo", 42].rules
