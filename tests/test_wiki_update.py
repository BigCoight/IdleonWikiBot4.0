"""``wiki-update``: which data pages a run sends, and what it checks afterwards."""

from __future__ import annotations

import json
from collections.abc import Iterator
from typing import Any

import pytest

from idleonwikibot.core.wiki import update_checks
from idleonwikibot.core.wiki.client import Revision, WikiError
from idleonwikibot.core.wiki.data_page import JSON_MODEL, DataPage
from idleonwikibot.core.wiki.update_plan import State, classify

TITLE = "Module:Thing/data.json"


def _page(rows: list[Any], build: Any = "1.22", **extra: Any) -> DataPage:
    body = {"_generated": {"from": build}, "rows": rows, **extra}
    return DataPage(TITLE, json.dumps(body), JSON_MODEL, "Thing-data.json")


def _live(rows: list[Any], user: str = "Bot", build: Any = "1.22", **extra: Any) -> Revision:
    body = {"_generated": {"from": build}, "rows": rows, **extra}
    # The wiki lays JSON out with tabs and writes -1.0 as -1.
    return Revision(7, user, json.dumps(body, indent="\t"))


def test_a_page_with_the_same_rows_is_not_sent() -> None:
    entry = classify(_page([1.0, {"a": -1.0}]), _live([1, {"a": -1}]), "1.22", "Bot")
    assert entry.state is State.UNCHANGED


def test_a_new_build_label_alone_is_not_a_change() -> None:
    entry = classify(_page([1], build="1.22"), _live([1], build="1.21"), "1.22", "Bot")
    assert entry.state is State.UNCHANGED


def test_a_number_beyond_a_double_compares_by_its_double() -> None:
    # PHP prints 47439925651208488 as 47439925651208490; the same number.
    entry = classify(
        _page([47439925651208488]), _live([47439925651208490]), "1.22", "Bot"
    )
    assert entry.state is State.UNCHANGED


def test_a_page_missing_from_the_wiki_is_created() -> None:
    assert classify(_page([1]), None, "1.22", "Bot").state is State.NEW


def test_a_changed_page_is_sent_and_says_how_many_rows() -> None:
    entry = classify(_page([1, 2, 3]), _live([1, 2]), "1.22", "Bot")
    assert entry.state is State.CHANGED
    assert "rows: +1 -0 rows" in entry.note


def test_an_editors_revision_stops_the_page_and_names_them() -> None:
    entry = classify(_page([1, 2]), _live([1], user="Eleven"), "1.22", "Bot")
    assert entry.state is State.EDITED
    assert "Eleven" in entry.note


def test_an_editors_revision_with_the_bots_rows_is_nothing_to_overwrite() -> None:
    entry = classify(_page([1]), _live([1], user="Eleven"), "1.22", "Bot")
    assert entry.state is State.UNCHANGED


def test_take_over_sends_an_edited_page() -> None:
    entry = classify(
        _page([1, 2]), _live([1], user="Eleven"), "1.22", "Bot", take_over=[TITLE]
    )
    assert entry.state is State.CHANGED


def test_a_dry_run_that_could_not_log_in_does_not_call_anything_edited() -> None:
    entry = classify(_page([1, 2]), _live([1], user="Eleven"), "1.22", "")
    assert entry.state is State.CHANGED


def test_a_page_on_another_build_is_left_alone_until_included() -> None:
    old = _live([1], build="1.21")
    assert classify(_page([1, 2]), old, "1.22", "Bot").state is State.OTHER_BUILD
    assert (
        classify(_page([1, 2]), old, "1.22", "Bot", include=[TITLE]).state
        is State.CHANGED
    )


def test_events_add_an_edition_but_do_not_move_one() -> None:
    live = _live([1], build={"A": "1.00"})
    assert (
        classify(_page([1, 2], build={"A": "1.00", "B": "1.22"}), live, "1.22", "Bot").state
        is State.CHANGED
    )
    assert (
        classify(_page([1, 2], build={"A": "1.22"}), live, "1.22", "Bot").state
        is State.OTHER_BUILD
    )


def test_a_page_that_would_lose_a_key_is_held() -> None:
    live = _live([1], extra=[5])
    entry = classify(_page([1, 2]), live, "1.22", "Bot")
    assert entry.state is State.DROPS
    assert "extra: DROPPED" in entry.note
    assert classify(_page([1, 2]), live, "1.22", "Bot", include=[TITLE]).state is State.CHANGED


def test_skip_leaves_a_page_alone() -> None:
    assert classify(_page([1, 2]), _live([1]), "1.22", "Bot", skip=[TITLE]).state is State.SKIPPED


class TestRender:
    def test_each_sign_of_a_bad_render_is_named(self) -> None:
        html = '<span class="error">x</span> &lt;BAD NUMBER&gt; 1 in INF'
        assert update_checks.problems(html) == ["error", "<BAD NUMBER>", "1 in INF"]

    def test_a_clean_render_has_none(self) -> None:
        assert update_checks.problems("<p>12 K</p>") == []

    def test_a_query_of_a_table_is_found_in_wikitext_and_lua(self) -> None:
        assert update_checks._queries("{{#cargo_query:tables=Sushi|fields=a}}", "Sushi")
        assert update_checks._queries("cargo.query('Sushi', {})", "Sushi")
        assert update_checks._queries("tables = 'SushiUpgrades, Sushi'", "Sushi")
        assert not update_checks._queries("see the Sushi page", "Sushi")

    def test_the_sample_keeps_every_system_article_and_a_few_of_the_rest(self) -> None:
        pages = [f"Item {n}" for n in range(400)]
        picked = update_checks.chosen(pages + ["Bosses"], ["Bosses"], False)
        assert "Bosses" in picked
        assert len(picked) == 1 + update_checks.SAMPLE
        assert update_checks.chosen(pages, [], True) == sorted(pages)


