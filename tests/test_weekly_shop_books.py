"""The Weekly Battles shop's talent books, read from the purchase's branches."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest
from bundle_snippets import behaviour

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_2.weekly_battles.weekly_shop_books import WEEKLY_SHOP_BOOKS
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.talents.talent_tree_repo import TalentTreeRepo
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_shop_repo import (
    WeeklyBossShopRepo,
)


def _branch(row: int, code: str) -> str:
    return (f'{row}==this._DN2?(g=a.engine,u=""+k._customBlock_GiveItem("TalentBook1",'
            f'Math.round(c.asNumber("{code}"+4*c.randomInt(1,25)))),g.gameAttributes.h.DummyText2=u)')


def _purchase(*branches: str) -> bytes:
    body = ":".join(branches) + ':6==this._DN2&&(u="")'
    method = ('buy:function(){a.engine.gameAttributes.h.DummyNumber2;'
              'a.engine.getGameAttribute("CustomLists").h.WeeklySHOP;' + body + "}")
    return behaviour("ActorEvents_9", "ma", method).encode()


def read(source: bytes) -> dict[str, Json]:
    return table(WEEKLY_SHOP_BOOKS.read(parse(source).root_node, source))


def test_each_book_row_gives_its_slot_and_level_range() -> None:
    books = read(_purchase(_branch(2, "3655"), _branch(3, "3657")))["books"]
    assert books == [
        {"row": 2, "slot": 655, "leastLevel": 4, "mostLevel": 100},
        {"row": 3, "slot": 657, "leastLevel": 4, "mostLevel": 100},
    ]


def test_a_code_that_is_not_a_width_and_a_slot_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read(_purchase(_branch(2, "4655")))


def test_a_talent_links_to_its_card_on_a_tabs_page(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    pages = {"Special Talents"} | {str(name).title() for name, tree in source.repo(TalentTreeRepo).items()
                                   if not tree.special}
    for _, tree in source.repo(TalentTreeRepo).items():
        for one in tree.talents:
            page, _, anchor = source.talent_link(one.id).partition("#")
            assert page in pages and anchor == str(one.name)
    assert source.talent_link(None) == "" and source.talent_at(None) == ""


def _build(root: Path, **sections: object) -> Version:
    """A throwaway build holding ``sections``, each written as its JSON."""
    (root / "1.00").mkdir()
    for name, payload in sections.items():
        (root / "1.00" / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    return Version("1.00", root)


def _row(name: str, internal: str) -> list[str]:
    return [name, "25", internal, "Text", "0"]


def test_a_book_row_carries_the_talent_at_its_slot(tmp_path: Path) -> None:
    build = _build(
        tmp_path,
        WeeklySHOP=[[_row("Galaxy_UI", "UImain_a")],
                    [_row("Skulls", "Quest69"), _row("Starbook", "TalentBook1"), _row("Lost", "TalentBook1")]],
        TalentOrder=[0] * 655 + [615],
        _customblocks={"weekly_shop_books": {"books": [
            {"row": 1, "slot": 655, "leastLevel": 4, "mostLevel": 100},
            {"row": 7, "slot": 655, "leastLevel": 4, "mostLevel": 100}]}},
    )
    shop = {str(one.name): one for one in WeeklyBossShopRepo.load(build).as_list}
    assert (shop["Starbook"].book_talent, shop["Starbook"].book_least_level, shop["Starbook"].book_most_level) == (
        615, 4, 100)
    assert shop["Skulls"].book_talent is None and shop["Lost"].book_talent is None
    # A book row with no branch, and a branch with no row, are both reported.
    assert build.problems_by_repository()["WeeklyBossShopRepo"] == [
        "WeeklySHOP[1] row 2 (Lost) sells a talent book the purchase gives no book branch for",
        "the purchase gives a talent book for item row 7, which WeeklySHOP has not got"]
