"""The History call at the foot of each article."""

from __future__ import annotations

from idleonwikibot.core.cli.wiki_history_calls import call, plan, with_call
from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
from idleonwikibot.core.wiki import changes
from idleonwikibot.core.wiki.read_client import Revision
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop import Drop


def test_a_drops_odds_are_drawn_as_a_chance() -> None:
    said = drop_said(Drop(item="Copper", chance=1e-8, quantity=3, kind=DropKind.Item), UNRESOLVED)
    drawn = changes.drawn_said(said.said, said)
    assert "{{Chancedisplay|0.00000001}}" in drawn
    assert "x10^" not in drawn
    always = drop_said(Drop(item="Copper", chance=1, quantity=3, kind=DropKind.Item), UNRESOLVED)
    assert "Chancedisplay" not in changes.drawn_said(always.said, always)


def test_one_call_per_article_and_an_entitys_kind_wins_on_a_system_page() -> None:
    index = {"system": ["Shop", "Arcade", "Bubba"], "item": ["Shop"]}
    live = {
        "Shop": Revision(1, "x", "{{ItemInfobox}}"), "Arcade": Revision(2, "x", "Intro\n{{History}}"),
        "Bubba": Revision(3, "x", "#REDIRECT [[Bubba's Market]]"),
    }
    batch = plan(index, "system", live)
    assert batch.edits == {"Shop": "{{History|item}}"}
    assert batch.left == {"called already": ["Arcade"], "redirect": ["Bubba"]}
    assert with_call("A", "enemy") == "A\n{{History|enemy}}\n" and call("system") == "{{History}}"


def test_an_entity_page_needs_its_kinds_infobox() -> None:
    index = {"enemy": ["Node", "Copper Ore", "Gone"]}
    live = {"Node": Revision(1, "x", "{{NodeInfobox}}"), "Copper Ore": Revision(2, "x", "{{ItemInfobox}}"), "Gone": None}
    batch = plan(index, "enemy", live)
    assert batch.edits == {"Node": "{{History|enemy}}"}
    assert batch.left == {"other infobox": ["Copper Ore"], "missing": ["Gone"]}
