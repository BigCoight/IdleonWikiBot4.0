"""A send holds a page whose repositories record a problem the previous build did not."""

from __future__ import annotations

from idleonwikibot.core.store.update_report import new_problems
from idleonwikibot.core.wiki import send_holds
from idleonwikibot.core.wiki.data_page import DataPage
from idleonwikibot.core.wiki.reads_map import ReadsMap
from idleonwikibot.core.wiki.update_plan import Entry, State
from idleonwikibot.models.overrides.wiki.accepted_problems import AcceptedProblemsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.reads import Reads

PAGE = "Module:Menagerie/data.json"
PROBLEM = "Research entries (52, 53, 54, 55) hold [34, 34, 34, 33] values; only the first 33 are read"


def _reads() -> ReadsMap:
    return ReadsMap(pages={PAGE: Reads({"MenagerieRepo"}), "Module:Other/data.json": Reads({"OtherRepo"})},
                    repositories={"MenagerieRepo": Reads({"MenagerieMissionRepo"})})


def test_only_a_problem_the_previous_build_did_not_record_is_new() -> None:
    fresh = new_problems({"MenagerieMissionRepo": [PROBLEM, "old"]}, {"MenagerieMissionRepo": ["old"]})
    assert fresh == {"MenagerieMissionRepo": [PROBLEM]}


def test_a_new_problem_beneath_a_page_holds_it_although_its_rows_are_unchanged() -> None:
    holds = send_holds.problem_holds(_reads(), [PAGE, "Module:Other/data.json"], {"MenagerieMissionRepo": [PROBLEM]}, ())
    assert holds == {PAGE: [f"MenagerieMissionRepo: {PROBLEM}"]}
    entries = [Entry(DataPage(PAGE, "{}"), State.UNCHANGED, None, "")]
    assert [one.state for one in send_holds.held(entries, {}, (), holds)] == [State.NEW_PROBLEM]


def test_an_accepted_problem_holds_nothing_and_one_no_longer_recorded_is_named() -> None:
    accepted = {("MenagerieMissionRepo", PROBLEM)}
    assert send_holds.problem_holds(_reads(), [PAGE], {"MenagerieMissionRepo": [PROBLEM]}, accepted) == {}
    assert send_holds.stale_acceptances({"MenagerieMissionRepo": []}, accepted) == [f"MenagerieMissionRepo: {PROBLEM}"]


def test_every_accepted_problem_says_why_it_stands() -> None:
    assert all(one.why.strip() for one in override_file(AcceptedProblemsFile).problem)
