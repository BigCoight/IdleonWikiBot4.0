"""Entries editors add to a changelog page: where ``Module:Changelog`` puts each call.

The build and its pages are made up. An outline is the page's headings and rows in the order
they are drawn, each at its depth.
"""

from __future__ import annotations

import re
from html.parser import HTMLParser

import lua_modules
import pytest

from idleonwikibot.core.extract.game_values import Json

NOTES = "Data:Changelog 2030 Notes"


def _row(name: str) -> Json:
    return {"name": name, "fields": [{"label": "Cost", "before": "1", "after": "2"}]}


def _table(name: str, *rows: Json) -> Json:
    return {"name": name, "table": f"Full {name}", "changed": list(rows) or [_row(f"{name} row")]}


BUILD: Json = {"old": "9.0", "new": "9.1", "areas": [
    {"name": "World 1", "systems": [
        {"name": "Mining", "tables": [_table("Ore")], "subsystems": [
            {"name": "Rocks, Big and Small", "tables": [_table("Rock"), _table("Pebble")]}]},
        {"name": "Rocks", "tables": [_table("Boulder")]}]},
    {"name": "Items", "systems": [{"name": "Items", "tables": [_table("Item"), _table("Recipe")]}]},
]}
BUILDS: Json = {"builds": [
    {"build": "EA1.91a", "old": "EA1.91", "date": "2029-02-01"},
    {"build": "0.2.00", "was": "EA 2029-12-30", "old": "EA1.91a", "date": "2029-12-30"},
    {"build": "9.1", "old": "9.0", "date": "2030-01-02"},
    {"build": "9.1a", "old": "9.1"},
]}


class Outline(HTMLParser):
    """A page's fold heads, column heads and row names, indented by the folds they are in."""

    def __init__(self) -> None:
        super().__init__()
        self.open: list[str] = []
        self.lines: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = dict(attrs).get("class") or ""
        self.open.append(classes)
        if "cl-head" in classes.split() or "cl-name" in classes.split():
            depth = sum(1 for one in self.open if "mw-collapsible-content" in one)
            self.lines.append("  " * depth)

    def handle_endtag(self, tag: str) -> None:
        self.open.pop()

    def handle_data(self, data: str) -> None:
        if any(one.startswith("cl-head") or one == "cl-name" for one in self.open):
            self.lines[-1] += f"[{data}]" if self.open[-1] == "cl-badge" else data


def draw(*calls: str, build: str = "9.1", data: Json = BUILD, notes: str = NOTES, **args: str) -> str:
    """The changelog page of a build, its notes page holding ``calls``."""
    return lua_modules.invoke("Changelog", "build", args, first=build, title=f"Changelog/{build}",
                              pages={notes: "\n".join(calls)},
                              data={f"Module:Changelog/{build}/data.json": data,
                                    "Module:Changelog/builds.json": BUILDS})


def outline(*calls: str, **args: str) -> list[str]:
    """The page's headings and rows, the counts of a heading after its name."""
    reader = Outline()
    reader.feed(draw(*calls, **args))
    return [line.rstrip() for line in reader.lines]


def call(group: str, *, version: str = "9.1", what: str = "Speed", before: str = "slow", after: str = "fast") -> str:
    """One call, written as an editor writes it; an argument given empty is left empty."""
    return f"{{{{Changelog|version={version}|group={group}|what={what}|before={before}|after={after}}}}}"


UNTOUCHED = [
    "World 1 2 systems · 4 tables · 4 changed",
    "  Mining 3 tables · 3 changed",
    "    Ore 1 changed",
    "      Ore row",
    "    Rocks, Big and Small 2 tables · 2 changed",
    "      Rock 1 changed",
    "        Rock row",
    "      Pebble 1 changed",
    "        Pebble row",
    "  Rocks 1 changed",
    "    Boulder row",
    "Items 1 system · 2 tables · 2 changed",
    "  Item 1 changed",
    "    Item row",
    "  Recipe 1 changed",
    "    Recipe row",
]


def test_a_page_without_entries_is_drawn_as_the_game_has_it() -> None:
    assert outline() == UNTOUCHED
    assert outline(call("Mining", version="9.1a")) == UNTOUCHED


