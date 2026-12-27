"""A build's changelog page moved between whole and split, and a send refused that would not render."""

from __future__ import annotations

from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.changelog_page import hub
from idleonwikibot.core.wiki.changelog_page.titles import (
    area_text,
    data_title,
    former_name,
    page_text,
    split_text,
)
from idleonwikibot.core.wiki.client import INCLUDE_CAP
from idleonwikibot.models.overrides.archive.former_labels import FormerLabelsFile
from idleonwikibot.repos._core.overrides.files import override_file


def _live(call: str) -> str:
    return upload.wrap(f"An editor's note.\n{call}", "1.26")


def test_a_whole_page_split_keeps_what_an_editor_added() -> None:
    plan = hub.switch_plan(changes.hub_title("1.26"), split_text("1.26"), _live(page_text("1.26")), "1.26")
    assert plan is not None and plan.action is upload.Action.EDIT
    assert split_text("1.26").strip() in plan.text and "An editor's note." in plan.text
    assert page_text("1.26").strip() not in plan.text


def test_a_split_page_goes_back_to_whole() -> None:
    plan = hub.switch_plan(changes.hub_title("1.26"), page_text("1.26"), _live(split_text("1.26")), "1.26")
    assert plan is not None and page_text("1.26").strip() in plan.text


def test_a_page_already_drawing_the_call_or_not_ours_is_left_to_the_plan() -> None:
    title = changes.hub_title("1.26")
    assert hub.switch_plan(title, split_text("1.26"), _live(split_text("1.26")), "1.26") is None
    assert hub.switch_plan(title, split_text("1.26"), page_text("1.26"), "1.26") is None
    assert hub.switch_plan(title, split_text("1.26"), None, "1.26") is None
    assert hub.switch_plan("Changelog/1.26/Areas/World 1", split_text("1.26"), _live(page_text("1.26")), "1.26") is None


def test_a_moved_page_takes_the_call_under_the_builds_new_name() -> None:
    build = next(iter(override_file(FormerLabelsFile).labels))
    was, title = former_name(build), changes.hub_title(build)
    for old, new in ((page_text(was), page_text(build)), (split_text(was), page_text(build))):
        plan = hub.switch_plan(title, new, _live(old), build)
        assert plan is not None and new.strip() in plan.text
        assert old.strip() not in plan.text and "An editor's note." in plan.text


def test_the_build_page_is_created_once_and_json_is_data() -> None:
    assert hub.ownership(changes.hub_title("1.26"), "1.26") is upload.Ownership.CREATED
    assert hub.ownership(data_title("1.26"), "1.26") is upload.Ownership.DATA
    assert hub.ownership("Module:Changelog/builds.json", "1.26") is upload.Ownership.DATA
    assert hub.ownership("Changelog/1.26/Areas/World 1", "1.26") is upload.Ownership.OWNED


class _Measured:
    """A wiki rendering each page at a size, one with a Lua error."""

    def __init__(self, sizes: dict[str, int], failing: str = "") -> None:
        self.sizes, self.failing = sizes, failing

    def include_size(self, title: str, text: str, swapped: str = "", swapped_text: str = "", model: str = "") -> int:
        return self.sizes[title]

    def rendered_with(self, title: str, text: str, swapped: str, swapped_text: str, model: str) -> str:
        return '<span class="scribunto-error">' if title == self.failing else "<div></div>"


def test_a_page_past_the_include_cap_or_with_a_lua_error_is_refused() -> None:
    hub_title, area = changes.hub_title("1.26"), "Changelog/1.26/Areas/World 1"
    pages = [(data_title("1.26"), "{}"), (hub_title, page_text("1.26")), (area, area_text("1.26", "World 1"))]
    wiki = _Measured({hub_title: INCLUDE_CAP + 1, area: 10}, failing=area)
    refused = hub.oversized(wiki, "1.26", pages)  # type: ignore[arg-type]
    assert [one.split(":")[0] for one in refused] == [hub_title, area]
    assert hub.oversized(_Measured({hub_title: 10, area: 10}), "1.26", pages) == []  # type: ignore[arg-type]


def test_nothing_is_measured_without_the_data_page() -> None:
    assert hub.oversized(_Measured({}), "1.26", [(changes.hub_title("1.26"), page_text("1.26"))]) == []  # type: ignore[arg-type]


def test_a_page_stopped_at_the_include_cap_is_refused() -> None:
    hub_title = changes.hub_title("1.26")
    pages = [(data_title("1.26"), "{}"), (hub_title, page_text("1.26"))]
    refused = hub.oversized(_Measured({hub_title: INCLUDE_CAP}), "1.26", pages)  # type: ignore[arg-type]
    assert [one.split(":")[0] for one in refused] == [hub_title]
