"""Every factor of every stat, and of the functions that consume a named stat, is a source,
a listed non-bonus, or a listed exception: a new build's new term fails here."""

from __future__ import annotations

import tomllib
from collections.abc import Callable
from pathlib import Path
from typing import TypedDict, cast

from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_coverage import stat_coverage, unmapped

CASES = Path(__file__).with_name("stat_coverage_cases.toml")


class _Listed(TypedDict):
    count: int
    factors: list[str]


def _listed() -> dict[str, _Listed]:
    parsed: object = tomllib.loads(CASES.read_text("utf-8"))
    return cast(dict[str, _Listed], parsed)


def test_every_unmapped_factor_is_listed_and_every_listed_one_is_still_unmapped(
        newest: Callable[[], Version]) -> None:
    listed = {rule: set(entry["factors"]) for rule, entry in _listed().items()}
    found = unmapped(stat_coverage(Loader(newest()).get(StatBonusRepo)))
    new = sorted(key for rule, keys in found.items() for key in keys - listed.get(rule, set()))
    gone = sorted(key for rule, keys in listed.items() for key in keys - found.get(rule, set()))
    assert not new, "unmapped: give each a source, a [[working]] entry, or a name:\n" + "\n".join(new)
    assert not gone, "mapped now: take each out of stat_coverage_cases.toml:\n" + "\n".join(gone)


def test_each_listed_count_is_its_list_length() -> None:
    for rule, entry in _listed().items():
        assert entry["count"] == len(entry["factors"]), rule
