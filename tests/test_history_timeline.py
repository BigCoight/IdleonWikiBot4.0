"""``Module:History``: a heading only over more than one thing, and the timeline each kind of article draws."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import lua_modules
import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.history.pages import bucket

SAMPLES = Path(__file__).parent / "fixtures" / "history"

#: Prints a tree after ``p.slim``, a line a change or a heading, indented under its heading.
PROBE = """
local function lines(tree, depth, out)
	local function said(one)
		return (one.by_hand and 'editor ' or '') .. one.kind .. ' ' .. (one.row and one.row .. ' | ' or '') .. (one.label or '')
	end
	for _, one in ipairs(tree.items) do
		table.insert(out, ('  '):rep(depth) .. said(one))
	end
	for _, kid in ipairs(tree.kids) do
		table.insert(out, ('  '):rep(depth) .. '# ' .. kid.name)
		lines(kid, depth + 1, out)
	end
	for _, one in ipairs(tree.entries) do
		table.insert(out, ('  '):rep(depth) .. said(one))
	end
	return out
end
return { slim = function(frame)
	local History = require('Module:History')
	local build = mw.loadJsonData('build')
	return table.concat(lines(History.slim(History.tree(build, frame.args[1] ~= '')), 0, {}), '\\n')
end }
"""


@pytest.fixture(autouse=True)
def _runner(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The module mirror beside :data:`PROBE`, and the wiki's MD5, which the stand-in library lacks."""
    pytest.importorskip("lupa.lua51", reason="Lua 5.1 comes from lupa (requirements-dev.txt)")
    library = tmp_path / "fixtures" / "lua" / "mw.lua"
    library.parent.mkdir(parents=True)
    hashes = {name: bucket(*name.split(":", 1)) for name in _entities()}
    library.write_text(
        (lua_modules.HERE / "fixtures" / "lua" / "mw.lua").read_text(encoding="utf-8")
        + f"\nmw.hash = {{ hashValue = function(_, text) return ({lua_modules.literal(dict(hashes))})[text] end }}\n",
        encoding="utf-8")
    shutil.copy(lua_modules.WIKI / "Module_History.lua", tmp_path)
    (tmp_path / "Module_Probe.lua").write_text(PROBE, encoding="utf-8")
    monkeypatch.setattr(lua_modules, "HERE", tmp_path)
    monkeypatch.setattr(lua_modules, "WIKI", tmp_path)


def _sample(name: str) -> dict[str, Json]:
    loaded: dict[str, Json] = json.loads((SAMPLES / name).read_text(encoding="utf-8"))
    return loaded


def _entities() -> dict[str, Json]:
    held = _sample("entities.json")["entities"]
    assert isinstance(held, dict)
    return held


def _drawn(kind: str, title: str, data: dict[str, Json] | None = None) -> str:
    if data is None:
        data = {f"Module:History/pages/{bucket(kind, title)}/data.json": {"entities": _entities()}}
    # Every published History has the systems' index; an entity's article asks it for its own.
    data.setdefault("Module:History/systems/data.json", {"articles": {}})
    return lua_modules.invoke("History", "history", {}, first=kind, title=title, data=data)


def _table(name: str, *place: str, **sides: Json) -> Json:
    return {"name": name, "table": name, "place": ["World 7", "Spelunking", *place], "repository": name, **sides}


def _changed(name: str, *labels: str) -> Json:
    return {"name": name, "key": name, "fields": [{"label": label, "before": "1", "after": "2"} for label in labels]}


def _slim(
    tables: list[Json], *, entity: str = "", sources: list[Json] | None = None, entries: list[Json] | None = None,
) -> list[str]:
    build: Json = {"build": "1.23", "tables": tables, "sources": sources or [], "entries": entries or []}
    return lua_modules.invoke("Probe", "slim", {}, first=entity, data={"build": build}).splitlines()


def test_one_change_in_a_table_is_one_row_named_by_its_path() -> None:
    assert _slim([_table("Upgrade", changed=[_changed("Pick", "Cost")])]) == ["changed Upgrade: Pick: Cost"]
    assert _slim([_table("Upgrade", "Shop", changed=[_changed("Pick", "Cost")])]) == ["changed Shop: Upgrade: Pick: Cost"]


def test_several_changes_in_a_table_share_its_heading() -> None:
    assert _slim([_table("Upgrade", changed=[_changed("Pick", "Cost", "Bonus")])]) == [
        "# Upgrade", "  changed Pick | Cost", "  changed Pick | Bonus"]


