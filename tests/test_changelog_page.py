"""One build's changelog page: which repositories publish, which are held back,
and how a row reads."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.diff.changelog.common import ABSENT
from idleonwikibot.core.diff.changelog.pages import FieldLine, Page, PatchPages, RowLine
from idleonwikibot.core.diff.data import (
    MISSING,
    ExportDiff,
    FieldChange,
    RepoDiff,
    RowChange,
)
from idleonwikibot.core.diff.stored_names import renamed_rows
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.fills import filled
from idleonwikibot.core.wiki.changelog_page.held import Unread, without_unread
from idleonwikibot.core.wiki.changelog_page.held import held as changelog_page_held
from idleonwikibot.core.wiki.changelog_page.marking import gameplay, unmarked
from idleonwikibot.core.wiki.changelog_page.page import (
    Built,
    data_page,
    place,
    places_with_rows,
    short_name,
    write,
    written,
)
from idleonwikibot.core.wiki.changelog_page.rows import (
    _marked_by,
    _named,
    own_page,
    system,
    units_of,
)
from idleonwikibot.core.wiki.changelog_page.titles import (
    data_title,
    page_text,
    page_title,
    split,
)
from idleonwikibot.core.wiki.history.shapes import objects, text
from idleonwikibot.views.picture_index import PictureIndex

CURVE: dict[str, Json] = {"kind": "add", "per": 2, "base": 0, "every": 0, "x1": 0, "x2": 0, "round": ""}


def test_every_repository_is_marked_once() -> None:
    assert unmarked() == []


def test_a_table_is_placed_by_the_registry_or_its_folder() -> None:
    assert place("JadeEmporiumOrderRepo") == ("World 6", "Sneaking", "Jade Emporium")
    assert place("NoSuchRepo", "World 5/The Caverns/The Bell") == ("World 5", "The Caverns", "The Bell")
    assert place("NoSuchRepo", "Items") == ("Items", "Items")


def test_a_table_is_named_without_its_places_words() -> None:
    assert short_name("Jade Emporium Order", ("World 6", "Sneaking", "Jade Emporium")) == "Order"
    assert short_name("Menagerie Rank", ("World 7", "Luminous Menagerie")) == "Rank"
    assert short_name("Statue Flair", ("World 1", "Statues")) == "Flair"
    assert short_name("Item", ("Items", "Items")) == "Item"
    assert short_name("Gaming Superbit", ("World 5", "Gaming", "Gaming Superbits")) == "Superbit"


def test_gameplay_leaves_out_plumbing_and_code_facts() -> None:
    from idleonwikibot.repos._core.places import place_of
    from idleonwikibot.repos._core.registry import by_name

    published = gameplay()
    assert published
    assert all(place_of(by_name(one)).gameplay for one in published)
    assert not any(one.endswith("Facts") for one in published)


def _held(old_rows: int, old: list[str], new: list[str], new_rows: int = 3) -> dict[str, str]:
    """The tables held whole and those with unread values, each with its reason."""
    name = sorted(gameplay())[0]
    found, unread = changelog_page_held(
        [name, "AnUntouchedRepo"], {name: old}, {name: new}, {name: old_rows}, {name: new_rows}, "1.22", "1.23")
    return found | {table: one.old or one.new for table, one in unread.items()}


def test_a_repository_with_no_rows_on_the_new_build_is_held() -> None:
    assert list(_held(3, [], [], new_rows=0).values()) == ["builds no rows on 1.23"]


def test_a_fact_the_new_build_lacks_holds_the_repository() -> None:
    assert _held(3, [], ["x: coral_rules is not in _customblocks; the extract stage could not read it"])


def test_an_unbound_value_holds_the_repository() -> None:
    assert _held(3, ["rules: `MenagerieStuff(\"UnlockOwned\",17,0)` is not bound"], [])


def test_a_data_warning_does_not() -> None:
    assert _held(3, ["x: duplicate key 'A'"], ["x: duplicate key 'A'"]) == {}


def test_the_older_build_counts_only_where_it_had_rows() -> None:
    # A system the newer build brings reads code the older one lacks.
    assert _held(0, ["x: menagerie_rules is not in _customblocks"], []) == {}


def test_a_mark_is_filled_from_the_rows_one_curve() -> None:
    row: Json = {"bonusCurve": CURVE, "effect": "+{% Critters"}
    assert filled("+{% Critters", row) == "+{2 per level}% Critters"
    assert filled("}x Souls", row) == "{1 + 0.02 per level}x Souls"


def test_a_mark_no_one_curve_fills_reads_x() -> None:
    assert filled("+{% Critters", {"effect": "+{% Critters"}) == "+x% Critters"
    assert filled("+{% Critters", {"a": CURVE, "b": {**CURVE, "per": 3}}) == "+x% Critters"


def _system(fields: tuple[FieldLine, ...], row: dict[str, Json], slug: str = "SailingArtifactRepo") -> dict[str, Json]:
    line = RowLine(kind="added", title="Moai Head", key="0", fields=fields)
    page = Page(kind="data", slug=slug, title="Sailing Artifact", rows=[line])
    repo = RepoDiff(name=slug, added=["0"], rows={"0": row})
    drawn = system(page, repo, set())
    assert drawn is not None
    return drawn


def test_a_quantity_fills_its_bonus_and_is_not_shown_apart() -> None:
    drawn = _system(
        (FieldLine("Tier bonus", ABSENT, "Level up +{% faster"), FieldLine("Tier bonus qty", ABSENT, "750")),
        {"tierBonus": "Level up +{% faster", "tierBonusQty": 750},
    )
    assert drawn["new"] == [{"name": "Moai Head", "key": "0", "fields": [{"label": "Tier bonus", "after": "Level up +750% faster"}]}]


def test_a_mantissa_and_its_exponent_are_one_number() -> None:
    drawn = _system(
        (FieldLine("Cost mantissa", ABSENT, "5"), FieldLine("Cost exponent", ABSENT, "108")),
        {"costMantissa": 5, "costExponent": 108},
    )
    (field,) = objects(objects(drawn["new"])[0]["fields"])
    assert field["label"] == "Cost"
    assert text(field, "after").startswith("{{Numdisplay|5000")


def test_screen_positions_and_a_repeated_curve_are_not_shown() -> None:
    curve = FieldLine("Bonus curve", ABSENT, "", inside=(FieldLine("Per", ABSENT, "2"),))
    drawn = _system(
        (curve, FieldLine("Icon x", ABSENT, "195"), FieldLine("Bonus", ABSENT, "+{% Lumi")),
        {"bonusCurve": CURVE, "iconX": 195, "bonus": "+{% Lumi"},
    )
    assert objects(drawn["new"])[0]["fields"] == [{"label": "Bonus", "after": "+{2 per level}% Lumi"}]


def test_an_unanswered_chance_is_published_as_written_and_reported() -> None:
    undecided: set[str] = set()
    line = RowLine(kind="added", title="x", key="0", fields=(FieldLine("Drop chance", ABSENT, "0.25"),))
    page = Page(kind="data", slug="SailingArtifactRepo", title="Sailing Artifact", rows=[line])
    drawn = system(page, RepoDiff(name="SailingArtifactRepo", rows={"0": {}}), undecided)
    assert drawn is not None
    assert objects(drawn["new"])[0]["fields"] == [{"label": "Drop chance", "after": "0.25"}]
    assert undecided == {"SailingArtifactRepo.Drop chance"}


def test_a_row_is_named_by_its_rule_or_another_repositorys_row() -> None:
    assert _named("{name}, purchase {purchase}", {"name": "OBOLS", "purchase": 2}, "0:2", {}) == "OBOLS, purchase 2"
    rule = {"from": "StatueRepo", "key": "statue", "format": "{name} Statue"}
    export: dict[str, Json] = {"Item/StatueRepo": {"0": {"name": "Power"}}}
    assert _named(rule, {"statue": 0}, "0", export) == "Power Statue"
    assert _named("{missing}", {"name": "x"}, "0", {}) == ""


def test_the_data_page_holds_gameplay_only_and_leaves_held_repositories_out() -> None:
    def page(slug: str) -> Page:
        return Page(kind="data", slug=slug, title=slug, category="World 5/Sailing/Artifacts",
                    rows=[RowLine(kind="changed", title="a", key="a", fields=(FieldLine("Cost", "1", "2"),))])

    def repo(slug: str) -> RepoDiff:
        return RepoDiff(name=slug, changed=[RowChange("a", (FieldChange("cost", 1, 2),))], rows={"a": {"cost": 2}})

    slugs = ["SailingArtifactRepo", "GamingBoxRepo", "GamingSuperbitRepo"]
    pages = PatchPages("1.22", "1.23", data=[page(one) for one in slugs])
    diff = ExportDiff("1.22", "1.23", repos=[repo(one) for one in slugs])
    built = data_page(pages, diff, {"GamingSuperbitRepo": "builds no rows on 1.23"})
    assert built.page["areas"] == [{"name": "World 5", "systems": [{"name": "Sailing", "subsystems": [{
        "name": "Artifacts",
        "tables": [{
            "name": "SailingArtifactRepo",
            "table": "SailingArtifactRepo",
            "place": ["World 5", "Sailing", "Artifacts"],
            "repository": "SailingArtifactRepo",
            "changed": [{"name": "a", "key": "a", "fields": [
                {"label": "Cost", "before": "{{Numdisplay|1}}", "after": "{{Numdisplay|2}}"}
            ]}],
        }],
    }]}]}]
    assert built.held == {"GamingSuperbitRepo": "builds no rows on 1.23"}


def test_a_row_carries_its_picture_where_the_wiki_holds_one() -> None:
    from idleonwikibot.views.picture_index import PictureIndex

    line = RowLine(kind="added", title="Moai Head", key="0", fields=(FieldLine("Bonus", ABSENT, "x"),))
    page = Page(kind="data", slug="SailingArtifactRepo", title="Sailing Artifact", rows=[line])
    repo = RepoDiff(name="SailingArtifactRepo", rows={"0": {"name": "Moai Head"}})
    export: dict[str, Json] = {"Worlds/5/SailingArtifactRepo": {"0": {"name": "Moai Head"}}}
    drawn = system(page, repo, set(), export, PictureIndex({"SailingArtifactRepo": {"0": {"file": "Moai Head.png"}}}))
    assert drawn is not None
    assert objects(drawn["new"])[0]["picture"] == "Moai Head.png"


def test_tables_nest_by_place_and_what_the_build_brings_is_marked() -> None:
    def page(slug: str) -> Page:
        return Page(kind="data", slug=slug, title=slug, category="",
                    rows=[RowLine(kind="added", title="a", key="a", fields=(FieldLine("Cost", ABSENT, "2"),))])

    slugs = ["JadeEmporiumUpgrade", "ClamworksPromotionRepo", "ClamworksScurgeUpgrade", "SneakingItemRepo"]
    pages = PatchPages("1.22", "1.23", data=[page(one) for one in slugs])
    diff = ExportDiff("1.22", "1.23", repos=[RepoDiff(name=one, added=["a"], rows={"a": {"cost": 2}}) for one in slugs])
    existed = places_with_rows({"ClamworksPromotionRepo": 3, "SneakingItemRepo": 1})
    built = data_page(pages, diff, {}, arrived=frozenset({"ClamworksScurgeUpgrade"}), existed=existed)
    drawn = {area["name"]: area["systems"] for area in built.page["areas"]}
    sneaking, = drawn["World 6"]
    assert sneaking["name"] == "Sneaking" and "arrived" not in sneaking
    assert [one["table"] for one in sneaking["tables"]] == ["SneakingItemRepo"]
    assert [(one["name"], one.get("arrived", False)) for one in sneaking["subsystems"]] == [("Jade Emporium", True)]
    clamworks, = drawn["World 7"]
    assert "arrived" not in clamworks
    assert [(one["table"], one.get("arrived", False)) for one in clamworks["tables"]] == [
        ("ClamworksScurgeUpgrade", True), ("ClamworksPromotionRepo", False)
    ]


def test_a_field_repeating_the_rows_name_is_dropped() -> None:
    drawn = _system((FieldLine("Name", ABSENT, "Moai Head"), FieldLine("Bonus", ABSENT, "x")), {"name": "Moai Head"})
    assert objects(drawn["new"])[0]["fields"] == [{"label": "Bonus", "after": "x"}]


def test_a_name_rule_naming_an_empty_field_gives_way_to_the_next() -> None:
    # An order position pointing at an upgrade the game does not hold yet.
    rule = ["{upgrade}", "Upgrade {upgradeIndex}"]
    assert _named(rule, {"upgrade": None, "upgradeIndex": 53}, "50", {}) == "Upgrade 53"
    assert _named(rule, {"upgrade": "MSA Expander I", "upgradeIndex": 12}, "1", {}) == "MSA Expander I"


def test_a_row_headed_by_its_key_takes_its_own_name() -> None:
    line = RowLine(kind="added", title="NjSym3", key="NjSym3", fields=(FieldLine("Kind", ABSENT, "symbol"),))
    page = Page(kind="data", slug="SneakingItemRepo", title="Sneaking Item", rows=[line])
    drawn = system(page, RepoDiff(name="SneakingItemRepo", rows={"NjSym3": {"name": "Supra Symbol"}}), set())
    assert drawn is not None
    assert objects(drawn["new"])[0]["name"] == "Supra Symbol"


def test_a_placeholder_old_value_is_not_shown_as_a_value() -> None:
    drawn = _system((FieldLine("Bonus", "+{% who knows", "+{% Lumi Gains"), FieldLine("Map", "fillername", "Molten Edge")), {})
    assert objects(drawn["new"])[0]["fields"] == [
        {"label": "Bonus", "after": "+x% Lumi Gains"},
        {"label": "Map", "after": "Molten Edge"},
    ]


def test_game_text_has_its_breaks_drawn_and_readouts_cut() -> None:
    drawn = _system((FieldLine("Description", ABSENT, "Get a }x multi! @ Total Bonus:$x"),), {})
    assert objects(drawn["new"])[0]["fields"] == [{"label": "Description", "after": "Get a xx multi!"}]
    drawn = _system((FieldLine("Description", ABSENT, "Each_Gold_Vial @@ gives more"),), {})
    assert objects(drawn["new"])[0]["fields"] == [{"label": "Description", "after": "Each Gold Vial<br>gives more"}]


def test_a_bonus_a_level_fills_the_mark_where_the_row_has_no_curve() -> None:
    assert filled("}x pearl value", {"bonusPerLevel": 50}) == "{1 + 0.5 per level}x pearl value"


def test_an_item_named_by_its_id_is_drawn_as_the_item() -> None:
    class Named:
        def item_name(self, internal: str) -> str:
            return {"GemQ20": "Insta Operation"}.get(internal, internal)

    line = RowLine(kind="added", title="x", key="0", fields=(FieldLine("Item", ABSENT, "GemQ20"),))
    page = Page(kind="data", slug="GemShopItemRepo", title="Gem Shop Item", rows=[line])
    drawn = system(page, RepoDiff(name="GemShopItemRepo", rows={"0": {}}), set(), names=Named())  # type: ignore[arg-type]
    assert drawn is not None
    assert objects(drawn["new"])[0]["fields"] == [{"label": "Item", "after": "{{ItemDisplay|Insta Operation}}"}]


def test_a_fill_rule_says_what_a_names_mark_stands_for() -> None:
    rule: dict[str, Json] = {"fill": "{base} (+{step} each time)"}
    row: Json = {"base": 4000, "step": 2000}
    assert _marked_by(rule, "Reach a Total Account LV of {", row, "0") == "Reach a Total Account LV of 4000 (+2000 each time)"
    assert _marked_by({}, "Reach a Total Account LV of {", row, "0") == "Reach a Total Account LV of {"


def test_a_fact_the_older_code_lacks_is_new_code_and_does_not_hold() -> None:
    problem = {"LegendTalentRepo": ["LegendTalentRepo: legend_talent_names is not in _customblocks; ..."]}
    rows = {"LegendTalentRepo": 40}
    lacking = changelog_page_held(["LegendTalentRepo"], problem, {}, rows, rows, "1.22", "1.23", old_lacks=lambda fact: True)
    present = changelog_page_held(["LegendTalentRepo"], problem, {}, rows, rows, "1.22", "1.23", old_lacks=lambda fact: False)
    assert lacking == ({}, {})
    assert present[1]["LegendTalentRepo"].old.startswith("1.22: ")


def test_a_fact_is_absent_from_code_holding_none_of_its_anchors() -> None:
    from idleonwikibot.facts._core.registry import absent_from

    assert absent_from("legend_talent_names", b"var a = 1;")
    assert not absent_from("legend_talent_names", b'x = "Minehead_My_Beloved";')
    assert not absent_from("no_such_fact", b"")


def test_a_combined_repository_is_held_by_its_sources_problems() -> None:
    problem = {"ClamworksFillRepo": ["ClamworksFillRepo: clamworks_fills is not in _customblocks; "
                                     "the extract stage could not read it from this build's code"]}
    rows = {"ClamworksUpgrade": 9}
    _, unread = changelog_page_held(["ClamworksUpgrade"], problem, {}, rows, rows, "1.22", "1.23", old_lacks=lambda fact: False)
    assert "clamworks_fills" in unread["ClamworksUpgrade"].old


def test_a_split_build_sends_its_contents_and_one_page_per_area(tmp_path: Path) -> None:
    write(tmp_path, Built(page={"areas": []}, held={}, undecided=[], tables=0))
    assert [title for title, _ in written(tmp_path, "1.05")] == [data_title("1.05"), page_title("1.05")]
    split(tmp_path, ["World 7", "Items"])
    sent = dict(written(tmp_path, "1.05"))
    assert sent[page_title("1.05")].strip() == "{{#invoke:Changelog|build|1.05|areas=pages}}"
    assert sent["Changelog/1.05/Areas/Items"].strip() == "{{#invoke:Changelog|build|1.05|area=Items}}"
    write(tmp_path, Built(page={"areas": []}, held={}, undecided=[], tables=0))
    assert len(written(tmp_path, "1.05")) == 2


def test_an_early_access_build_is_titled_ea() -> None:
    assert page_title("O2.35") == "Changelog/EA2.35"
    assert data_title("2021-04-02") == "Module:Changelog/EA 2021-04-02/data.json"
    assert page_text("O2.41").strip() == "{{#invoke:Changelog|build|EA2.41}}"
    assert page_title("1.20d") == "Changelog/1.20d"


def test_a_table_the_older_build_could_not_build_is_held_not_new() -> None:
    problem = {"CardRepo": ["CardRepo: could not be built on this build: KeyError: 'x'"]}
    held, unread = changelog_page_held(["CardRepo"], problem, {}, {}, {"CardRepo": 4}, "O1.57", "O1.81")
    assert "could not be built" in held["CardRepo"] and not unread


def test_an_area_past_the_cap_sends_a_page_per_system_and_parts(tmp_path: Path) -> None:
    write(tmp_path, Built(page={"areas": []}, held={}, undecided=[], tables=0))
    split(tmp_path, ["Items", "NPCs"], {"NPCs": {"Npc": 4, "Main Quest": 1}})
    sent = dict(written(tmp_path, "2023-04-01"))
    base = "Changelog/EA 2023-04-01/Areas/NPCs"
    assert sent[base].strip().endswith("|area=NPCs|systems=pages}}")
    assert sent[f"{base}/Npc"].strip().endswith("|system=Npc|parts=4}}")
    assert sent[f"{base}/Npc/4"].strip().endswith("|system=Npc|part=4}}")
    assert f"{base}/Main Quest/1" not in sent and f"{base}/Main Quest" in sent
    assert sent["Changelog/EA 2023-04-01/Areas/Items"].strip().endswith("|area=Items}}")


def test_an_areas_units_are_its_systems_or_its_own_tables() -> None:
    thirty: list[Json] = [1] * 30
    eighty: list[Json] = [1] * 80
    area: dict[str, Json] = {"name": "Items", "systems": [{"name": "Items", "tables": [{"name": "Item", "changed": thirty}]}]}
    assert units_of(area) == [("Item", 30)]
    area = {"name": "NPCs", "systems": [{"name": "Npc", "tables": [{"name": "Npc", "new": eighty}]}]}
    assert units_of(area) == [("Npc", 80)]


def _diff(*fields: FieldChange) -> ExportDiff:
    return ExportDiff("1.22", "1.23", [RepoDiff(name="CardRepo", changed=[RowChange("a", fields)])])


@pytest.mark.parametrize("unread", [Unread(old="1.22: x"), Unread(new="1.23: x")])
def test_a_value_a_build_could_not_read_is_neither_added_removed_nor_changed(unread: Unread) -> None:
    lost = (None, 100) if unread.old else (100, None)
    curve: tuple[Json, Json] = {"per": 2, "most": lost[0]}, {"per": 3, "most": lost[1]}
    kept, held = without_unread(_diff(FieldChange("most", *lost), FieldChange("curve", *curve), FieldChange("cost", 1, 0)),
                                {"CardRepo": unread})
    assert not held
    assert [(one.field, one.before, one.after) for one in kept.repos[0].changed[0].fields] == [
        ("curve", {"per": 2}, {"per": 3}), ("cost", 1, 0)]


def test_a_row_left_with_no_read_change_is_not_drawn() -> None:
    kept, _ = without_unread(_diff(FieldChange("most", MISSING, 100)), {"CardRepo": Unread(old="1.22: x")})
    assert kept.repos[0].changed == []


def test_a_table_whose_row_names_were_not_read_is_held() -> None:
    _, held = without_unread(_diff(FieldChange("name", None, "Frog")), {"CardRepo": Unread(old="1.22: x")})
    assert held == {"CardRepo": "row names not read: 1.22: x"}


@pytest.mark.parametrize(("unread", "added", "removed"), [
    (Unread(old="1.22: cost_rule refused a read: `ze` is not bound"), [], ["b"]),
    (Unread(new="1.23: cost_rule refused a read: `ze` is not bound"), ["a"], []),
    (Unread(old="1.22: coral_rules is not in _customblocks"), ["a"], ["b"]),
])
def test_a_row_missing_where_rows_were_refused_is_not_new_or_removed(
    unread: Unread, added: list[str], removed: list[str]
) -> None:
    diff = ExportDiff("1.22", "1.23", [RepoDiff(name="CardRepo", added=["a"], removed=["b"])])
    kept, _ = without_unread(diff, {"CardRepo": unread})
    assert (kept.repos[0].added, kept.repos[0].removed) == (added, removed)


def test_a_table_the_older_build_could_not_parse_has_no_new_rows() -> None:
    short = "Owlz row 0: OrionUpgrade expects a row of at least 7 column(s), got 6"
    found, unread = changelog_page_held(["CardRepo"], {"CardRepo": [short]}, {}, {}, {"CardRepo": 9}, "0.2.1", "0.2.1a")
    diff = ExportDiff("0.2.1", "0.2.1a", [RepoDiff(name="CardRepo", added=["a"])])
    assert not found and without_unread(diff, unread)[0].repos[0].added == []


def test_a_row_removed_and_added_under_another_name_is_one_row_renamed() -> None:
    held: dict[str, Json] = {"rank": 1, "bonus": "a", "cost": 2, "level": 3}
    diff = RepoDiff(name="CardRepo", added=["New", "Other"], removed=["Old"], order=["New", "Other", "Old"],
                    rows={"New": {"name": "New", **held}, "Old": {"name": "Old", **held},
                          "Other": {"name": "Other", **held, "rank": 2}})
    out = renamed_rows(diff)
    assert (out.added, out.removed, list(out.rows)) == (["Other"], [], ["New", "Other"])
    assert out.changed == [RowChange("New", (FieldChange("name", "Old", "New"),))]


@pytest.mark.parametrize(("said", "linked"), [("Old Glove", "New Sabre"), ("Old Mitt", "Old Mitt")])
def test_a_row_never_links_the_item_that_now_holds_its_name(said: str, linked: str) -> None:
    index = PictureIndex({"ItemRepo": {"E1": {"item": "Old Glove"}, "F1": {"item": "New Sabre"}}})
    assert own_page(f"{{{{ItemDisplay|{said}}}}}", "ItemRepo", "F1", index) == f"{{{{ItemDisplay|{linked}}}}}"
