"""The Pack Mule Crafter lists: from the anvil recipes, to the task's last threshold."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.pack_mule.pack_mule import PackMule


def built(cut: Callable[..., Version]) -> PackMule:
    return PackMule(Source.for_version(build := cut()), build.version)


def test_each_list_ends_at_the_last_threshold(cut: Callable[..., Version]) -> None:
    PackMule.hard_names = frozenset()
    subject = built(cut)
    levels = subject.level_rows()
    assert [one["items"] for one in levels] == [3, 8, 14, 24, 34, 45, 55, 70, 90, 110]
    rows = subject.craft_rows()
    PackMule.hard_names = None
    for title in ("Fewest Materials", "Lowest Level First"):
        mine = [one for one in rows if one["list"] == title]
        assert [one["order"] for one in mine] == list(range(1, 111))
        assert [one["reaches"] for one in mine if one["reaches"]] == list(range(1, 11))
        # A recipe's ingredients that are recipes come before it.
        position = {one["item"]: one["order"] for one in mine}
        names = {one["item"] for one in mine}
        for one in mine:
            for material in one["materials"]:
                if material["item"] in names and material["item"] in position:
                    assert position[material["item"]] < one["order"] or material["item"] == one["item"]


def test_the_materials_are_summed_over_the_crafts(cut: Callable[..., Version]) -> None:
    totals: dict[str, list[int]] = {}
    PackMule.hard_names = frozenset()
    rows = built(cut).material_rows()
    PackMule.hard_names = None
    for one in rows:
        if one["list"] not in ("Fewest Materials", "Lowest Level First"):
            continue
        count = totals.setdefault(str(one["list"]), [0, 0])
        count[0] += 1
        count[1] += int(one["quantity"])
    assert totals == {"Fewest Materials": [118, 10855], "Lowest Level First": [90, 118797]}


def test_a_list_chosen_by_search_needs_fewer_materials_and_leaves_out_the_hard_items() -> None:
    from idleonwikibot.subjects.account.pack_mule.pack_mule_search import Recipe, choose

    recipes = {
        "a": Recipe(1, 1, (("wood", 5),)),
        "b": Recipe(1, 1, (("wood", 5), ("ore", 1))),
        "c": Recipe(1, 1, (("ore", 9),)),
        "d": Recipe(1, 1, (("gem", 1),)),
        "hardhat": Recipe(1, 1, (("wood", 1),)),
        "needs_hard": Recipe(1, 1, (("hardtoken", 1),)),
        "far": Recipe(3, 1, (("wood", 1),)),
    }
    found = choose(recipes, 2, frozenset({"hardhat", "hardtoken"}), 3)
    assert found is not None
    # Three of a, b, c, d: wood and ore (a, b, c) need two materials where any set with the gem needs three.
    assert found.recipes == {"a", "b", "c"}
    assert found.materials == 2
    assert choose(recipes, 2, frozenset({"hardhat", "hardtoken"}), 5) is None


def test_the_hard_items_page_lists_a_name_to_a_line() -> None:
    from idleonwikibot.subjects.account.pack_mule.pack_mule_hard import parse

    text = "''Kept by hand.''\n\n* Birthday Hat\n* [[Bellows Token]]\n*[[Cue Tape|a tape]]\nnot a line\n"
    assert parse(text) == {"Birthday Hat", "Bellows Token", "Cue Tape"}


def test_the_tab_lists_take_no_hard_item(cut: Callable[..., Version]) -> None:
    from idleonwikibot.subjects.account.pack_mule.pack_mule_hard import LOCAL, parse

    PackMule.hard_names = parse(LOCAL.read_text(encoding="utf8"))
    try:
        subject = built(cut)
        rows = subject.craft_rows()
        mats = subject.material_rows()
    finally:
        PackMule.hard_names = None
    for title in ("Up to Tab 2", "Up to Tab 3", "Up to Tab 4"):
        mine = [one for one in rows if one["list"] == title]
        assert len(mine) == 110
        assert not [one for one in mine if one["item"].endswith("NPC Token") or one["item"] == "Birthday Hat"]
        assert not [one for one in mats if one["list"] == title and one["item"].endswith("Token")]
    counts = {title: len([one for one in mats if one["list"] == title]) for title in ("Up to Tab 2", "Up to Tab 3", "Up to Tab 4")}
    assert counts["Up to Tab 4"] <= counts["Up to Tab 3"] <= counts["Up to Tab 2"]