def test_a_table_with_one_subtable_changed_is_one_heading() -> None:
    rows: Json = [_changed("Pick", "Cost"), _changed("Lamp", "Cost")]
    assert _slim([_table("Upgrade", "Shop", changed=rows)]) == [
        "# Shop: Upgrade", "  changed Pick | Cost", "  changed Lamp | Cost"]


def test_several_subtables_nest_under_their_table() -> None:
    rows: Json = [_changed("Pick", "Cost"), _changed("Lamp", "Cost")]
    assert _slim([_table("Upgrade", "Shop", changed=rows), _table("Amber", "Shop", changed=[_changed("Red", "Cost")])]) == [
        "# Shop", "  changed Amber: Red: Cost", "  # Upgrade", "    changed Pick | Cost", "    changed Lamp | Cost"]


def test_new_rows_keep_their_table() -> None:
    assert _slim([_table("Upgrade", new=[{"name": "Pick", "key": "1", "fields": []}])]) == ["# Upgrade", "  new Pick | "]


def test_an_entitys_own_fields_have_no_heading_and_its_nested_ones_follow_the_rule() -> None:
    attacks: list[Json] = [{"label": "Fireball", "inside": [{"label": "Damage", "before": "29", "after": "50"}]}]
    row: Json = {"name": "Amarok", "key": "a", "fields": [{"label": "Health", "before": "1", "after": "2"}, *attacks]}
    own: Json = {"name": "Enemy", "table": "Enemy", "place": ["Enemies", "Enemies"], "repository": "EnemyRepo", "changed": [row]}
    assert _slim([own], entity="enemy") == ["changed Health", "changed Fireball: Damage"]


def test_sources_share_a_heading_only_with_their_own_kind() -> None:
    def source(kind: str, name: str) -> Json:
        return {"kind": kind, "name": name, "after": "1x"}

    assert _slim([], entity="item", sources=[source("Drop", "Frog"), source("Vendor", "Shop")]) == [
        "changed Drop: Frog", "changed Vendor: Shop"]
    assert _slim([], entity="item", sources=[source("Drop", "Frog"), source("Drop", "Bee"), source("Vendor", "Shop")]) == [
        "changed Vendor: Shop", "# Drop", "  changed Frog", "  changed Bee"]


@pytest.mark.parametrize("name", sorted(_entities()))
def test_an_entitys_article_draws_every_build(name: str) -> None:
    kind, title = name.split(":", 1)
    held = _entities()[name]
    assert isinstance(held, dict)
    builds = held["builds"]
    assert isinstance(builds, list)
    drawn = _drawn(kind, title)
    assert drawn.count('class="hs-build ') == len(builds)
    assert "'''Introduced'''" in drawn
    assert ("'''Last changed'''" in drawn) == bool(builds)


def test_what_changed_faces_what_it_was() -> None:
    drawn = _drawn("item", "Santa Hat")
    assert '<div class="hs-row"><div>Type</div><div class="hs-old">Helmet</div><div class="hs-new">Premium Helmet</div></div>' in drawn
    assert '<div>Item use: Giftmas Box</div><div class="hs-old">{{Numdisplay|1}}x</div><div></div>' in drawn
    assert "'''Introduced''' before [[Changelog/0.1.13|0.1.13]] <small>(before the Steam release)</small>" in drawn


def test_a_source_that_only_gained_terms_is_a_change_with_an_empty_cell() -> None:
    sources: Json = [{"kind": "Drop", "name": "Frog", "before": "", "after": "2x"}, {"kind": "Vendor", "name": "Shop", "after": "1x"}]
    held: Json = {"entities": {"item:Santa Hat": {"builds": [{"build": "1.23", "tables": [], "sources": sources}]}}}
    drawn = _drawn("item", "Santa Hat", {f"Module:History/pages/{bucket('item', 'Santa Hat')}/data.json": held})
    assert '<div>Drop: Frog</div><div class="hs-old"></div><div class="hs-new">2x</div>' in drawn
    assert '<div>Vendor: Shop</div><div></div><div class="hs-new">1x</div>' in drawn


def test_a_limited_special_says_its_periods() -> None:
    assert "0.2.41 · 0.2.02 to 0.2.03 · 0.1.81 to 0.1.85a" in _drawn("item", "Wealth Ring")


def test_a_title_with_no_history_draws_nothing() -> None:
    assert _drawn("item", "Santa Hat", {f"Module:History/pages/{bucket('item', 'Santa Hat')}/data.json": {"entities": {}}}) == ""


def _system(builds: list[Json]) -> dict[str, Json]:
    page: Json = {"history": {"introduced": {"build": "1.00", "date": "2025-11-06"}, "builds": builds}}
    return {"Module:History/systems/data.json": {"articles": {"Spelunking": ["World 7/Spelunking"]}},
            "Module:History/World 7/Spelunking/data.json": page}