@pytest.mark.parametrize("group", ["Mining", "mining", "World 1,Mining", " world 1 , MINING "])
def test_an_entry_goes_at_the_bottom_of_a_matched_category(group: str) -> None:
    drawn = outline(call(group))
    assert drawn[0] == "World 1 2 systems · 4 tables · 5 changed"
    assert drawn[1] == "  Mining 3 tables · 4 changed"
    assert drawn[9:11] == ["    Speed[Editor]", "  Rocks 1 changed"]


def test_an_entry_goes_at_the_bottom_of_a_matched_sub_category() -> None:
    drawn = outline(call("Mining,Ore"))
    assert drawn[1:5] == ["  Mining 3 tables · 4 changed", "    Ore 2 changed", "      Ore row", "      Speed[Editor]"]


def test_a_heading_holding_a_comma_is_matched_whole() -> None:
    drawn = outline(call("Mining,Rocks, Big and Small"), call("Mining, rocks, big and small, Pebble", what="Weight"))
    assert drawn[4] == "    Rocks, Big and Small 2 tables · 4 changed"
    assert drawn[7:12] == ["      Pebble 2 changed", "        Pebble row", "        Weight[Editor]",
                           "      Speed[Editor]", "  Rocks 1 changed"]


def test_a_heading_the_build_does_not_have_is_made_below_the_last_matched() -> None:
    drawn = outline(call("Mining,Stamina"), call("Mining,Stamina", what="Cap"))
    assert drawn[1] == "  Mining 3 tables · 5 changed"
    assert drawn[9:12] == ["    Stamina 2 changed", "      Speed[Editor]", "      Cap[Editor]"]
    below_a_table = outline(call("Mining,Ore,Veins"))
    assert below_a_table[2:6] == ["    Ore 2 changed", "      Ore row", "      Veins 1 changed", "        Speed[Editor]"]


def test_a_new_category_goes_at_the_end_of_the_page() -> None:
    drawn = outline(call("Fishing,Bait,Worms"))
    assert drawn[:-3] == UNTOUCHED
    # Headings holding one thing are one heading named by its path.
    assert drawn[-3:] == ["Fishing 1 system · 1 changed", "  Bait › Worms 1 changed", "    Speed[Editor]"]
    assert outline(call("Fishing"))[-2:] == ["Fishing 1 changed", "  Speed[Editor]"]


def test_an_entry_on_an_area_goes_after_its_systems() -> None:
    drawn = outline(call("World 1"), call("Items"))
    assert drawn[11] == "  Speed[Editor]"
    assert drawn[-1] == "  Speed[Editor]"
    assert outline(call("Items,Item"))[13:15] == ["    Item row", "    Speed[Editor]"]


def test_several_entries_keep_the_order_they_are_written_in() -> None:
    drawn = outline(call("Rocks", what="Third", before=""), call("Mining", what="Other"),
                    call("Rocks", what="First"), call("Rocks", what="Second", after=""))
    rocks = drawn.index("  Rocks 1 table · 1 new · 2 changed · 1 removed")
    assert drawn[rocks + 1:rocks + 6] == ["    Boulder 1 changed", "      Boulder row",
                                          "    Third[Editor]", "    First[Editor]", "    Second[Editor]"]


def test_one_side_left_out_reads_as_new_or_removed_and_the_last_heading_names_it() -> None:
    new = draw(call("Mining,Ore", what="", before="", after="{{Icons|Ore|text=ore}}"))
    assert re.search(r'cl-new"><div class="cl-name"><span>Ore</span><span class="cl-badge">Editor', new)
    assert '<span class="cl-after">{{Icons|Ore|text=ore}}</span>' in new
    gone = draw(call("Mining,Ore", after=""))
    assert re.search(r'cl-removed"><div class="cl-name"><s>Speed</s><span class="cl-badge">Editor', gone)
    assert '<s class="cl-before">slow</s>' in gone


def test_a_call_that_says_too_little_is_left_out() -> None:
    assert outline(call(""), call("Mining", before="", after=""), call("Mining", version="")) == UNTOUCHED


def test_an_early_build_answers_to_both_of_its_names() -> None:
    for build, year, names in (("EA1.91a", 2029, ("EA1.91a", "0.1.91a")), ("0.2.00", 2029, ("0.2.00", "EA 2029-12-30"))):
        for name in names:
            assert "Speed" in draw(call("Mining", version=name), build=build, notes=f"Data:Changelog {year} Notes")


