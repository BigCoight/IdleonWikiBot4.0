"""Work kept between runs is given back only for the inputs that made it, and answers as the slow way does."""

from __future__ import annotations

import json
import os
from collections.abc import Sequence
from pathlib import Path

import pytest

from idleonwikibot.core.export.find_index import INDEX_FILE, build_index
from idleonwikibot.core.export.kept_work import Asked, KeptWork, Work
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import canonical
from idleonwikibot.core.logic.string_tests import compared_with_strings
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, holding_data
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.wiki import readers
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.facts.shapes.candidate_index import CandidateIndex, required
from idleonwikibot.facts.shapes.pattern import matches, pattern
from idleonwikibot.repos._core.version import Version

MODULE = "idleonwikibot.core.text"


class Answer(Work):
    value: int


def _section(root: Path, name: str, content: str) -> None:
    folder = root / "sections" / "1.19"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.json").write_text(content, encoding="utf-8")


def _kept(root: Path) -> KeptWork[Answer]:
    return KeptWork(Version("1.19", root / "sections"), root / "kept", Answer, (MODULE,))


def test_kept_work_stands_until_a_section_it_read_changes(tmp_path: Path) -> None:
    _section(tmp_path, "Read", "[1]")
    _section(tmp_path, "Other", "[1]")
    answer = Answer(asked=Asked(sections=["Read"]), value=7)
    _kept(tmp_path).keep("Page one", MODULE, answer)
    _section(tmp_path, "Other", "[2]")
    assert _kept(tmp_path).find("Page one", MODULE) == answer
    _section(tmp_path, "Read", "[2]")
    assert _kept(tmp_path).find("Page one", MODULE) is None


def test_what_a_repository_beneath_read_counts_too(tmp_path: Path) -> None:
    _section(tmp_path, "Deep", "[1]")
    answer = Answer(asked=Asked(repositories=["Stand"]), repositories={"Stand": Asked(sections=["Deep"])},
                    modules={"Stand": MODULE}, value=7)
    _kept(tmp_path).keep("Page", MODULE, answer)
    assert _kept(tmp_path).find("Page", MODULE) == answer
    _section(tmp_path, "Deep", "[2]")
    assert _kept(tmp_path).find("Page", MODULE) is None


def test_work_over_a_repository_of_no_known_module_is_not_kept(tmp_path: Path) -> None:
    _section(tmp_path, "Read", "[1]")
    _kept(tmp_path).keep("Page", MODULE, Answer(asked=Asked(repositories=["NoSuchRepository"]), value=7))
    assert not (tmp_path / "kept").exists()


def test_a_copy_another_process_has_open_is_left_and_the_work_goes_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def held_open(*_args: object) -> None:
        raise PermissionError("in use")

    _section(tmp_path, "Read", "[1]")
    answer = Answer(asked=Asked(sections=["Read"]), value=7)
    _kept(tmp_path).keep("Page", MODULE, answer)
    monkeypatch.setattr(os, "replace", held_open)
    _kept(tmp_path).keep("Page", MODULE, answer)
    assert _kept(tmp_path).find("Page", MODULE) == answer
    assert not list(tmp_path.rglob("*.part"))


def test_a_search_index_is_kept_until_what_it_indexes_changes(tmp_path: Path) -> None:
    exported, sections = tmp_path / "exported", tmp_path / "sections" / "1.19"
    _section(tmp_path, "Read", "[12]")
    row = exported / "repo" / "One" / "OneRepo.json"
    row.parent.mkdir(parents=True)
    row.write_text('{"a": {"n": 1}}', encoding="utf-8")
    first = build_index("1.19", sections, exported)
    made = (exported / INDEX_FILE).read_bytes()
    assert build_index("1.19", sections, exported) == first
    assert (exported / INDEX_FILE).read_bytes() == made
    row.write_text('{"a": {"n": 1}, "b": {"n": 2}}', encoding="utf-8")
    assert build_index("1.19", sections, exported) != first


def test_a_builds_data_is_read_once_while_held_and_again_after(tmp_path: Path) -> None:
    entry = VersionEntry(sha256="ab" * 32, captured="2026-01-01T00:00:00", directory="one", label="9.9")
    build = ArchivedVersion(entry, tmp_path, Archive(tmp_path))
    file = build.path(Artefact.DATA)
    file.write_text('{"Arcade/ArcadeBonusRepo": {"one": {}}}', encoding="utf-8")
    with holding_data():
        held = build.data()
        with holding_data():
            assert build.data() is held
        file.write_text("{}", encoding="utf-8")
        assert build.data() is held
    assert build.data().values == {}


SOURCE = """
function f(e) { if (e == "Max") { return 3 * g(e) + 2; } return h(a.b.Divinity, 3) + g(e) * 3; }
function k(t) { var q = 2 + g(t); { return q; } }
"""


@pytest.mark.parametrize("written", ["3 * g($x)", "g($x) + 2", "h($a, 3)", "g(e)", "return $x", "$x + $$$", "a.b.Divinity"])
def test_only_nodes_a_pattern_cannot_match_are_passed_over(written: str) -> None:
    tree, wanted = canonical(parse(SOURCE.encode()).root_node), pattern(written)
    index = CandidateIndex(tree)
    walked = [node for node in tree.walk() if matches(wanted, node)]
    tried = [index.nodes[at] for at in index.holding(required(wanted))]
    assert walked
    assert [node for node in tried if matches(wanted, node)] == walked
    assert index.nodes == list(tree.walk())


def test_a_parameter_is_compared_with_a_string_either_way_round() -> None:
    body = b'{ if ("Max" == e) {} if (t === (\'x\')) {} if (n == 3) {} ne == "a"; }'
    assert compared_with_strings(["e", "t", "n", "x"], body) == ["e", "t"]


class _Wiki(Wiki):
    """A wiki of a few pages, noting how each was asked for."""

    def __init__(self, texts: dict[str, str]) -> None:
        super().__init__("https://wiki.test/api.php")
        self.texts = texts
        self.calls: list[list[str]] = []

    def search_text(self, word: str, namespaces: str) -> list[str]:
        return list(self.texts)

    def read_many(self, titles: Sequence[str]) -> dict[str, str | None]:
        self.calls.append(list(titles))
        return {one: self.texts[one] for one in titles}


def test_a_tables_carriers_are_read_together_and_only_code_is_asked() -> None:
    query = "cargo.query('Items', 'name')"
    wiki = _Wiki({"Module:A": query, "Module:B": "return 1", "Module:A/data.json": json.dumps(query), "Template:C": "{{#cargo_query:tables=Items}}"})
    lookups = readers.Lookups(wiki)
    assert lookups.carriers("Items") == ["Module:A", "Template:C"]
    assert lookups.carriers("Items") == ["Module:A", "Template:C"]
    assert wiki.calls == [["Module:A", "Module:B", "Template:C"]]