def _builds(drawn: str) -> list[str]:
    """The builds down the timeline."""
    return [one.partition("|")[0] for one in drawn.split("<b>[[Changelog/")[1:]]


def _build(name: str, changes: int, table: str = "Upgrade") -> Json:
    rows: Json = [_changed(f"Row {at}", "Cost") for at in range(changes)]
    return {"build": name, "date": "2026-10-16", "tables": [_table(table, changed=rows)]}


def test_a_systems_article_draws_its_three_newest_builds_and_its_history_page_every_build() -> None:
    data = _system([_build("1.23", 2), _build("1.22", 2), _build("1.21", 2), _build("1.20", 2)])
    article, whole = _drawn("", "Spelunking", data), _drawn("", "Spelunking/History", data)
    assert _builds(article) == ["1.23", "1.22", "1.21"]
    assert "[[Spelunking/History|Every build]]" in article
    assert _builds(whole) == ["1.23", "1.22", "1.21", "1.20"]
    assert "Every build" not in whole


def test_the_newest_three_builds_are_open_and_those_past_the_fifth_behind_a_button() -> None:
    drawn = _drawn("", "Spelunking/History", _system([_build(f"1.{number}", 1) for number in range(23, 16, -1)]))
    shut = [one.startswith(" mw-collapsed") for one in drawn.split("hs-build mw-collapsible")[1:]]
    assert shut == [False, False, False, True, True, True, True]
    shown, behind = drawn.split('<div class="hs-rest mw-collapsible mw-collapsed">')
    assert _builds(shown) == ["1.23", "1.22", "1.21", "1.20", "1.19"]
    assert _builds(behind) == ["1.18", "1.17"]
    assert '<span class="hs-show">Show 2 more</span>' in behind


def test_five_builds_have_no_button() -> None:
    drawn = _drawn("", "Spelunking/History", _system([_build(f"1.{number}", 4) for number in range(23, 18, -1)]))
    assert "hs-rest" not in drawn
    assert '<div class="hs-sum">4 changed</div>' in drawn


def test_a_new_table_is_one_row_with_its_names_in_a_fold() -> None:
    new: Json = [{"name": name, "key": name, "fields": [{"label": "Cost", "after": "1"}]} for name in ("Pick", "Lamp")]
    build: Json = {"build": "1.23", "tables": [_table("Upgrade", arrived=True, new=new)]}
    drawn = _drawn("", "Spelunking", _system([build]))
    assert "<div>Upgrade: new table</div>" in drawn
    assert ">2 rows</div><div class=\"mw-collapsible-content\">Pick, Lamp</div>" in drawn


def test_a_long_history_draws_its_items_without_hover_cards() -> None:
    def page(rows: int) -> str:
        changed: Json = [_changed("{{ItemDisplay|Gem}}", "Cost") for _ in range(rows)]
        return _drawn("", "Spelunking/History", _system([{"build": "1.23", "tables": [_table("Upgrade", changed=changed)]}]))

    assert "{{ItemDisplay|Gem}}" in page(200) and "notext" not in page(200)
    assert "{{ItemDisplay|Gem}}" not in page(201) and "{{ItemDisplay|Gem|notext=1}}[[Gem]]" in page(201)


def _entry(what: str, *path: str, **values: str) -> Json:
    return {"path": list(path), "what": what, **(values or {"before": "old", "after": "new"})}


UPGRADES: Json = [_changed("Pick", "Cost"), _changed("Lamp", "Cost")]


def test_an_entry_is_last_under_the_heading_it_names_whatever_its_case() -> None:
    tables = [_table("Upgrade", "Shop", changed=UPGRADES), _table("Amber", "Shop", changed=UPGRADES)]
    lines = _slim(tables, entries=[_entry("Prices", "shop"), _entry("Limit", "SHOP", "upgrade")])
    assert lines == [
        "# Shop", "  # Upgrade", "    changed Pick | Cost", "    changed Lamp | Cost", "    editor changed Limit",
        "  # Amber", "    changed Pick | Cost", "    changed Lamp | Cost", "  editor changed Prices"]


def test_entries_under_no_heading_end_the_build_in_the_order_written() -> None:
    lines = _slim([_table("Upgrade", changed=UPGRADES)], entries=[_entry("First"), _entry("Second", after="new")])
    assert lines[-2:] == ["editor changed First", "editor new Second"]