def test_a_build_without_a_day_reads_the_year_of_the_one_before_it() -> None:
    assert "Speed" in draw(call("Mining", version="9.1a"), build="9.1a")


@pytest.mark.parametrize(("version", "page", "said"), [
    ("9.1", NOTES, ""), ("0.1.91a", "Data:Changelog 2029 Notes", ""), ("7.7", NOTES, "unknown"), ("", NOTES, "unknown"),
    ("EA1.91a", NOTES, "2029"), ("EA1.91a", "Template:Changelog", ""),
])
def test_an_unknown_build_or_another_years_is_said(version: str, page: str, said: str) -> None:
    assert lua_modules.invoke("Changelog", "check", {}, first=version, title=page,
                              data={"Module:Changelog/builds.json": BUILDS}) == said


def test_a_call_never_closed_is_listed_on_its_notes_page() -> None:
    text = "{{Changelog|version=9.1|group=Mining\n" + call("Mining")
    assert lua_modules.invoke("Changelog", "unread", {}, title=NOTES, pages={NOTES: text}) == (
        "* line 1: a Changelog call has no closing braces")


def test_a_group_of_a_table_is_a_heading_of_its_own() -> None:
    rows: list[Json] = [{"name": name, "group": group, "fields": []} for name, group in (("A", "Power"), ("B", "Quick"))]
    data: Json = {"old": "9.0", "new": "9.1", "areas": [
        {"name": "World 2", "systems": [{"name": "Alchemy", "tables": [_table("Bubble", *rows)]}]}]}
    reader = Outline()
    reader.feed(draw(call("Alchemy,Bubble,Power"), call("Alchemy,Bubble", what="All"), data=data))
    assert [line.rstrip() for line in reader.lines] == [
        "World 2 1 system · 1 table · 4 changed", "  Alchemy 4 changed", "    Power 2 changed", "      A",
        "      Speed[Editor]", "    Quick 1 changed", "      B", "    All[Editor]"]


CALLS = (call("Mining,Ore", what="Deep"), call("Mining,Stamina"), call("Fishing"), call("World 1", what="Wide"),
         call("World 1,Trees", what="Tall"))


def test_a_split_build_draws_each_entry_on_one_page() -> None:
    contents = outline(*CALLS, areas="pages")
    assert contents == ["Fishing 1 changed", "  Speed[Editor]"]
    page = draw(*CALLS, areas="pages")
    assert "[[#cl-Fishing|Fishing]]" in page
    assert "[[Changelog/9.1/Areas/World 1#cl-World_1|World 1]]" in page
    assert outline(*CALLS, area="World 1")[1:] == [
        "  Mining 3 tables · 5 changed", "    Ore 2 changed", "      Ore row", "      Deep[Editor]",
        *UNTOUCHED[4:9], "    Stamina 1 changed", "      Speed[Editor]", *UNTOUCHED[9:11],
        "  Trees 1 changed", "    Tall[Editor]", "  Wide[Editor]"]


def test_an_area_split_by_system_draws_what_no_system_page_does() -> None:
    page = draw(*CALLS, area="World 1", systems="pages")
    assert "Areas/World 1/Mining|Mining]]" in page
    assert "Areas/World 1/Trees" not in page
    assert outline(*CALLS, area="World 1", systems="pages")[1:] == ["  Trees 1 changed", "    Tall[Editor]", "  Wide[Editor]"]
    system = outline(*CALLS, area="World 1", system="Mining")
    assert [line.strip() for line in system if "Editor" in line] == ["Deep[Editor]", "Speed[Editor]"]


def test_a_system_split_in_parts_draws_its_entries_once_on_the_page_listing_them() -> None:
    listing = outline(*CALLS, area="World 1", system="Mining", parts="2")
    assert listing[1:] == ["  Mining 1 table · 2 changed", "    Ore 1 changed", "      Deep[Editor]",
                           "    Stamina 1 changed", "      Speed[Editor]"]
    assert not [line for line in outline(*CALLS, area="World 1", system="Mining", part="1") if "Editor" in line]