class _Wiki:
    """A wiki whose pages render with an error already (Old), with one only after the change (New), or never."""

    def read(self, title: str) -> str | None:
        return None if title == "Gone" else "{{#invoke:Thing|table}}"

    def rendered(self, title: str) -> str:
        return '<span class="error">old</span>' if title == "Old" else "<p>fine</p>"

    def rendered_with(self, title: str, text: str, swapped: str, swapped_text: str, model: str) -> str:
        assert (swapped, model) == (TITLE, JSON_MODEL)
        return '<span class="error">x</span>' if title in ("Old", "New") else "<p>fine</p>"


def test_a_page_the_new_data_would_break_is_named_before_anything_is_sent() -> None:
    # A problem the live page shows already is not the new data's; a page gone is skipped.
    found = update_checks.would_break(_Wiki(), _page([1]), ["Old", "New", "Fine", "Gone"])  # type: ignore[arg-type]
    assert found == {"New": ["error"]}


class _Counting(_Wiki):
    """The same wiki, counting how often each page is rendered as it stands."""

    def __init__(self) -> None:
        self.renders: list[str] = []

    def rendered(self, title: str) -> str:
        self.renders.append(title)
        return super().rendered(title)


def test_a_clean_page_is_rendered_once_and_only_a_problem_is_compared_with_the_page_as_it_stands() -> None:
    wiki = _Counting()
    update_checks.would_break(wiki, _page([1]), ["Fine", "New", "Old"])  # type: ignore[arg-type]
    assert sorted(wiki.renders) == ["New", "Old"]


def test_a_parse_the_edge_refused_is_tried_again_and_any_other_refusal_is_not(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(update_checks, "PAUSE", 0.0)
    answers: Iterator[WikiError | str] = iter(
        [WikiError("api: HTTP Error 520: <none>"), WikiError("api: HTTP Error 502: x"), "<p>ok</p>"]
    )

    def call() -> str:
        answer = next(answers)
        if isinstance(answer, WikiError):
            raise answer
        return answer

    assert update_checks._retried(call) == "<p>ok</p>"
    with pytest.raises(WikiError, match="readonly"):
        update_checks._retried(lambda: (_ for _ in ()).throw(WikiError("readonly")))


class TestChangedReaders:
    OLD = '{"items": [{"internalName": "A1", "name": "Alpha", "price": 1}, {"internalName": "B1", "name": "Beta", "price": 2}]}'

    def test_only_the_rows_that_differ_name_the_pages_to_check(self) -> None:
        new = '{"items": [{"internalName": "B1", "name": "Beta", "price": 2}, {"internalName": "A1", "name": "Alpha", "price": 9}]}'
        touched, names = update_checks.changed_names(self.OLD, new)
        assert "Alpha" in touched and "Beta" not in touched
        assert names == {"Alpha", "Beta"}

    def test_a_whole_float_is_the_same_row_as_its_integer(self) -> None:
        new = self.OLD.replace('"price": 1}', '"price": 1.0}')
        assert update_checks.changed_names(self.OLD, new)[0] == set()

    def test_a_renamed_row_names_both_its_old_page_and_its_new_one(self) -> None:
        new = self.OLD.replace("Alpha", "Omega")
        assert {"Alpha", "Omega"} <= update_checks.changed_names(self.OLD, new)[0]

    def test_tables_rows_count_too(self) -> None:
        old = '{"_tables": {"t": {"rows": [{"name": "X", "v": 1}, {"name": "Y", "v": 1}]}}}'
        new = old.replace('"X", "v": 1', '"X", "v": 2')
        assert update_checks.changed_names(old, new)[0] >= {"X"}

    def test_a_page_about_an_unchanged_row_is_left_out_but_a_list_page_and_a_changed_row_are_kept(self) -> None:
        names = {f"I{n}": f"Item {n}" for n in range(300)} | {"A1": "Alpha"}
        new = self.OLD.replace('"price": 1}', '"price": 9}')
        readers = [*names.values(), "All items"]
        picked = update_checks.affected(readers, self.OLD, new, names)
        assert {"Alpha", "All items"} <= set(picked)
        assert len(picked) == 2 + update_checks.UNCHANGED_SAMPLE

    def test_an_item_id_in_a_row_names_the_items_page(self) -> None:
        old = '{"sources": [{"item": "I7", "kind": "Drop"}, {"item": "I8", "kind": "Drop"}]}'
        new = old.replace('"I7", "kind": "Drop"', '"I7", "kind": "Vendor"')
        names = {f"I{n}": f"Item {n}" for n in range(300)}
        picked = update_checks.affected(list(names.values()), old, new, names)
        assert "Item 7" in picked
        assert len(picked) == 1 + update_checks.UNCHANGED_SAMPLE

    def test_a_row_whose_position_alone_moved_is_unchanged(self) -> None:
        old = '{"sources": [{"item": "I7", "kind": "Drop", "ordering": 3}]}'
        new = old.replace('"ordering": 3', '"ordering": 4')
        assert update_checks.changed_names(old, new)[0] == set()
