"""Update day from the app: the checklist, the publish steps, ``new-fact`` and the question button."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.app import publish, update_view
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.store import update_checklist
from idleonwikibot.core.store.report import AT_THE_TIME, REDERIVED
from idleonwikibot.core.tools import new_fact
from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.changelog_page.titles import DATA_FILE, data_title
from idleonwikibot.core.wiki.trees import Tree, folder_of


class FakeWiki:
    """The calls publishing makes, against pages held in a dict."""

    def __init__(self, pages: dict[str, str] | None = None, account: str = "Bot") -> None:
        self.pages = dict(pages or {})
        self.account = account
        self.edits: list[str] = []

    def read_many(self, titles: list[str]) -> dict[str, str | None]:
        return {title: self.pages.get(title) for title in titles}

    def edit(self, title: str, text: str, summary: str, content_model: str = "") -> None:
        self.pages[title] = text
        self.edits.append(title)


# ----------------------------------------------------------------------
# the checklist


def test_a_tick_survives_a_restart(tmp_path: Path) -> None:
    update_checklist.mark("1.22", "changelog", True, tmp_path)
    reloaded = update_checklist.load("1.22", tmp_path)
    assert set(reloaded.ticked) == {"changelog"}
    update_checklist.mark("1.22", "changelog", False, tmp_path)
    assert update_checklist.load("1.22", tmp_path).ticked == {}


def test_a_step_that_is_not_on_the_list_is_refused(tmp_path: Path) -> None:
    with pytest.raises(KeyError):
        update_checklist.mark("1.22", "pushed", True, tmp_path)


def test_the_page_measures_its_steps_and_opens_on_the_first_left(tmp_path: Path) -> None:
    update_checklist.mark("1.22", "changelog", True, tmp_path / "updates")
    page = update_view.page("1.22", tmp_path / "exported", tmp_path, tmp_path / "updates", tmp_path / "history")
    states = {one.key: one for one in page.steps}
    assert states["captured"].done
    assert not states["tables"].done  # no lists to count
    assert not states["facts"].done  # no history holds 1.22
    assert states["changelog"].done and states["changelog"].when
    assert page.next_step == "tables"
    assert any("not-yet-read --version 1.22" in one for one in page.missing)


# ----------------------------------------------------------------------
# the change list and the sandbox pass


def _plan(drafts: list[publish.Draft]) -> publish.Plan:
    return publish.Plan("subjects", "1.22", drafts)


def test_a_data_page_is_compared_as_the_wiki_lays_it_out() -> None:
    # The wiki re-lays JSON out on save: the same rows, other whitespace.
    same = publish.Draft("Module:Tome/data.json", '{"a": [1, 2]}', '{\n\t"a": [\n\t\t1,\n\t\t2\n\t]\n}', json=True)
    assert publish.changed_lines(same) == []
    whole = publish.Draft("Module:Tome/data.json", '{"a": 4.0, "b": 0.5}', '{"a": 4, "b": 0.5}', json=True)
    assert publish.changed_lines(whole) == []
    moved = publish.Draft("Module:Tome/data.json", '{"a": [1, 3]}', '{"a": [1, 2]}', json=True)
    kinds = [kind for kind, _ in publish.changed_lines(moved)]
    assert kinds.count("-") == 1 and kinds.count("+") == 1


def test_the_change_list_draws_removed_red_and_added_green() -> None:
    draft = publish.Draft("Changelog/1.22/Items", "a\nb\nnew\n", "a\nb\nold\n")
    text = publish.change_list_text(_plan([draft]), "Bot")
    assert "== [[:Changelog/1.22/Items]] ==" in text
    assert "[[User:Bot/sandbox/1.22/Changelog/1.22/Items]]" in text
    assert '| style="color:#b31d28" | <nowiki>old</nowiki>' in text
    assert '| style="color:#22863a" | <nowiki>new</nowiki>' in text


def test_a_sandbox_copy_is_not_categorised() -> None:
    draft = publish.Draft("Changelog/1.22/Items", upload.wrap("text", "1.22"), None)
    assert "[[:Category:" in publish.sandbox_text(draft)
    assert "[[Category:" not in publish.sandbox_text(draft)


def test_the_sandbox_pass_writes_only_inside_the_sandbox_and_records_it(tmp_path: Path) -> None:
    wiki = FakeWiki()
    plan = _plan([publish.Draft("Module:Tome/data.json", '{"a": 1}', None, json=True)])
    record = publish.write_sandbox(wiki, plan, tmp_path)  # type: ignore[arg-type]
    assert wiki.edits == ["User:Bot/sandbox/1.22/Module:Tome/data.json (laid out)", "User:Bot/sandbox/1.22/Changes/Subjects"]
    assert record["pages"] == {"Module:Tome/data.json": publish.digest('{"a": 1}')}
    assert publish.load_record("1.22", "subjects", tmp_path) == record


def test_the_sandbox_pass_needs_a_login(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="login"):
        publish.write_sandbox(FakeWiki(account=""), _plan([]), tmp_path)  # type: ignore[arg-type]


def test_a_publish_is_refused_without_the_sandbox_pass_or_after_it_moved(tmp_path: Path) -> None:
    plan = _plan([publish.Draft("Module:Tome/data.json", '{"a": 1}', None, json=True)])
    with pytest.raises(publish.SandboxStale, match="no sandbox pass"):
        publish.check_sandboxed(plan, tmp_path)
    publish.write_sandbox(FakeWiki(), plan, tmp_path)  # type: ignore[arg-type]
    publish.check_sandboxed(plan, tmp_path)
    moved = _plan([publish.Draft("Module:Tome/data.json", '{"a": 2}', None, json=True)])
    with pytest.raises(publish.SandboxStale, match="Module:Tome/data.json"):
        publish.check_sandboxed(moved, tmp_path)


def _changelog_tree(tmp_path: Path, mode: str) -> Path:
    root = folder_of(tmp_path / "1.22", Tree.CHANGES)
    changes.write_pair(root, "1.21", "1.22", mode)
    (root / DATA_FILE).write_text('{"old": "1.21", "new": "1.22", "areas": []}', encoding="utf-8")
    return tmp_path


def test_the_changelog_plan_holds_only_pages_that_would_change(tmp_path: Path) -> None:
    exported = _changelog_tree(tmp_path, REDERIVED)
    data, hub = data_title("1.22"), changes.hub_title("1.22")
    plan_all = publish.changelog_drafts(FakeWiki(), exported, "1.22")  # type: ignore[arg-type]
    assert [one.title for one in plan_all.drafts] == [data, hub]
    # The same value as the wiki lays it out, and a page that is only ever created.
    live = {data: '{"areas":[],"new":"1.22","old":"1.21"}', hub: "x"}
    plan = publish.changelog_drafts(FakeWiki(live), exported, "1.22")  # type: ignore[arg-type]
    assert plan.drafts == []


def test_a_changelog_compared_at_the_time_is_refused(tmp_path: Path) -> None:
    exported = _changelog_tree(tmp_path, AT_THE_TIME)
    with pytest.raises(ValueError, match=AT_THE_TIME):
        publish.changelog_drafts(FakeWiki(), exported, "1.22")  # type: ignore[arg-type]


def test_the_chain_stops_at_the_first_failure_and_ticks_what_succeeded(tmp_path: Path) -> None:
    ran: list[str] = []

    def run(argv: list[str]) -> int:
        ran.append(argv[3])
        return 1 if argv[3] == "wiki-update" else 0

    argvs = [(batch, publish.command_for(batch, "1.22", True, ["User:Bot/sandbox/1.22/Changelog/1.22"]))
             for batch in publish.BATCHES]
    assert publish.run_chain("1.22", argvs, run, tmp_path) == 1
    assert ran == ["wiki-upload", "wiki-update"]
    assert set(update_checklist.load("1.22", tmp_path).ticked) == {"changelog"}


def test_each_batch_runs_its_own_command() -> None:
    assert publish.command_for("changelog", "1.22", True)[3:] == [
        "wiki-upload", "--tree", "changes", "--version", "1.22", "--upload", "--yes"]
    assert publish.command_for("subjects", "1.22", False)[3:] == ["wiki-update", "--version", "1.22"]
    assert publish.command_for("images", "1.22", True, ["P"])[3:] == [
        "wiki-files", "--version", "1.22", "--new-art", "--red-links-from", "P", "--upload"]
    assert publish.ordered(["images", "changelog"]) == ["changelog", "images"]


def test_publishing_asks_for_the_batch_typed_back_only_when_it_uploads() -> None:
    from idleonwikibot.core.app import commands, runner

    spec = commands.find("wiki-publish")
    assert runner.confirmation_phrase(spec, {"batch": "subjects"}) is None
    assert runner.confirmation_phrase(spec, {"batch": "subjects", "sandbox": "on"}) is None
    assert runner.confirmation_phrase(spec, {"batch": "subjects", "upload": "on"}) == "subjects"
    with pytest.raises(runner.ConfirmationError, match="live wiki"):
        runner.check_confirmation(spec, {"batch": "subjects", "upload": "on", "confirm": "changelog"})


# ----------------------------------------------------------------------
# new-fact


CODE = '5==this._Qinfo[7]&&(this._DummyText="Hey_now!",this._DummyText2="balls..._Come_back!")'


def _root(tmp_path: Path) -> Path:
    (tmp_path / "tests").mkdir()
    return tmp_path


def test_the_code_around_a_string_is_the_largest_expression_in_its_statement() -> None:
    bundle = f"function a(){{{CODE};var x=1}}".encode()
    assert new_fact.code_around(parse(bundle).root_node, bundle, "balls..._Come_back!") == CODE


def test_a_string_the_code_holds_twice_is_refused_with_each_place() -> None:
    bundle = b'function a(){f("twice")}function b(){g("twice")}'
    with pytest.raises(new_fact.DraftRefused, match=r'2 times[\s\S]*f\("twice"\)[\s\S]*g\("twice"\)'):
        new_fact.code_around(parse(bundle).root_node, bundle, "twice")


def test_a_drafted_fact_reads_its_own_test_bundle(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _root(tmp_path)
    drafted = new_fact.draft(root, "drafted_limit", "Killroy", "balls..._Come_back!", CODE, "a limit", "1.22")
    written = new_fact.write(drafted)
    assert [one.relative_to(root).as_posix() for one in written] == [
        "idleonwikibot/facts/world_2/killroy/drafted_limit.py",
        "idleonwikibot/repos/world_2/killroy/drafted_limit_record_facts.py",
        "tests/test_fact_drafted_limit.py",
    ]
    assert 'place=Place("Killroy")' in drafted.declaration and 'place = Place("Killroy")' in drafted.repository
    # Imported under the name its test imports it by, then the test is run.
    spec = importlib.util.spec_from_file_location("idleonwikibot.facts.world_2.killroy.drafted_limit", written[0])
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, "idleonwikibot.facts.world_2.killroy.drafted_limit", module)
    spec.loader.exec_module(module)
    held: dict[str, Any] = {}
    exec(compile(drafted.test, str(written[1]), "exec"), held)
    held["test_drafted_limit_reads_the_code_it_was_drafted_from"]()


def test_a_draft_never_overwrites_and_never_reuses_a_name(tmp_path: Path) -> None:
    root = _root(tmp_path)
    (root / "tests" / "test_fact_taken.py").write_text("", encoding="utf-8")
    with pytest.raises(new_fact.DraftRefused, match=r"a fact is already named 'taken'.*exists"):
        new_fact.draft(root, "taken", "Killroy", "balls..._Come_back!", CODE, "", "1.22", taken=frozenset({"taken"}))


def test_a_drafted_fact_names_a_place_the_layout_lists(tmp_path: Path) -> None:
    with pytest.raises(new_fact.DraftRefused, match="no area of places.toml"):
        new_fact.draft(_root(tmp_path), "drafted", "Nowhere", "balls..._Come_back!", CODE, "", "1.22")


# ----------------------------------------------------------------------
# the question button


QUESTION = {
    "about": "TrappingInfo",
    "ask": "What does column 3 of TrappingInfo hold?",
    "known": "It varies by row and nothing reads it by name.",
    "underived": "No formula reads the column.",
}


def test_a_question_is_filed_on_the_written_list(tmp_path: Path) -> None:
    path = tmp_path / "written_questions.toml"
    path.write_text('# head\n\n[[question]]\nabout = "x"\nask = "y"\nknown = "z"\nunderived = "w"\n', encoding="utf-8")
    update_view.file_question(QUESTION, path)
    import tomllib

    held = tomllib.loads(path.read_text(encoding="utf-8"))["question"]
    assert held[-1] == QUESTION and len(held) == 2


def test_a_question_in_this_projects_words_or_with_a_blank_is_refused(tmp_path: Path) -> None:
    path = tmp_path / "written_questions.toml"
    path.write_text("", encoding="utf-8")
    with pytest.raises(update_view.QuestionRefused, match="TrappingRepo"):
        update_view.file_question({**QUESTION, "known": "TrappingRepo leaves it out."}, path)
    with pytest.raises(update_view.QuestionRefused, match="underived"):
        update_view.file_question({**QUESTION, "underived": " "}, path)
    assert path.read_text(encoding="utf-8") == ""


def test_the_recorded_plan_is_what_the_update_page_lists(tmp_path: Path) -> None:
    plan = _plan([publish.Draft("Module:Tome/data.json", '{"a": [1, 3]}', '{"a": [1, 2]}', json=True)])
    publish.write_plan(plan, tmp_path)
    held = publish.load_plan("1.22", "subjects", tmp_path)
    assert held is not None
    assert held["pages"] == [{"title": "Module:Tome/data.json", "new": False, "removed": 1, "added": 1, "note": ""}]
    assert json.loads(json.dumps(held)) == held
