"""Facts are declarations found by walking `facts/`, read typed by repositories."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

import pytest

from idleonwikibot.core.extract.facts import FACTS_SECTION, WHOLE_FILE, Fact
from idleonwikibot.core.extract.facts_pass import _merged
from idleonwikibot.facts._core.registry import DuplicateFact, all_facts, discover
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version

DECLARED = '''
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Found(Model):
    count: int


FOUND = Fact(name="{name}", about="a test", at=WHOLE_FILE, read=lambda node, source: {{"count": 1}}, gives=Found,
            place=Place("Rules"))
'''


def _package(root: Path, name: str, modules: dict[str, str]) -> object:
    """A package of modules under ``root``, imported."""
    folder = root / name
    folder.mkdir()
    (folder / "__init__.py").write_text("", encoding="utf-8")
    for module, text in modules.items():
        (folder / f"{module}.py").write_text(text, encoding="utf-8")
    sys.path.insert(0, str(root))
    try:
        return importlib.import_module(name)
    finally:
        sys.path.remove(str(root))


def test_a_declared_fact_is_registered_by_being_declared(tmp_path: Path) -> None:
    # One module holding one declaration, and nothing else written anywhere:
    # if this needed a list, the fact would be missing here.
    package = _package(tmp_path, "declared_here", {"one": DECLARED.format(name="one_fact")})
    sys.path.insert(0, str(tmp_path))
    try:
        found = discover(package)  # type: ignore[arg-type]
    finally:
        sys.path.remove(str(tmp_path))
    assert [fact.name for fact in found] == ["one_fact"]


def test_two_declarations_under_one_name_are_refused(tmp_path: Path) -> None:
    # Two facts under one name would write one record over the other.
    package = _package(
        tmp_path,
        "declared_twice",
        {"one": DECLARED.format(name="same"), "two": DECLARED.format(name="same")},
    )
    sys.path.insert(0, str(tmp_path))
    try:
        with pytest.raises(DuplicateFact, match="same"):
            discover(package)  # type: ignore[arg-type]
    finally:
        sys.path.remove(str(tmp_path))


def test_every_fact_is_found_once_and_sorted() -> None:
    names = [fact.name for fact in all_facts()]
    assert names == sorted(set(names))
    assert len(names) >= 184


def test_an_only_reread_keeps_the_others_and_drops_a_refused_one(tmp_path: Path) -> None:
    path = tmp_path / f"{FACTS_SECTION}.json"
    path.write_text(json.dumps({"a": {"x": 1}, "b": {"x": 2}, "c": {"x": 3}}), encoding="utf-8")
    merged = _merged(path, {"b": {"x": 20}}, {"c": "moved"})
    assert merged == {"a": {"x": 1}, "b": {"x": 20}}


class Held(Model):
    count: int


HELD = Fact(name="held", about="a test", at=WHOLE_FILE, read=lambda node, source: {}, gives=Held, place=Place("Rules"))
HELD_RULES = Fact(name="held_rules", about="a test", at=WHOLE_FILE, read=lambda node, source: {}, gives=Rules, place=Place("Rules"))


class HeldRepo(Repository[Held]):
    place = Place("Hints")

    def build(self) -> None:
        found = self.fact(HELD)
        if found is not None:
            self.add("only", found)


def _version(tmp_path: Path, records: dict[str, object] | None) -> Version:
    (tmp_path / "9.99").mkdir()
    if records is not None:
        (tmp_path / "9.99" / f"{FACTS_SECTION}.json").write_text(json.dumps(records), encoding="utf-8")
    return Version("9.99", sections_root=tmp_path)


def test_a_repository_reading_a_fact_lists_the_section_without_writing_it() -> None:
    assert HeldRepo.sections == (FACTS_SECTION,)
    assert HeldRepo.data_source() == "code"


def test_a_fact_is_read_as_its_model(tmp_path: Path) -> None:
    repo = HeldRepo.load(_version(tmp_path, {"held": {"count": 4}}))
    assert repo.require("only") == Held(count=4)


def test_a_build_older_than_the_facts_has_none_and_no_problem(tmp_path: Path) -> None:
    version = _version(tmp_path, None)
    assert HeldRepo(version).fact(HELD) is None
    assert version.warnings == []


@pytest.mark.parametrize(
    ("records", "said"),
    [({}, "held is not in _customblocks"), ({"held": {"count": "many"}}, "held does not fit Held")],
)
def test_a_missing_or_misshapen_record_is_a_problem(tmp_path: Path, records: dict[str, object], said: str) -> None:
    version = _version(tmp_path, records)
    assert HeldRepo(version).fact(HELD) is None
    assert any(said in warning for warning in version.warnings)


def test_a_rule_is_asked_for_by_declaration_and_key(tmp_path: Path) -> None:
    rule = {"inputs": ["t"], "statements": [], "expression": "2 * t"}
    version = _version(tmp_path, {"held_rules": {"block": "Costs", "rules": {"Double": rule}}})
    found = HeldRepo(version).rule(HELD_RULES, "Double")
    assert found is not None and found.name == "Costs.Double" and found.run(3) == 6.0
    assert HeldRepo(version).rule(HELD_RULES, "Triple") is None
    assert any("holds no branch Triple" in one for found in version.problems_by_repository().values() for one in found)


class Published(Model):
    count: int


PUBLISHED = Fact(
    name="published",
    about="a test",
    at=WHOLE_FILE,
    read=lambda node, source: {},
    gives=Published,
    place=Place("Rules"),
)


class PublishedFacts(OneRowFacts[Published]):
    source_fact = PUBLISHED
    key = "only"
    place = Place("Sneaking")


def test_a_one_row_repository_holds_its_fact_s_record(tmp_path: Path) -> None:
    assert PublishedFacts.data_source() == "code"
    repo = PublishedFacts.load(_version(tmp_path, {"published": {"count": 2}}))
    assert repo.require("only") == Published(count=2)
    assert repo.row() == Published(count=2)


def test_every_fact_s_one_row_repository_is_in_the_registry() -> None:
    made: list[type[OneRowFacts[Model]]] = [one for one in all_repositories() if issubclass(one, OneRowFacts)]
    assert len(made) >= 43
    assert all(one.source_fact in all_facts() for one in made)
