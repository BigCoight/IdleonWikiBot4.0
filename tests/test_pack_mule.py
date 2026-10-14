"""The Pack Mule Crafter lists: from the anvil recipes, to the task's last threshold."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.pack_mule import PackMule


def built(extracted: Callable[[str], Version]) -> PackMule:
    return PackMule(Source.for_version(extracted("1.22")), "1.22")


def test_build_122_each_list_ends_at_the_last_threshold(extracted: Callable[[str], Version]) -> None:
    subject = built(extracted)
    levels = subject.level_rows()
    assert [one["items"] for one in levels] == [3, 8, 14, 24, 34, 45, 55, 70, 90, 110]
    rows = subject.craft_rows()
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


def test_build_122_the_materials_are_summed_over_the_crafts(extracted: Callable[[str], Version]) -> None:
    totals: dict[str, list[int]] = {}
    for one in built(extracted).material_rows():
        count = totals.setdefault(str(one["list"]), [0, 0])
        count[0] += 1
        count[1] += int(one["quantity"])
    assert totals == {"Fewest Materials": [118, 10855], "Lowest Level First": [90, 118797]}
