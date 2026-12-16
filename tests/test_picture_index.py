"""The picture index: each rule on a small fixture, and every sprite rule against every build that has one."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.paths import EXPORTED_ROOT, SECTIONS_ROOT
from idleonwikibot.views import picture_index_build as pi
from idleonwikibot.views.picture_index import (
    MissingIndex,
    PictureIndex,
    Rule,
    WikiFiles,
)
from idleonwikibot.views.picture_index import rules as row_rules

WIKI = WikiFiles(
    {"a1": ("Gold Ball Shop 1.png",), "b2": ("Menagerie Mission 1.png", "Twin Copy.png"),
     "c3": ("Power Statue.png",), "d4": ("A Pair of Gems.png",), "e5": ("Book Of The Wise.png",),
     "f6": ("Twin.png",), "f7": ("twin.PNG",)},
    frozenset({"Redirected.png"}),
)
GAME = {"assets/data/PachiShopICON0.png": "a1", "assets/data/PachiShopICON1.png": "zz",
        "assets/data/MenaIconY0.png": "b2"}


def built(rows: dict[str, dict[str, dict[str, Json]]], rules: dict[str, Rule]) -> pi.Built:
    return pi.build(rows, GAME, WIKI, rules)


def test_a_sprite_finds_the_wiki_file_holding_its_bytes_and_a_name_finds_the_rest() -> None:
    rules = {"ArcadeBonusRepo": Rule("ArcadeBonusRepo", asset="PachiShopICON{#i}", picture="Gold Ball Shop {#n}.png")}
    out = built({"ArcadeBonusRepo": {"Bonus 0": {}, "Bonus 1": {}, "Bonus 2": {}}}, rules)
    rows = out.rows["ArcadeBonusRepo"]
    assert rows["Bonus 0"] == {"file": "Gold Ball Shop 1.png", "by": "sprite"}
    # Bytes no wiki file holds, and a name the wiki lacks: what an upload needs is recorded.
    assert rows["Bonus 1"] == {"want": "Gold Ball Shop 2.png", "sprite": "assets/data/PachiShopICON1.png"}
    assert rows["Bonus 2"] == {"want": "Gold Ball Shop 3.png"}
    assert out.problems == ["ArcadeBonusRepo Bonus 2: the game holds no sprite assets/data/PachiShopICON2.png"]


def test_of_several_files_holding_the_bytes_the_naming_rules_one_is_used() -> None:
    named = {"R": Rule("R", asset="MenaIconY{#i}", picture="Menagerie Mission {#n}.png")}
    unnamed = {"R": Rule("R", asset="MenaIconY{#i}")}
    assert built({"R": {"0": {}}}, named).rows["R"]["0"]["file"] == "Menagerie Mission 1.png"
    other = built({"R": {"0": {}}}, unnamed)
    assert other.rows["R"]["0"]["file"] == "Menagerie Mission 1.png"
    assert other.problems and "2 wiki files" in other.problems[0]


def test_a_name_matches_a_file_differing_only_in_case_or_punctuation_and_never_two() -> None:
    assert WIKI.held("Book of the Wise.png") == "Book Of The Wise.png"
    assert WIKI.held("Redirected.png") == "Redirected.png"
    assert WIKI.held("TWIN.png") == ""
    assert WIKI.held("Nothing.png") == ""


def test_a_system_tries_its_own_file_name_before_the_plain_one() -> None:
    artifacts = Rule("SailingArtifactRepo", picture="{name} (Sailing).png|{name}.png")
    assert artifacts.names({"name": "Genie Lamp"}, 0) == ["Genie Lamp (Sailing).png", "Genie Lamp.png"]
    sigil = Rule("AlchemySigilRepo", picture="{name} Sigil.png", case="title")
    assert sigil.names({"name": "BIG MUSCLE"}, 0) == ["Big Muscle Sigil.png"]
    bubble = Rule("AlchemyBubbleRepo", picture="{cauldron}Bubble{index+1}.png",
                  words={"cauldron": {"Power Cauldron": "Orange"}})
    assert bubble.names({"cauldron": "Power Cauldron", "index": 0}, 0) == ["OrangeBubble1.png"]


def test_an_item_a_reason_and_an_owner_are_recorded_as_such() -> None:
    rules = {
        "ItemRepo": Rule("ItemRepo", item="{displayName}"),
        "MenagerieRankRepo": Rule("MenagerieRankRepo", none="a step of a cost table"),
        "ShopRepo": Rule("ShopRepo", picture="{name}.png", case="title"),
        "ShopCostRepo": Rule("ShopCostRepo", owner="ShopRepo|{item}"),
    }
    out = built({
        "ItemRepo": {"Copper": {"displayName": "Copper Ore"}},
        "MenagerieRankRepo": {"0": {}},
        "ShopRepo": {"0": {"name": "A PAIR OF GEMS"}},
        "ShopCostRepo": {"0:1": {"item": 0}, "9:0": {"item": 9}, "x": {"item": None}},
    }, rules)
    assert out.rows["ItemRepo"]["Copper"] == {"item": "Copper Ore"}
    assert out.rows["MenagerieRankRepo"]["0"] == {"none": "a step of a cost table"}
    assert out.rows["ShopCostRepo"]["0:1"] == {"file": "A Pair of Gems.png", "by": "owner"}
    assert out.rows["ShopCostRepo"]["x"] == {"none": "names no ShopRepo row"}
    assert out.rows["ShopCostRepo"]["9:0"] == {}
    assert out.problems == ["ShopCostRepo 9:0: its owner ShopRepo 9 is no row"]


def test_an_owner_named_by_a_field_takes_the_row_whose_field_holds_the_value() -> None:
    rules = {"SlotRepo": Rule("SlotRepo", picture="{name}.png"), "BuildingRepo": Rule("BuildingRepo", owner="SlotRepo|name={name}")}
    out = built({"SlotRepo": {"0": {"name": "Book Of The Wise"}, "1": {"name": "Twin"}},
                 "BuildingRepo": {"Twin": {"name": "Twin"}, "Gone": {"name": "Gone"}}}, rules)
    assert out.rows["BuildingRepo"]["Twin"] == {"file": "Twin.png", "by": "owner"}
    assert out.rows["BuildingRepo"]["Gone"] == {}
    assert out.problems == ["BuildingRepo Gone: its owner SlotRepo name=Gone is no row"]


def test_a_row_the_game_names_nowhere_is_pictured_by_the_wikis_name_for_it(monkeypatch: pytest.MonkeyPatch) -> None:
    told = {("ReefRepo", 0): "Twin", ("ReefRepo", 1): "Not On The Wiki"}

    def row_name(repository: str, place: int | None) -> str:
        return told.get((repository, place or 0), "")

    monkeypatch.setattr(pi, "row_name", row_name)
    out = built({"ReefRepo": {"0": {"desc": "x"}, "1": {"desc": "y"}, "2": {"desc": "z"}}}, {})
    assert out.rows["ReefRepo"] == {"0": {"file": "Twin.png", "by": "row name"}, "1": {}, "2": {}}


def test_a_row_the_rule_names_takes_its_own_sprite_or_shares_a_rows_picture() -> None:
    rules = {"R": Rule("R", picture="{name}.png", rows={"x": "PachiShopICON0", "y": "R|z", "w": "Gone"})}
    out = built({"R": {"x": {"name": "X"}, "y": {}, "z": {"name": "Power Statue"}}}, rules)
    assert out.rows["R"]["x"] == {"file": "Gold Ball Shop 1.png", "by": "sprite"}
    assert out.rows["R"]["y"] == {"file": "Power Statue.png", "by": "owner"}
    assert out.problems == ["R w: row_pictures.toml names a row this build does not hold"]


def test_a_repository_with_no_rule_is_pictured_by_its_rows_name_where_the_wiki_holds_it() -> None:
    out = built({"StatueRepo": {"0": {"name": "POWER_STATUE"}, "1": {"name": "Nothing"}}}, {})
    assert out.rows["StatueRepo"] == {"0": {"file": "Power Statue.png", "by": "row name"}, "1": {}}


def test_only_a_file_the_wiki_holds_is_named() -> None:
    rules = {"ArcadeBonusRepo": Rule("ArcadeBonusRepo", asset="PachiShopICON{#i}", picture="Gold Ball Shop {#n}.png"),
             "R": Rule("R", picture="{name}.png")}
    out = built({"ArcadeBonusRepo": {str(n): {} for n in range(3)},
                 "R": {"a": {"name": "Power Statue"}, "b": {"name": "Gone"}}}, rules)
    files = [entry["file"] for rows in out.rows.values() for entry in rows.values() if "file" in entry]
    assert files and set(files) <= WIKI.names


def test_the_index_reads_back_and_names_its_command_when_absent(tmp_path: Path) -> None:
    out = built({"ItemRepo": {"Copper": {"displayName": "Copper Ore"}}, "R": {"0": {}}},
                {"ItemRepo": Rule("ItemRepo", item="{displayName}"), "R": Rule("R", asset="Nope")})
    pi.write(out, "9.99", tmp_path)
    index = PictureIndex.load("9.99", tmp_path)
    assert index.of("ItemRepo", "Copper").item == "Copper Ore"
    assert not index.of("ItemRepo", "Tin")
    assert index.unpictured() == {"R": ["0"]}
    assert index.named("StatueFlairRepo", "power statue").file == "Power Statue.png"
    assert not index.named("ItemRepo", "Power Statue")
    with pytest.raises(MissingIndex, match="wiki-pictures --version 1.00"):
        PictureIndex.load("1.00", tmp_path)


def test_the_checklist_lists_published_rows_with_no_picture_and_no_reason() -> None:
    from idleonwikibot.core.wiki.update_day import unpictured

    index = PictureIndex({"R": {"0": {"file": "a.png"}, "1": {}, "2": {"want": "c.png", "sprite": "assets/data/C.png"},
                                "3": {"none": "a step"}},
                          "Unpublished": {"0": {}}}, ("R 9: its owner S 9 is no row",))
    assert unpictured(index, {"R"}) == ["R: 2 row(s); 1 with a sprite the wiki lacks (1, 2)",
                                        "PROBLEM R 9: its owner S 9 is no row"]


def test_an_upload_takes_each_wanted_sprite_once_under_its_rules_name(tmp_path: Path) -> None:
    from idleonwikibot.core.cli.wiki_files import _pictures
    from idleonwikibot.core.wiki.files import ImageIndex

    (tmp_path / "_index.json").write_text(json.dumps({"version": "9.99", "written": {"assets/data/C.png": "x/C.png"}}))
    index = PictureIndex({"R": {"1": {"want": "Cee.png", "sprite": "assets/data/C.png"},
                                "2": {"want": "Cee.png", "sprite": "assets/data/C.png"}, "3": {"want": "D.png"}},
                          "S": {"0": {"want": "E.png", "sprite": "assets/data/C.png"}}})
    picked = _pictures(ImageIndex(tmp_path), index, ["R"])
    assert [(one.name, one.source) for one in picked] == [("Cee.png", "assets/data/C.png")]


def test_every_rule_names_a_repository_and_fields_a_rule_takes() -> None:
    from idleonwikibot.repos._core.registry import all_repositories

    known = {one.__name__ for one in all_repositories()}
    assert set(row_rules()) <= known
    assert all(rule.item or rule.none or rule.owner or rule.asset or rule.picture for rule in row_rules().values())


def _builds() -> list[str]:
    return sorted(one.parent.parent.name for one in EXPORTED_ROOT.glob("*/images/_index.json")
                  if (SECTIONS_ROOT / one.parent.parent.name).is_dir())


@pytest.mark.parametrize("label", _builds() or [pytest.param("", marks=pytest.mark.skip(
    reason="no build has an images export on this disk: run `python -m idleonwikibot images --version N`"))])
def test_every_sprite_rule_finds_its_sprite_on_every_row(label: str) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.repos._core.registry import all_repositories
    from idleonwikibot.repos._core.version import Version

    written = json.loads((EXPORTED_ROOT / label / "images" / "_index.json").read_text(encoding="utf-8"))["written"]
    source = Source.for_version(Version(label))
    by_name = {one.__name__: one for one in all_repositories()}
    lacking = []
    for repository, rule in row_rules().items():
        if not (rule.asset or rule.rows):
            continue
        try:
            rows = source.repo(by_name[repository]).items()
        except Exception:  # noqa: BLE001 -- a repository an older build does not hold has no rows to check
            continue
        for place, (key, row) in enumerate(rows):
            sprite = rule.sprite(row.model_dump(by_alias=True, mode="json"), place, key)
            if sprite and sprite not in written or rule.asset and not sprite and key not in rule.rows:
                lacking.append(f"{repository} {key}: {sprite}")
    assert not lacking, lacking[:20]


def test_a_name_match_holding_another_sprites_bytes_is_refused() -> None:
    wiki = WikiFiles({"s1": ("Twin Hat.png",), "s2": ("Twin Hat (Event).png",), "s3": ("Edited.png",)})
    game = {"assets/data/Hat1.png": "s1", "assets/data/Hat2.png": "s2", "assets/data/Hat3.png": "s9",
            "assets/data/Hat4.png": "s4"}
    rows = {"HatRepo": {key: {"name": name} for key, name in
                        (("Hat1", "Twin Hat"), ("Hat2", "Twin Hat"), ("Hat3", "Edited"), ("Hat4", "Twin Hat"))}}
    # Hat2's name file holds Hat1's sprite: it takes the file holding its own bytes.
    # Hat3's file differs from its sprite but is no game sprite (an editor's render): kept.
    # Hat4's sprite is on the wiki nowhere and its name file is Hat1's: refused, with the reason.
    found = pi.build(rows, game, wiki, {}).rows["HatRepo"]
    assert found["Hat1"] == {"file": "Twin Hat.png", "by": "row name"}
    assert found["Hat2"] == {"file": "Twin Hat (Event).png", "by": "sprite"}
    assert found["Hat3"] == {"file": "Edited.png", "by": "row name"}
    assert found["Hat4"]["none"].startswith("Twin Hat.png holds another sprite's bytes")


def test_an_item_named_by_the_wiki_is_drawn_by_that_name(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(pi, "wiki_names", lambda: {"item:Hat2": "Twin Hat (Event)"})
    rules = {"ItemRepo": Rule("ItemRepo", item="{displayName}", renamed="item")}
    rows = {"ItemRepo": {"Hat1": {"displayName": "Twin Hat"}, "Hat2": {"displayName": "Twin Hat"}}}
    found = pi.build(rows, {}, WikiFiles({}), rules).rows["ItemRepo"]
    assert found == {"Hat1": {"item": "Twin Hat"}, "Hat2": {"item": "Twin Hat (Event)"}}


def test_a_row_leaving_its_picture_field_blank_is_given_no_name() -> None:
    armory = Rule("ArmoryUpgradeRepo", asset="RAupg{#i}", picture="Royal Armory Upgrade {shelf+1}.png")
    shelved: dict[str, Json] = {"shelf": 3}
    unshelved: dict[str, Json] = {"shelf": None}
    assert armory.names(shelved, 54) == ["Royal Armory Upgrade 4.png"]
    assert armory.names(unshelved, 54) == []
    rows: dict[str, dict[str, dict[str, Json]]] = {"ArmoryUpgradeRepo": {"Guardian Loyalty": unshelved}}
    out = pi.build(rows, {"assets/data/RAupg0.png": "new"}, WIKI, {"ArmoryUpgradeRepo": armory})
    entry = out.rows["ArmoryUpgradeRepo"]["Guardian Loyalty"]
    assert "want" not in entry and "shelf" in entry["none"]
