"""The History footer's data: slices per system and the page index, from build pages."""

from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.diff.subjects import UNRESOLVED, drop_said
from idleonwikibot.core.wiki import changelog_history as H
from idleonwikibot.core.wiki import changes
from idleonwikibot.core.wiki.client import INCLUDE_CAP, Wiki
from idleonwikibot.core.wiki.row_arrivals import BEFORE_FIRST, Introduced
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop import Drop


def _table(repo: str, name: str, place: list[str], **rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {"name": name, "table": name, "place": place, "repository": repo, **rows}


def _page(old: str, new: str, areas: list[dict[str, Any]]) -> dict[str, Any]:
    return {"_generated": {"from": new}, "old": old, "new": new, "areas": areas}


ENEMY = ["Enemies", "Enemies"]
FISH = {"name": "{{MonsterDisplay|Pufferfin}}", "key": "w7b10", "fields": [
    {"label": "Drops", "inside": [{"label": "2", "before": "{{ItemDisplay|Spike}} (0.1)", "after": "{{ItemDisplay|Spike}} (0.2)"}]},
]}
PAGES = [
    _page("1.22", "1.23", [
        {"name": "Enemies", "systems": [{"name": "Enemies", "tables": [_table("EnemyRepo", "Enemy", ENEMY, changed=[FISH])]}]},
        {"name": "World 2", "systems": [{"name": "Arcade", "tables": [
            _table("ArcadeBonusRepo", "Bonus", ["World 2", "Arcade"], new=[{"name": "Bonus 73", "key": "Bonus 73", "fields": []}]),
        ]}]},
    ]),
    _page("1.21", "1.22", [
        {"name": "World 2", "systems": [{"name": "Arcade", "tables": [
            _table("ArcadeBonusRepo", "Bonus", ["World 2", "Arcade"], changed=[{"name": "Bonus 1", "key": "Bonus 1", "fields": []}]),
        ]}]},
    ]),
]


def test_a_slice_holds_every_build_that_changed_its_system_newest_first() -> None:
    history = H.build(PAGES)
    assert history.builds == ["1.23", "1.22"]
    arcade = history.slices["World 2/Arcade"]
    assert [one["build"] for one in arcade.builds] == ["1.23", "1.22"]
    assert H.slice_title("World 2", "Arcade") == "Module:History/World 2/Arcade/data.json"


def test_each_build_carries_its_rendered_size_estimate() -> None:
    for one in H.build(PAGES).slices.values():
        for drawn in one.builds:
            data = len(json.dumps(drawn["tables"], ensure_ascii=False).encode("utf-8"))
            assert drawn["size"] == H.RENDERED_PER_BYTE * data > 0


def test_a_system_whose_history_passes_its_room_gets_a_subpage() -> None:
    history = H.build(PAGES)
    size = sum(one["size"] for one in history.slices["World 2/Arcade"].builds)
    history.room = {"Arcade": size - 1}
    assert history.subpages() == {("system", "Arcade")}
    assert history.index()["system"]["Arcade"]["subpage"] is True
    history.room = {"Arcade": size}
    assert history.subpages() == set()
    assert "subpage" not in history.index()["system"]["Arcade"]
    assert H.subpage_title("Arcade") == "Arcade/History"
    assert H.subpage_text("Arcade") == "{{History|page=Arcade}}\n"


def test_systems_redirected_to_one_article_are_one_history_there() -> None:
    history = H.build(PAGES).with_entities({("item", "Shop"): [("ItemRepo", "Shop")]})
    history.articles = {"Arcade": "Shop", "Enemies": ""}
    index = history.index()
    assert "Arcade" not in index["system"] and "Enemies" not in index["system"]
    assert index["system"]["Shop"] == {"slices": {"World 2/Arcade": True}}
    # The entity filed under the same title is drawn on the same page, by the footer.
    assert index["item"]["Shop"] == {"slices": {}}


def test_a_redirect_to_no_article_leads_nowhere() -> None:
    class Texts(_Parsed):
        def read_many(self, titles: Sequence[str]) -> dict[str, str | None]:
            return {"Deathnote": "#REDIRECT [[Death_Note]]", "NPCs": "#redirect [[Category:NPC]]", "Arcade": "x"}

    assert H.articles(Texts({}, {}), ["Deathnote", "NPCs", "Arcade"]) == {"Deathnote": "Death Note", "NPCs": ""}


def test_the_call_is_taken_out_to_measure_the_page_without_it() -> None:
    text = "Intro\n{{#invoke:Arcade|beyond}}\n{{History}}\n"
    assert H.CALL.sub("", text) == "Intro\n{{#invoke:Arcade|beyond}}\n"
    assert H.CALL.sub("", "x {{History|item}}") == "x "


def test_a_system_page_draws_its_whole_slice() -> None:
    assert H.build(PAGES).pages["system", "Arcade"] == {"World 2/Arcade": True}


def test_an_entity_page_draws_its_own_rows_and_not_the_rows_naming_it() -> None:
    history = H.build(PAGES)
    assert history.pages["enemy", "Pufferfin"] == {"Enemies/Enemies": [["EnemyRepo", "w7b10"]]}
    # The drop names Spike in a field: a source, which belongs to the enemy's page.
    assert ("item", "Spike") not in history.pages


def test_an_item_and_a_monster_sharing_a_name_are_two_pages() -> None:
    history = H.build(PAGES).with_entities({
        ("item", "Copper Ore"): [("ItemRepo", "Copper")], ("enemy", "Copper Ore"): [("EnemyRepo", "Copper")],
    })
    index = history.index()
    assert index["item"]["Copper Ore"] == {"slices": {}}
    assert index["enemy"]["Copper Ore"] == {"slices": {}}
    assert history.own["item", "Copper Ore"] == [("ItemRepo", "Copper")]


def test_introduced_is_the_oldest_build_holding_an_entitys_own_row() -> None:
    history = H.build(PAGES)
    order = ["1.00", "1.05", "1.21", "1.22", "1.23"]
    # Two own rows of one entity: the older build, by the archive's order, wins.
    history.own["enemy", "Pufferfin"].append(("CompanionRepo", "w7b10"))
    index = history.index(Introduced({"EnemyRepo": {"w7b10": "1.21"}, "CompanionRepo": {"w7b10": "1.05"}}, order))
    assert index["enemy"]["Pufferfin"]["introduced"] == "1.05"
    assert index["builds"] == ["1.23", "1.22"]
    assert "introduced" not in index["system"]["Arcade"]
    first = history.index(Introduced({"EnemyRepo": {"w7b10": BEFORE_FIRST}}, order))
    assert first["enemy"]["Pufferfin"]["introduced"] == BEFORE_FIRST


def test_the_written_tree_holds_every_slice_and_the_index(tmp_path: Path) -> None:
    written = H.write(tmp_path, H.build(PAGES))
    assert {path.relative_to(tmp_path).as_posix() for path in written} == {
        "Enemies/Enemies/data.json", "World 2/Arcade/data.json", "data.json",
    }
    index = json.loads((tmp_path / "data.json").read_text(encoding="utf-8"))
    assert index["_generated"]["from"] == "1.23"


def test_a_drops_odds_are_drawn_as_a_chance() -> None:
    said = drop_said(Drop(item="Copper", chance=1e-8, quantity=3, kind=DropKind.Item), UNRESOLVED)
    drawn = changes._drawn(said.said, said)
    assert "{{Chancedisplay|0.00000001}}" in drawn
    assert "x10^" not in drawn
    always = drop_said(Drop(item="Copper", chance=1, quantity=3, kind=DropKind.Item), UNRESOLVED)
    assert "Chancedisplay" not in changes._drawn(always.said, always)


def test_the_upload_sends_every_slice_before_the_index_naming_them(tmp_path: Path) -> None:
    H.write(tmp_path, H.build(PAGES))
    titles = [title for title, _text in H.written(tmp_path)]
    assert titles[-1] == H.INDEX_TITLE == "Module:History/data.json"
    assert set(titles[:-1]) == {"Module:History/Enemies/Enemies/data.json", "Module:History/World 2/Arcade/data.json"}


def test_a_rewrite_leaves_no_slice_of_an_earlier_run(tmp_path: Path) -> None:
    H.write(tmp_path, H.build(PAGES))
    H.write(tmp_path, H.build(PAGES[1:]))
    assert [title for title, _text in H.written(tmp_path)] == [
        "Module:History/World 2/Arcade/data.json", "Module:History/data.json",
    ]


def test_an_entity_with_no_change_is_on_the_index_with_its_introducing_build() -> None:
    history = H.build(PAGES).with_entities({("item", "Copper"): [("ItemRepo", "Copper")]})
    entry = history.index(Introduced({"ItemRepo": {"Copper": BEFORE_FIRST}}, ["1.00"]))["item"]["Copper"]
    assert entry == {"slices": {}, "introduced": BEFORE_FIRST}



class _Parsed(Wiki):
    """A wiki whose pages render to a size set per title, and which saves nothing."""

    def __init__(self, sizes: dict[str, int], texts: dict[str, str | None]) -> None:
        super().__init__("https://example.invalid/api.php")
        self.sizes, self.texts = sizes, texts
        self.parsed: list[str] = []

    def read_many(self, titles: Sequence[str]) -> dict[str, str | None]:
        return {title: self.texts.get(title) for title in titles}

    def _call(self, data: dict[str, str], post: bool = False, upload: Any = None) -> dict[str, Any]:
        assert data["action"] == "parse" and data["prop"] == "limitreportdata"
        self.parsed.append(data["text"])
        size = self.sizes[data["title"]]
        return {"parse": {"limitreportdata": [{"name": "limitreport-postexpandincludesize", "0": size, "1": INCLUDE_CAP}]}}


def test_a_pages_room_is_the_cap_less_its_size_without_the_call_and_the_margin() -> None:
    wiki = _Parsed({"Spelunking": 1_960_959, "Arcade": 300_000}, {"Spelunking": "x\n{{History}}\n", "Arcade": "y", "Gone": None})
    room = H.rooms(wiki, ["Spelunking", "Arcade", "Gone"])
    assert room == {"Spelunking": INCLUDE_CAP - 1_960_959 - H.MARGIN, "Arcade": INCLUDE_CAP - 300_000 - H.MARGIN}
    assert all("{{History" not in text for text in wiki.parsed)


def test_one_call_per_article_and_an_entitys_kind_wins_on_a_system_page() -> None:
    from idleonwikibot.core.cli.wiki_history_calls import call, plan, with_call
    from idleonwikibot.core.wiki.read_client import Revision

    index: dict[str, Any] = {"system": {"Shop": {}, "Arcade": {}, "Bubba": {}}, "item": {"Shop": {}}}
    live = {
        "Shop": Revision(1, "x", "{{ItemInfobox}}"), "Arcade": Revision(2, "x", "Intro\n{{History}}"),
        "Bubba": Revision(3, "x", "#REDIRECT [[Bubba's Market]]"),
    }
    batch = plan(index, "system", live)
    assert batch.edits == {"Shop": "{{History|item}}"}
    assert batch.left == {"called already": ["Arcade"], "redirect": ["Bubba"]}
    assert with_call("A", "enemy") == "A\n{{History|enemy}}\n" and call("system") == "{{History}}"


def test_an_entity_page_needs_its_kinds_infobox() -> None:
    from idleonwikibot.core.cli.wiki_history_calls import plan
    from idleonwikibot.core.wiki.read_client import Revision

    index: dict[str, Any] = {"enemy": {"Node": {}, "Copper Ore": {}, "Gone": {}}}
    live = {"Node": Revision(1, "x", "{{NodeInfobox}}"), "Copper Ore": Revision(2, "x", "{{ItemInfobox}}"), "Gone": None}
    batch = plan(index, "enemy", live)
    assert batch.edits == {"Node": "{{History|enemy}}"}
    assert batch.left == {"other infobox": ["Copper Ore"], "missing": ["Gone"]}



def test_a_slice_past_the_page_limit_is_split_by_row_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.core.wiki import changelog_history as ch

    monkeypatch.setattr(ch, "PART_LIMIT", 2_000)
    rows = [{"key": f"k{n}", "name": f"Row {n}", "fields": [{"label": "Cost", "after": "x" * 40}]} for n in range(60)]
    page = {"area": "Items", "system": "Items", "builds": [{"build": "1.24", "tables": [{"table": "Item", "repository": "ItemRepo", "new": rows}]}]}
    pages, split = ch._split_slices({"Items/Items": page})
    assert split["Items/Items"] > 1 and "Items/Items" not in pages
    assert all(len(ch._text(one).encode()) <= 2_000 for one in pages.values())
    assert sorted(str(r["key"]) for one in pages.values() for b in one["builds"] for t in b["tables"] for r in t["new"]) == sorted(str(r["key"]) for r in rows)
    index = ch._index_parts({"item": {"Row 3": {"slices": {"Items/Items": [["ItemRepo", "k3"]]}}},
                             "system": {"Items": {"slices": {"Items/Items": True}}}}, split)
    (only,) = index["item"]["Row 3"]["slices"]
    assert ["ItemRepo", "k3"] in [r for b in pages[only]["builds"] for t in b["tables"] for r in [[t["repository"], x["key"]] for x in t["new"]]]
    assert len(index["system"]["Items"]["slices"]) == split["Items/Items"]
