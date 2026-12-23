"""Editors' changelog entries on the History: the calls read from the notes pages, and the article and headings each lands on."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import changelog_notes
from idleonwikibot.core.wiki.changelog_notes import Added
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.history import added
from idleonwikibot.core.wiki.history.pairs import DrawnTable, Pair
from idleonwikibot.core.wiki.history.shapes import EntryByHand, History
from idleonwikibot.core.wiki.read_client import Revision

YEARS = {"a": "2025", "b": "2026", "c": "2026", "0.1.91a": "2025"}
PAGE = "Data:Changelog 2026 Notes"


def _table(area: str, system: str, name: str, *below: str) -> DrawnTable:
    place: list[Json] = [area, system, *below]
    return DrawnTable(area, system, {"name": name, "table": name, "place": place})


TABLES = [
    _table("World 1", "Mining", "Upgrade"), _table("World 1", "Mining", "Task", "Bait, Hook and Line"),
    _table("Items", "Items", "Item"), _table("World 2", "Bait", "Hook"),
]
PAIRS = [Pair("0", "a", tables=TABLES), Pair("a", "b"), Pair("b", "c")]


def _said(text: str, title: str = PAGE) -> changelog_notes.Entries:
    return changelog_notes.entries({title: text}, YEARS)


def test_a_call_is_an_entry_of_its_build() -> None:
    found = _said("{{Changelog|version= B |group=World 1,Mining|before=|after=[[Ore|ores]]|what=Speed|page=copper_Ore}}")
    assert found.problems == []
    assert found.added == [Added("b", "World 1,Mining", "", "[[Ore|ores]]", "Speed", "Copper Ore", f"{PAGE} line 1")]


def test_an_early_build_answers_to_its_old_name() -> None:
    found = _said("{{Changelog|version=EA1.91a|group=Mining|after=x}}", "Data:Changelog 2025 Notes")
    assert [one.build for one in found.added] == ["0.1.91a"]


@pytest.mark.parametrize(("call", "why"), [
    ("group=X|after=x", "version is missing"),
    ("version=z|group=X|after=x", "no changelog page is of the build z"),
    ("version=a|group=X|after=x", "a belongs on Data:Changelog 2025 Notes"),
    ("version=b|after=x", "group is missing"),
    ("version=b|group=X|before=", "neither before nor after is given"),
])
def test_a_call_that_is_no_entry_is_reported(call: str, why: str) -> None:
    found = _said("\n{{Changelog|" + call + "}}")
    assert found.added == [] and found.problems == [f"{PAGE} line 2: {why}"]


def test_a_call_with_no_end_is_reported() -> None:
    assert _said("{{Changelog|version=b|group=X").problems == [f"{PAGE} line 1: a Changelog call has no closing braces"]


def test_the_pages_are_kept_as_last_read(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def revisions(_: Wiki, titles: list[str]) -> dict[str, Revision | None]:
        return {title: Revision(1, "x", "text") if "2026" in title else None for title in titles}

    monkeypatch.setattr("idleonwikibot.core.wiki.read_client.ReadCalls.revisions", revisions)
    assert changelog_notes.kept(tmp_path) is None
    assert changelog_notes.read(Wiki("https://wiki.test/api.php"), ["2025", "2026", "2026"], tmp_path) == {PAGE: "text"}
    assert changelog_notes.kept(tmp_path) == {PAGE: "text"}


class _Wiki:
    """The articles entries are put on: one system's, one entity's."""

    def __init__(self) -> None:
        self.mining: History = {"builds": [{"build": "c", "tables": []}, {"build": "a", "tables": []}]}
        self.items: History = {"builds": []}
        self.ore: History = {"builds": []}

    def add(self, group: str, page: str = "", what: str = "", build: str = "b") -> list[str]:
        systems = {("World 1", "Mining", ""): self.mining, ("Items", "Items", ""): self.items}
        return added.add([Added(build, group, after="x", what=what, page=page, where="line 1")], systems,
                         {("item", "Copper Ore"): self.ore}, PAIRS, {"b": "2026-01-02"})


def _entries(history: History) -> list[EntryByHand]:
    return [one for build in history["builds"] for one in build.get("entries", [])]


@pytest.mark.parametrize(("group", "path", "what"), [
    ("World 1,Mining", [], "Mining"),
    ("mining", [], "Mining"),
    ("World 1, mining, UPGRADE", ["Upgrade"], "Upgrade"),
    ("Mining,bait, hook and line,Task", ["Bait, Hook and Line", "Task"], "Task"),
    ("Mining,Upgrade,Queue,Speed", ["Upgrade", "Queue", "Speed"], "Speed"),
    ("Mining,Queue", ["Queue"], "Queue"),
])
def test_an_entry_lands_on_its_systems_article(group: str, path: list[str], what: str) -> None:
    wiki = _Wiki()
    assert wiki.add(group) == []
    assert _entries(wiki.mining) == [{"path": path, "what": what, "after": "x"}]


def test_a_build_the_game_changed_nothing_in_is_put_in_its_place() -> None:
    wiki = _Wiki()
    wiki.add("Mining")
    wiki.add("Mining", what="Second")
    assert [(one["build"], one.get("date")) for one in wiki.mining["builds"]] == [("c", None), ("b", "2026-01-02"), ("a", None)]
    assert [one["what"] for one in _entries(wiki.mining)] == ["Mining", "Second"]


@pytest.mark.parametrize(("group", "path"), [
    ("Items", []), ("Items,Item", []), ("Items,Item,Use", ["Use"]), ("Items,Use", ["Use"]),
    ("World 1,Mining,Upgrade", ["Mining", "Upgrade"]), ("World 1", []), ("Quality of Life,Chests", ["Quality of Life", "Chests"]),
])
def test_an_entry_lands_on_the_article_its_page_names(group: str, path: list[str]) -> None:
    wiki = _Wiki()
    assert wiki.add(group, page="Copper Ore") == []
    assert [one["path"] for one in _entries(wiki.ore)] == [path]


def test_an_entry_on_no_history_is_reported() -> None:
    wiki = _Wiki()
    assert wiki.add("World 1,Mining", page="Tin Ore") == ["line 1: Tin Ore has no History"]
    assert len(_entries(wiki.mining)) == 1
    assert wiki.add("Quality of Life") == ["line 1: Quality of Life is no article's History; name its article in page"]
    assert wiki.add("Mining", build="d") == ["line 1: the History holds no build d"]
