"""Changed pages only: what a build read, which pages a change reaches, the diff shown before a send."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from idleonwikibot.core.cli import wiki_update
from idleonwikibot.core.wiki import (
    data_pages,
    handover,
    reads_map,
    shared_names,
    update_checks,
    update_plan,
)
from idleonwikibot.core.wiki.data_page import JSON_MODEL, DataPage
from idleonwikibot.core.wiki.read_client import Revision
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.reads import Reads, note_fact, note_section, recording
from idleonwikibot.repos._core.version import Version
from tests.test_repo_base import Consumer, SpelunkingUpgradeRepo


@pytest.fixture(autouse=True)
def _no_renamed_items(monkeypatch: pytest.MonkeyPatch) -> None:
    """The fake sources here hold no item names to check pages against."""
    monkeypatch.setattr(shared_names, "renamed", lambda _source: {})


@pytest.fixture
def version(tmp_path: Path) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "Upgrades.json").write_text(json.dumps([["First_One", "500"], ["Second_One", "700"]]), encoding="utf-8")
    return Version("1.00", tmp_path)


# ----------------------------------------------------------------------
# the recorder


def test_nothing_is_recorded_outside_a_recorder() -> None:
    note_section("Anything")
    note_fact("anything", False)


def test_a_fact_missing_once_is_missing() -> None:
    reads = Reads()
    with recording(reads):
        note_fact("rule", True)
        note_fact("rule", False)
    assert reads.facts == {"rule": False}


def test_a_page_records_its_repositories_and_each_repository_its_own_sections(version: Version) -> None:
    loader = Loader(version)
    page = Reads()
    with recording(page):
        loader.get(Consumer)
    assert page.repositories == {"Consumer"}, "a page records what it asked for; the rest is beneath the repository"
    assert page.sections == set(), "a repository's sections belong to the repository"
    assert loader.repo_reads["SpelunkingUpgradeRepo"].sections == {"Upgrades"}
    assert loader.repo_reads["Consumer"].repositories == {"SpelunkingUpgradeRepo"}


def test_a_repository_built_earlier_is_still_recorded_for_the_next_page(version: Version) -> None:
    loader = Loader(version)
    loader.get(SpelunkingUpgradeRepo)
    again = Reads()
    with recording(again):
        loader.get(SpelunkingUpgradeRepo)
    assert again.repositories == {"SpelunkingUpgradeRepo"}


# ----------------------------------------------------------------------
# the map


def _map() -> reads_map.ReadsMap:
    here = "idleonwikibot.core.wiki.data_page"
    return reads_map.ReadsMap(
        framework=reads_map.framework_hash(),
        overrides=reads_map.overrides_hash(),
        modules={"Module:A/data.json": here, "Module:B/data.json": here},
        hashes={here: reads_map.module_hash(here)},
        pages={
            "Module:A/data.json": Reads({"RepoA"}, set(), {}),
            "Module:B/data.json": Reads({"RepoB"}, {"DirectSection"}, {"direct_fact": True}),
        },
        repositories={
            "RepoA": Reads({"Deep"}, {"S1"}, {"rule_a": True}),
            "Deep": Reads(set(), {"S2"}, {"rule_deep": False}),
            "RepoB": Reads(),
        },
        synced={"Module:A/data.json": "x", "Module:B/data.json": "y"},
    )


def test_a_pages_reads_are_followed_through_its_repositories() -> None:
    deep = _map().closure("Module:A/data.json")
    assert deep.repositories == {"RepoA", "Deep"}
    assert deep.sections == {"S1", "S2"}
    assert deep.facts == {"rule_a": True, "rule_deep": False}


def test_only_the_pages_reading_a_changed_repository_are_built() -> None:
    titles = ["Module:A/data.json", "Module:B/data.json"]
    why = reads_map.must_build(_map(), titles, reads_map.Changed(frozenset({"Deep"}), frozenset()))
    assert list(why) == ["Module:A/data.json"]
    assert "Deep" in why["Module:A/data.json"]


def test_a_changed_fact_or_a_directly_read_section_reaches_its_page() -> None:
    titles = ["Module:A/data.json", "Module:B/data.json"]
    by_fact = reads_map.must_build(_map(), titles, reads_map.Changed(frozenset(), frozenset({"rule_a"})))
    by_section = reads_map.must_build(
        _map(), titles, reads_map.Changed(frozenset(), frozenset(), frozenset({"DirectSection"}))
    )
    assert list(by_fact) == ["Module:A/data.json"]
    assert list(by_section) == ["Module:B/data.json"]


def test_nothing_changed_builds_nothing() -> None:
    titles = ["Module:A/data.json", "Module:B/data.json"]
    assert reads_map.must_build(_map(), titles, reads_map.Changed(frozenset(), frozenset())) == {}


def test_a_page_the_map_lacks_or_never_confirmed_is_built() -> None:
    map_ = _map()
    del map_.synced["Module:B/data.json"]
    why = reads_map.must_build(
        map_, ["Module:A/data.json", "Module:B/data.json", "Module:C/data.json"], reads_map.Changed(frozenset(), frozenset())
    )
    assert set(why) == {"Module:B/data.json", "Module:C/data.json"}


def test_a_changed_module_rebuilds_its_pages() -> None:
    map_ = _map()
    map_.hashes["idleonwikibot.core.wiki.data_page"] = "other"
    why = reads_map.must_build(map_, ["Module:A/data.json"], reads_map.Changed(frozenset(), frozenset()))
    assert "own code" in why["Module:A/data.json"]


def test_a_changed_repository_module_rebuilds_the_pages_reading_it() -> None:
    map_ = _map()
    map_.repository_modules["Deep"] = "idleonwikibot.core.wiki.data_page"
    map_.hashes["idleonwikibot.core.wiki.data_page"] = "other"
    map_.modules.clear()
    why = reads_map.must_build(map_, ["Module:A/data.json", "Module:B/data.json"], reads_map.Changed(frozenset(), frozenset()))
    assert list(why) == ["Module:A/data.json"]
    assert "Deep" in why["Module:A/data.json"]


def test_shared_code_or_overrides_that_differ_rebuild_every_page() -> None:
    map_ = _map()
    assert reads_map.stale_everywhere(map_) is None
    map_.framework = "other"
    assert "page-writing code" in str(reads_map.stale_everywhere(map_))
    map_.framework = reads_map.framework_hash()
    map_.overrides = "other"
    assert "overrides" in str(reads_map.stale_everywhere(map_))


def test_the_map_survives_being_saved(tmp_path: Path) -> None:
    map_ = _map()
    reads_map.save(map_, tmp_path)
    assert reads_map.load(tmp_path) == map_
    assert reads_map.load(tmp_path / "nowhere") is None


def test_a_rebuilt_page_loses_its_confirmation_until_it_is_confirmed_again() -> None:
    old = _map()
    new = reads_map.ReadsMap(pages={"Module:A/data.json": Reads({"RepoA"})})
    merged = old.merged(new)
    assert "Module:A/data.json" not in merged.synced
    assert "Module:B/data.json" in merged.synced


def test_the_facts_a_page_reads_that_the_build_lacks_are_named() -> None:
    assert reads_map.broken_facts(_map().closure("Module:A/data.json")) == ["rule_deep"]


def test_a_builders_page_is_named_by_the_literal_in_its_module() -> None:
    from idleonwikibot.subjects.enemies import enemy

    assert reads_map.builder_title(enemy.enemy_data) == "Module:Enemy/data.json"


# ----------------------------------------------------------------------
# building page by page


class _Good:
    on_request = False

    def __init__(self, source: Any, version: str) -> None:
        self.source = source

    @classmethod
    def title(cls) -> str:
        return "Module:Good/data.json"

    def page(self) -> DataPage:
        self.source.loader.get(SpelunkingUpgradeRepo)
        return DataPage(self.title(), "{}\n", JSON_MODEL, "Good-data.json")


class _Bad(_Good):
    @classmethod
    def title(cls) -> str:
        return "Module:Bad/data.json"

    def page(self) -> DataPage:
        raise AssertionError("the tiny_cog_roll code fact is missing")


@pytest.fixture
def two_subjects(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(data_pages, "BUILDERS", ())
    monkeypatch.setattr(data_pages, "declared", lambda: [_Bad, _Good])


def test_one_subject_that_cannot_be_built_does_not_stop_another(two_subjects: None, version: Version) -> None:
    source = SimpleNamespace(loader=Loader(version))
    built = data_pages.build_each(source, "1.00")  # type: ignore[arg-type]
    assert [one.title for one in built.pages] == ["Module:Good/data.json"]
    assert list(built.refused) == ["Module:Bad/data.json"]
    assert "tiny_cog_roll" in built.refused["Module:Bad/data.json"]
    assert built.reads.pages["Module:Good/data.json"].repositories == {"SpelunkingUpgradeRepo"}
    assert built.reads.repositories["SpelunkingUpgradeRepo"].sections == {"Upgrades"}


def test_only_builds_just_the_pages_it_names(two_subjects: None, version: Version) -> None:
    source = SimpleNamespace(loader=Loader(version))
    built = data_pages.build_each(source, "1.00", only="good")  # type: ignore[arg-type]
    assert [one.title for one in built.pages] == ["Module:Good/data.json"]
    assert built.refused == {}, "a subject --only does not name is not built, so it cannot refuse"


def test_titles_name_the_pages_to_build(two_subjects: None, version: Version) -> None:
    source = SimpleNamespace(loader=Loader(version))
    built = data_pages.build_each(source, "1.00", titles={"Module:Bad/data.json"})  # type: ignore[arg-type]
    assert built.pages == [] and list(built.refused) == ["Module:Bad/data.json"]


def test_a_page_reading_a_fact_the_build_lacks_is_listed(version: Version, monkeypatch: pytest.MonkeyPatch) -> None:
    class Reader(_Good):
        def page(self) -> DataPage:
            note_fact("lost_rule", False)
            return super().page()

    monkeypatch.setattr(data_pages, "BUILDERS", ())
    monkeypatch.setattr(data_pages, "declared", lambda: [Reader])
    built = data_pages.build_each(SimpleNamespace(loader=Loader(version)), "1.00")  # type: ignore[arg-type]
    assert built.broken == {"Module:Good/data.json": ["lost_rule"]}


# ----------------------------------------------------------------------
# which readers a send checks


def _read(texts: dict[str, str]) -> Any:
    return lambda pages: {page: texts.get(page) for page in pages}


OLD_TABLE = json.dumps(
    {"_tables": {"plates": {"rows": [{"name": "A", "v": 1}, {"name": "B", "v": 1}]}, "other": {"rows": [{"name": "Z", "v": 1}]}}}
)


def test_a_declared_tables_change_reaches_only_the_articles_drawing_it() -> None:
    new = OLD_TABLE.replace('"name": "A", "v": 1', '"name": "A", "v": 2')
    texts = {"Cooking": "{{#invoke:Cooking|plates}}", "Gems": "{{#invoke:Cooking|other}}", "Unrelated": "no table"}
    picked = update_checks.affected(["Cooking", "Gems", "Unrelated"], OLD_TABLE, new, {}, _read(texts))
    assert picked == ["Cooking"]


def test_a_top_level_lists_change_reaches_the_pages_quoting_the_changed_row() -> None:
    old = '{"items": [{"internalName": "A1", "name": "Alpha"}, {"internalName": "B1", "name": "Beta"}]}'
    new = old.replace("Alpha", "Omega")
    names = {"A1": "Alpha", "B1": "Beta"}
    texts = {"Quest": "Bring {{ItemDisplay|Omega}} to Bob", "Other": "Nothing here", "Blank": ""}
    picked = update_checks.affected(["Alpha", "Beta", "Omega", "Quest", "Other", "Blank"], old, new, names, _read(texts))
    assert picked == ["Alpha", "Blank", "Omega", "Quest"], "Beta shows a row that did not change; a page it cannot read is kept"


def test_no_untouched_page_is_sampled() -> None:
    old = '{"items": [{"internalName": "A1", "name": "Alpha", "p": 1}]}'
    new = old.replace('"p": 1', '"p": 2')
    names = {f"I{n}": f"Item {n}" for n in range(500)} | {"A1": "Alpha"}
    assert update_checks.affected([*names.values()], old, new, names, _read({})) == ["Alpha"]


# ----------------------------------------------------------------------
# the diff shown before a send


def test_each_table_reports_its_rows_added_removed_and_changed() -> None:
    new = json.dumps(
        {"_tables": {"plates": {"rows": [{"name": "A", "v": 2}, {"name": "C", "v": 1}]}, "other": {"rows": [{"name": "Z", "v": 1}]}}}
    )
    [one] = update_checks.table_changes(OLD_TABLE, new)
    assert (one.name, one.before, one.after) == ("table:plates", 2, 2)
    assert (one.added, one.removed, one.changed) == (("C",), ("B",), ("A",))
    assert update_checks.describe([one])[0].startswith("table:plates: 2 -> 2 rows; 1 added (C); 1 removed (B); 1 changed (A)")


def test_a_row_that_only_moved_is_no_change() -> None:
    swapped = json.dumps(
        {"_tables": {"plates": {"rows": [{"name": "B", "v": 1}, {"name": "A", "v": 1}]}, "other": {"rows": [{"name": "Z", "v": 1}]}}}
    )
    assert update_checks.table_changes(OLD_TABLE, swapped) == []


def test_a_change_where_nothing_it_reads_changed_is_flagged() -> None:
    changes = update_checks.table_changes(OLD_TABLE, OLD_TABLE.replace('"name": "Z", "v": 1', '"name": "Z", "v": 5'))
    assert update_checks.flags(changes, expected=True) == []
    assert "nothing it reads changed" in update_checks.flags(changes, expected=False)[0]


def test_a_table_losing_half_its_rows_is_flagged_whatever_changed() -> None:
    rows = [{"name": f"R{n}", "v": 1} for n in range(160)]
    old = json.dumps({"_tables": {"plates": {"rows": rows}}})
    new = json.dumps({"_tables": {"plates": {"rows": rows[:1]}}})
    [flag] = update_checks.flags(update_checks.table_changes(old, new), expected=True)
    assert "160 rows fall to 1" in flag


# ----------------------------------------------------------------------
# the send holds a page that read a missing fact


def _entry(title: str) -> update_plan.Entry:
    page = DataPage(title, "{}\n", JSON_MODEL, "x.json")
    return update_plan.Entry(page, update_plan.State.CHANGED, Revision(1, "Bot", "{}"), "x")


def test_a_page_that_read_a_missing_fact_is_held_and_names_it() -> None:
    run = SimpleNamespace(built=SimpleNamespace(broken={"Module:A/data.json": ["coral_rules"]}))
    held = wiki_update._hold_missing_facts(run, [_entry("Module:A/data.json"), _entry("Module:B/data.json")], ())  # type: ignore[arg-type]
    assert [one.state for one in held] == [update_plan.State.FACT_MISSING, update_plan.State.CHANGED]
    assert "coral_rules" in held[0].note
    assert update_plan.State.FACT_MISSING not in update_plan.SENDS


def test_a_page_accepted_without_its_fact_is_sent() -> None:
    run = SimpleNamespace(built=SimpleNamespace(broken={"Module:A/data.json": ["coral_rules"]}))
    held = wiki_update._hold_missing_facts(run, [_entry("Module:A/data.json")], ("Module:A/data.json",))  # type: ignore[arg-type]
    assert held[0].state is update_plan.State.CHANGED



# ----------------------------------------------------------------------
# wiki/ refuses an article or a generated data page when it is written


def _folder(tmp_path: Path) -> Path:
    (tmp_path / "_pages.json").write_text("[]\n", encoding="utf-8")
    return tmp_path


def test_an_article_is_refused_when_it_is_written(tmp_path: Path) -> None:
    with pytest.raises(handover.NotHandedOver, match="never written from here"):
        handover.save_local("Cooking", "text", _folder(tmp_path))
    assert list(tmp_path.glob("*.wiki")) == []


def test_a_generated_data_page_is_refused_when_it_is_written(tmp_path: Path) -> None:
    with pytest.raises(handover.NotHandedOver, match="generates every run"):
        handover.save_local("Module:Cooking/data.json", "{}", _folder(tmp_path))


def test_a_handed_over_page_is_kept_with_its_manifest_entry(tmp_path: Path) -> None:
    folder = _folder(tmp_path)
    path = handover.save_local("Template:CookingStore", "x", folder)
    assert path.name == "Template_CookingStore.wiki"
    assert handover.save_local("Module:Cooking", "y", folder).name == "Module_Cooking.lua"
    assert [one.title for one in handover.read(folder)] == ["Module:Cooking", "Template:CookingStore"]
    assert handover.strays(folder) == []
    handover.save_local("Template:CookingStore", "z", folder)
    kept = json.loads((folder / "_pages.json").read_text(encoding="utf-8"))
    assert kept.count({"title": "Template:CookingStore", "file": path.name}) == 1


def test_a_module_doc_is_wikitext_and_the_manifest_keeps_its_layout(tmp_path: Path) -> None:
    folder = _folder(tmp_path)
    assert handover.save_local("Module:Cooking/doc", "x", folder).name == "Module_Cooking_doc.wiki"
    kept = (folder / "_pages.json").read_text(encoding="utf-8")
    assert kept == json.dumps(json.loads(kept), indent=1, ensure_ascii=False, sort_keys=True) + "\n"


def test_a_stray_file_is_named_by_the_folder_check(tmp_path: Path) -> None:
    folder = _folder(tmp_path)
    (folder / "Cooking-data.json").write_text("{}", encoding="utf-8")
    assert handover.strays(folder) == ["Cooking-data.json: no title in _pages.json"]


def test_the_real_folder_holds_only_handed_over_pages() -> None:
    assert handover.strays() == []


# ----------------------------------------------------------------------
# a missing fact skips its own page


def test_needs_returns_a_held_value_and_refuses_a_missing_one() -> None:
    from idleonwikibot.core.wiki.subject import FactMissing, needs

    assert needs([1], "the rule") == [1]
    gone: Any
    for gone in (None, [], {}):
        with pytest.raises(FactMissing, match="the rule is missing from this build"):
            needs(gone, "the rule")


def test_a_page_whose_fact_is_missing_is_refused_by_name_and_another_still_builds(
    version: Version, monkeypatch: pytest.MonkeyPatch
) -> None:
    from idleonwikibot.core.wiki.subject import FactMissing

    class Lacking(_Bad):
        def page(self) -> DataPage:
            raise FactMissing("the tiny_cog_roll code fact is missing from this build: run extract --facts-only")

    monkeypatch.setattr(data_pages, "BUILDERS", ())
    monkeypatch.setattr(data_pages, "declared", lambda: [Lacking, _Good])
    built = data_pages.build_each(SimpleNamespace(loader=Loader(version)), "1.00")  # type: ignore[arg-type]
    assert [one.title for one in built.pages] == ["Module:Good/data.json"]
    assert built.refused["Module:Bad/data.json"].startswith("fact missing: the tiny_cog_roll code fact")
