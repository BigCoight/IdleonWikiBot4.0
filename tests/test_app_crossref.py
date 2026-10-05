"""Which logic rules read which repository's section(s)."""

from __future__ import annotations

import pytest

from idleonwikibot.core.app import crossref
from idleonwikibot.core.logic.annotate import Resolver
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.models.base import Model
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.registry import all_repositories


class FakeRepo(Repository[Model]):
    sections = ("TalentIconNames",)

    def build(self) -> None:
        raise NotImplementedError  # never called; only the class attrs are used


class PrefixedRepo(Repository[Model]):
    section_prefix = "scripts.ItemDefinitions"

    def build(self) -> None:
        raise NotImplementedError


@pytest.fixture
def fake_resolvers(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        crossref,
        "resolvers",
        lambda: {"GetTalentNumber": Resolver("GetTalentNumber", 1, "TalentIconNames", "list")},
    )


def test_a_resolver_call_names_its_section(fake_resolvers: None) -> None:
    record = RuleRecord(formula="return GetTalentNumber(1, 26)", calls=["GetTalentNumber"])
    assert crossref.sections_of(record, frozenset()) == {"TalentIconNames"}


def test_a_direct_index_read_names_its_section(fake_resolvers: None) -> None:
    record = RuleRecord(formula="return HolesInfo[42] + 1")
    assert crossref.sections_of(record, frozenset({"HolesInfo"})) == {"HolesInfo"}


def test_a_save_prefixed_read_is_not_a_section_read(fake_resolvers: None) -> None:
    # A save-state slot sharing a table's name is not a read of the table --
    # `Research` is both.
    record = RuleRecord(formula="return save.Research[12] + 1")
    assert crossref.sections_of(record, frozenset({"Research"})) == set()


def test_an_unknown_bracketed_name_is_not_reported(fake_resolvers: None) -> None:
    # `t` and `arr` are ordinary variables, not sections -- only names the
    # manifest actually has count.
    record = RuleRecord(formula="return arr[t] + 1")
    assert crossref.sections_of(record, frozenset({"HolesInfo"})) == set()


def test_repository_sections_reads_the_declared_tuple() -> None:
    assert crossref.repository_sections(FakeRepo, frozenset()) == {"TalentIconNames"}


def test_a_prefixed_repository_reads_whatever_the_version_actually_shipped() -> None:
    all_sections = frozenset(
        {"scripts.ItemDefinitions4", "scripts.ItemDefinitions6", "Something_Else"}
    )
    assert crossref.repository_sections(PrefixedRepo, all_sections) == {
        "scripts.ItemDefinitions4",
        "scripts.ItemDefinitions6",
    }


def test_section_index_groups_rules_by_the_section_they_read(fake_resolvers: None) -> None:
    records = {
        "A.One": RuleRecord(formula="GetTalentNumber(1, 5)", calls=["GetTalentNumber"]),
        "B.Two": RuleRecord(formula="GetTalentNumber(1, 6)", calls=["GetTalentNumber"]),
        "C.Three": RuleRecord(formula="return 1"),
    }
    index = crossref.section_index(records, frozenset())
    assert index == {"TalentIconNames": {"A.One", "B.Two"}}


def test_rules_reading_follows_the_repository_to_its_sections(fake_resolvers: None) -> None:
    by_section = {"TalentIconNames": {"A.One"}, "Other": {"Z.Nine"}}
    assert crossref.rules_reading(FakeRepo, by_section, frozenset()) == {"A.One"}


class TestWhereATableReadPoints:
    """The mapping backwards: which repositories are built from a section.

    A click on `CustomLists.Research` in a rule has to land somewhere always
    correct, and `Research` is five repositories. So the destination is the
    section and the page lists what it found -- picking one would be a
    confident wrong answer in the form a reader goes and checks.
    """

    def test_a_section_names_every_repository_built_from_it(self) -> None:
        # `TextMarkReadoutRepo` is here because `Research` is one of the four sections
        # stored the other way up, whose marks it settles. It reads the section
        # like any other, so it belongs in the list like any other.
        found = crossref.repositories_by_section(frozenset({"Research"}))
        assert found["Research"] == [
            "ArmoryUpgradeRepo",
            "ButtonPressRepo",
            "ButtonTaskRepo",
            "FarmingStickerRepo",
            "JellyCellRepo",
            "JellyObstructionRepo",
            "JellyUpgradeRepo",
            "MineheadGlimboTradeRepo",
            "MineheadOpponentRepo",
            "MineheadRulesRepo",
            "MineheadUpgradeFillRepo",
            "ResearchLensFillRepo",
            "ResearchMagnifierRepo",
            "ResearchPostyNoteRepo",
            "ResearchShapeRepo",
            "RoyalStatueRepo",
            "SushiKnowledgeBonusRepo",
        "SushiRepo",
            "SushiStationUpgradeRepo",
            "TextMarkReadoutRepo",
        ]

    def test_a_section_with_one_repository_is_a_list_of_one(self) -> None:
        # The many-repository case degrading, not a second code path.
        found = crossref.repositories_by_section(frozenset({"BribeDescriptions"}))
        assert len(found["BribeDescriptions"]) == 1

    def test_a_section_nothing_is_built_from_is_absent(self) -> None:
        # A table no repository reads is absent rather than empty, so a caller
        # cannot accidentally render a link to nothing.
        found = crossref.repositories_by_section(frozenset({"BugNestInfo", "Research"}))
        assert "BugNestInfo" not in found

    def test_it_agrees_with_the_forward_mapping(self) -> None:
        # The same function read the other way round. If these ever disagree,
        # a repository's page and the rules pointing at it disagree too.
        sections = frozenset({"scripts.ItemDefinitions", "Research", "RANDOlist"})
        backwards = crossref.repositories_by_section(sections)
        for section, names in backwards.items():
            for name in names:
                repo = next(
                    r for r in all_repositories() if r.__name__ == name
                )
                assert section in crossref.repository_sections(repo, sections)
