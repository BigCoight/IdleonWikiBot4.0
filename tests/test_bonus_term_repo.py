"""What the stat formulas read, as one repository: every entry of the file a row, each reading a
repository the bot builds."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.bonus_term_repo import BonusTermRepo


def test_every_term_is_a_row_of_its_kind_and_names_a_repository_the_bot_builds(newest: Callable[[], Version]) -> None:
    terms = Loader.for_version(newest()).get(BonusTermRepo)
    kinds = {one.kind for one in terms.as_list}
    assert kinds == {"source", "total"}
    names = {one.__name__ for one in all_repositories()}
    reading = terms.as_list
    assert reading and all(one.repository in names for one in reading)
    assert all(one.evidence for one in reading)
    # The game's code shows most terms' repository: the list the called branch reads is a section of it.
    assert sum(one.read_from_code for one in reading) >= len(reading) // 3
    assert all(one.lists for one in reading if one.read_from_code)