def test_an_entrys_missing_headings_are_made_and_a_lone_entry_is_one_row_named_by_them() -> None:
    assert _slim([], entries=[_entry("Speed", "Shop", "Queue")]) == ["editor changed Shop: Queue: Speed"]
    assert _slim([], entries=[_entry("Queue", "Shop", "Queue", after="new")]) == ["editor new Shop: Queue"]
    assert _slim([], entries=[_entry("Speed", "Queue"), _entry("Length", "Queue", before="old")]) == [
        "# Queue", "  editor changed Speed", "  editor removed Length"]


def test_one_change_and_an_entry_share_their_heading() -> None:
    assert _slim([_table("Upgrade", changed=[_changed("Pick", "Cost")])], entries=[_entry("Limit", "Upgrade")]) == [
        "# Upgrade", "  changed Pick | Cost", "  editor changed Limit"]


def test_an_entry_is_tagged_counted_and_drawn_on_its_side() -> None:
    build: Json = {"build": "1.23", "tables": [_table("Upgrade", changed=UPGRADES)], "entries": [_entry("Limit", "Upgrade", after="{{Numdisplay|5}}")]}
    drawn = _drawn("", "Spelunking", _system([build]))
    assert '<div>Limit <span class="hs-tag">Editor</span></div><div></div><div class="hs-new">{{Numdisplay|5}}</div>' in drawn
    assert "<small>1 new, 2 changed</small>" in drawn


def test_a_systems_article_cuts_a_long_build_short_and_says_how_many_it_left() -> None:
    data = _system([_build("1.23", 25)])
    article, whole = _drawn("", "Spelunking", data), _drawn("", "Spelunking/History", data)
    assert "5 more in [[Changelog/1.23|1.23]]" in article and "[[Spelunking/History|Every build]]" in article
    assert "25 changed" in article and "more in" not in whole


def test_an_entry_on_an_article_of_several_data_pages_is_drawn() -> None:
    data = _system([_build("1.23", 1)])
    data["Module:History/systems/data.json"] = {"articles": {"Spelunking": ["World 7/Spelunking", "World 7/Caves"]}}
    data["Module:History/World 7/Caves/data.json"] = {"history": {"builds": [{"build": "1.23", "tables": [], "entries": [_entry("Limit")]}]}}
    assert _drawn("", "Spelunking", data).count("hs-tag") == 1


def test_a_listing_is_one_row_on_its_side_of_the_build() -> None:
    joined: Json = {"build": "1.23", "tables": [], "listed": [{"name": "The Slab", "after": "Added"}]}
    left: Json = {"build": "1.23", "tables": [], "listed": [{"name": "The Slab", "before": "Removed"}]}
    for build, said in ((joined, "new The Slab"), (left, "removed The Slab")):
        assert lua_modules.invoke("Probe", "slim", {}, first="item", data={"build": build}).splitlines() == [said]


def test_an_entitys_article_draws_the_system_on_it_as_well() -> None:
    held: Json = {"entities": {"item:Santa Hat": {"builds": [{"build": "1.22", "tables": [], "sources": [
        {"kind": "Vendor", "name": "Shop", "after": "1x"}]}]}}}
    data = _system([_build("1.23", 2, "Lore"), _build("1.22", 2), _build("1.21", 2), _build("1.20", 2)])
    data["Module:History/systems/data.json"] = {"articles": {"Santa Hat": ["World 7/Spelunking"]}}
    data[f"Module:History/pages/{bucket('item', 'Santa Hat')}/data.json"] = held
    drawn = _drawn("item", "Santa Hat", data)
    assert _builds(drawn) == ["1.23", "1.22", "1.21"]
    assert "Vendor: Shop" in drawn and "Lore" in drawn
    assert "[[Santa Hat/History|Every build]]" in drawn


@pytest.mark.parametrize("page", ["", "Spelunking"])
def test_a_history_page_draws_every_build_whether_or_not_its_call_names_the_article(page: str) -> None:
    data = _system([_build("1.23", 2), _build("1.22", 2)])
    drawn = lua_modules.invoke("History", "history", {"page": page}, title="Spelunking/History", data=data)
    assert _builds(drawn) == ["1.23", "1.22"]
    assert "Every build" not in drawn


def test_each_new_row_is_named_beside_its_values() -> None:
    new: Json = [{"name": name, "key": name, "fields": [{"label": "Cost", "after": "1"}]} for name in ("Pick", "Lamp")]
    build: Json = {"build": "1.23", "tables": [_table("Upgrade", new=new)]}
    drawn = _drawn("", "Spelunking", _system([build]))
    for name in ("Pick", "Lamp"):
        assert f"<div>'''{name}''' (New)</div><div></div><div class=\"hs-new\"><div class=\"hs-in\">'''Cost:''' 1</div></div>" in drawn
