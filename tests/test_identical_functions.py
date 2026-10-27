"""No new function repeats another's body.

``review_measure.repeated`` groups functions by their syntax tree, names and
docstrings aside. The package holds none today; a function that repeats another
fails here with both places named, and the shared one is used instead (the
catalogue is ``docs/library.md``). ``EXCEPTIONS`` names the groups left, by the
functions' ``path:name``, and only shrinks.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.checks import review_measure

pytestmark = pytest.mark.guard

EXCEPTIONS: tuple[tuple[str, ...], ...] = ()


def _groups() -> list[tuple[str, ...]]:
    return [tuple(sorted(f"{one.path}:{one.name}" for one in copies)) for copies in review_measure.repeated()]


def test_no_function_repeats_another() -> None:
    new = [group for group in _groups() if group not in EXCEPTIONS]
    assert not new, "functions with one body: keep one in the library and call it:\n" + "\n".join(
        "  " + " == ".join(group) for group in new
    )


def test_a_listed_group_that_was_folded_leaves_the_list() -> None:
    gone = [group for group in EXCEPTIONS if group not in _groups()]
    assert not gone, f"folded: remove the rows: {gone}"
