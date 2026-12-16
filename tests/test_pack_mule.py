"""The Pack Mule Crafter lists: from the anvil recipes, to the task's last threshold."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models.account.tasks.pack_mule_listing import PackMuleCraft
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.pack_mule.pack_mule_lists import (
    FEWEST,
    LOWEST,
    TAB_LISTS,
)
from idleonwikibot.repos.account.pack_mule.pack_mule_repo import (
    PackMuleCraftRepo,
    PackMuleHardRepo,
    PackMuleLevelRepo,
    PackMuleMaterialRepo,
)
from idleonwikibot.repos.account.pack_mule.pack_mule_search import Recipe, choose

Cut = Callable[[], Version]


def _crafts(build: Version, title: str) -> list[PackMuleCraft]:
    return [one for one in PackMuleCraftRepo.load(build).as_list if one.list == title]


def test_each_list_ends_at_the_last_threshold(cut: Cut) -> None:
    build = cut()
    assert [int(one.items) for one in PackMuleLevelRepo.load(build).as_list] == [3, 8, 14, 24, 34, 45, 55, 70, 90, 110]
    for title in (FEWEST, LOWEST):
        mine = _crafts(build, title)
        assert [int(one.order) for one in mine] == list(range(1, 111))
        assert [one.reaches for one in mine if one.reaches] == list(range(1, 11))
        # A recipe's ingredients that are recipes come before it.
        position = {str(one.item): int(one.order) for one in mine}
        for one in mine:
            for part in one.materials:
                assert position.get(str(part.item), 0) <= int(one.order)


def test_the_materials_are_summed_over_the_crafts(cut: Cut) -> None:
    totals: dict[str, list[int]] = {}
    for one in PackMuleMaterialRepo.load(cut()).as_list:
        if one.list in (FEWEST, LOWEST):
            count = totals.setdefault(one.list, [0, 0])
            count[0] += 1
            count[1] += int(one.quantity)
    assert totals == {FEWEST: [118, 10855], LOWEST: [90, 118797]}


def test_a_list_chosen_by_search_needs_fewer_materials_and_leaves_out_the_hard_items() -> None:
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


def test_the_tab_lists_take_no_hard_item(cut: Cut) -> None:
    build = cut()
    hard = set(PackMuleHardRepo.load(build).by_key)
    assert "EquipmentHats21" in hard
    materials = PackMuleMaterialRepo.load(build).as_list
    counts: list[int] = []
    for title, _tab in TAB_LISTS:
        mine = _crafts(build, title)
        assert len(mine) == 110
        assert not [one for one in mine if str(one.item) in hard or any(str(part.item) in hard for part in one.materials)]
        counts.append(len([one for one in materials if one.list == title]))
    # A later tab offers more recipes, so its list needs no more materials.
    assert counts == sorted(counts, reverse=True)
