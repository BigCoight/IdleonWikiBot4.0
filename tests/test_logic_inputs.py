"""Tests for proposing what a logic rule's inputs are for.

The tool proposes and never binds, so what matters most is what it *declines* to
propose. A name that looks right and is wrong is worse than `t`, which at least
admits it is unidentified (decision 22).
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.tools.reports.logic_inputs import proposals, write_report


def one(formula: str, params: list[str], rule: str = "Fn.Rule") -> dict[str, RuleRecord]:
    return {rule: RuleRecord(formula=formula, params=params)}


def only(rules: dict[str, RuleRecord], name: str = "t"):  # type: ignore[no-untyped-def]
    return next(item for item in proposals(rules) if item.name == name)


class TestIndexingEvidence:
    def test_an_input_indexing_one_container_is_proposed_after_it(self) -> None:
        found = only(one("return save.Atoms[floor(t)] * save.Atoms[t]", ["t"]))
        assert found.container == "save.Atoms"
        assert found.proposed == "atom"
        assert found.rank == 1

    def test_a_single_site_ranks_below_a_repeated_one(self) -> None:
        assert only(one("return save.Boats[t]", ["t"])).rank == 2
        assert only(one("return save.Boats[t] + save.Boats[floor(t)]", ["t"])).rank == 1

    def test_two_containers_are_absent_evidence_not_weak_evidence(self) -> None:
        # The input is doing two jobs, or one match is a coincidence, and nothing
        # here can tell which. `Summoning`'s `t` indexes fifteen across the
        # function, which is exactly why a name is never keyed by function alone.
        found = only(one("return save.Boats[t] + CustomLists.Owlz[floor(t)]", ["t"]))
        assert found.container is None
        assert found.proposed is None

    def test_a_temporary_is_not_a_container(self) -> None:
        # `e[t]` says nothing: `e` is whatever the compiler last parked there.
        assert only(one("return e[t]", ["t"])).container is None

    def test_a_plural_container_is_proposed_in_the_singular(self) -> None:
        # The input is one of them, not all of them.
        assert only(one("return save.Boats[t] + save.Boats[t]", ["t"])).proposed == "boat"

    def test_the_player_list_is_proposed_as_a_player(self) -> None:
        # The mechanical rule gives `getPlayersUsername`, which is what the list
        # is called rather than what an entry in it is.
        formula = "return save.GetPlayersUsernames[t] + save.GetPlayersUsernames[t]"
        assert only(one(formula, ["t"])).proposed == "player"


class TestOtherEvidence:
    def test_literals_it_is_compared_against_are_recorded(self) -> None:
        found = only(one('return if t == "MINING" then 1 else 0', ["t"]))
        assert found.literals == ['"MINING"']
        assert found.rank == 3

    def test_a_call_site_argument_is_recorded_against_the_right_input(self) -> None:
        # `Fn("Rule", a, b)`: the first argument selects the branch, so argument
        # two is input one. Same off-by-one as decision 59.
        rules = {
            "Fn.Rule": RuleRecord(formula="return t + i", params=["t", "i"]),
            "Other.Caller": RuleRecord(formula='return Fn("Rule", save.UserInfo[0], 7)'),
        }
        found = {item.name: item for item in proposals(rules) if item.rule == "Fn.Rule"}
        assert found["t"].arguments == ["save.UserInfo[0]"]
        assert found["i"].arguments == ["7"]

    def test_an_input_with_nothing_behind_it_keeps_its_letter(self) -> None:
        found = only(one("return t * 2", ["t"]))
        assert found.rank == 4
        assert found.proposed is None


class TestTheReport:
    def test_nothing_without_a_proposal_reaches_the_round(self, tmp_path: Path) -> None:
        rules = {
            "Fn.Named": RuleRecord(formula="return save.Boats[t] + save.Boats[t]", params=["t"]),
            "Fn.Bare": RuleRecord(formula="return t * 2", params=["t"]),
        }
        path = tmp_path / "logic-inputs.md"
        assert write_report(proposals(rules), path, "1.20a") == 1
        page = path.read_text(encoding="utf-8")
        assert "`Fn.Named`" in page
        assert "`Fn.Bare`" not in page

    def test_the_unnamed_count_is_reported_rather_than_hidden(self, tmp_path: Path) -> None:
        # The number of inputs nothing explains is a result, not a backlog.
        rules = {"Fn.Bare": RuleRecord(formula="return t * 2", params=["t"])}
        path = tmp_path / "logic-inputs.md"
        write_report(proposals(rules), path, "1.20a")
        assert "**1 have none at all**" in path.read_text(encoding="utf-8")
