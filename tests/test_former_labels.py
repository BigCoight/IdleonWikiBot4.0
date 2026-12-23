"""A build's year and the name its pages had before it was renamed, as its changelog page says them."""

from __future__ import annotations

from idleonwikibot.core.store.published import years
from idleonwikibot.core.wiki.changelog_page.titles import former_name
from idleonwikibot.models.overrides.archive.former_labels import FormerLabelsFile
from idleonwikibot.repos._core.overrides.files import override_file


def test_a_build_with_no_day_is_of_the_year_of_the_one_before_it() -> None:
    assert years({"a": None, "b": "2021-12-31", "c": None, "d": "2022-01-02"}) == {"b": "2021", "c": "2021", "d": "2022"}


def test_a_renamed_build_says_what_its_page_was_called() -> None:
    assert (former_name("0.1.13"), former_name("0.2.35")) == ("EA 2021-04-02", "EA2.35")
    assert former_name("1.20b") == ""


def test_no_two_builds_had_one_name() -> None:
    labels = override_file(FormerLabelsFile).labels
    assert len(set(labels.values())) == len(labels)
    assert all(new.startswith("0.") and not old.startswith("0.") for new, old in labels.items())
