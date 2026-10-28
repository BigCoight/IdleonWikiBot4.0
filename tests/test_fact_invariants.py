"""What holds for every fact on every archived build, read from its stored history.

``facts-history`` runs each fact on every build the archive holds and keeps what
it read; these tests check that record, so no test parses a bundle or names a
build. A fact whose declaration changed since its history was written fails
first, naming the command that brings it up to date.
"""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.extract.fact_history import History, declaration_hash, load
from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.facts._core.registry import all_facts

FACTS = all_facts()
HELD = {fact.name: load(fact.name) for fact in FACTS}

pytestmark = pytest.mark.skipif(
    not any(HELD.values()), reason="no fact history here: run `facts-history` in this checkout"
)


def _history(fact: Fact[Any]) -> History:
    history = HELD[fact.name]
    if history is None:
        pytest.fail(f"{fact.name} has no history: run `facts-history --only {fact.name}`")
    return history


@pytest.mark.parametrize("fact", FACTS, ids=lambda fact: fact.name)
def test_the_history_is_of_the_declaration_as_it_stands(fact: Fact[Any]) -> None:
    assert _history(fact).declaration == declaration_hash(fact), (
        f"{fact.name} changed since its history was written: run `facts-history --only {fact.name}`"
    )


@pytest.mark.parametrize("fact", FACTS, ids=lambda fact: fact.name)
def test_a_fact_that_read_a_build_reads_every_later_one(fact: Fact[Any]) -> None:
    # A rewrite of the code is a further shape, never a replacement: see facts/shapes/variants.py.
    assert _history(fact).lost() == []


@pytest.mark.parametrize("fact", FACTS, ids=lambda fact: fact.name)
def test_a_fact_reads_the_newest_build_unless_the_game_removed_it(fact: Fact[Any]) -> None:
    newest = _history(fact).builds[-1]
    if fact.retired_in is not None:
        assert newest.value is None, f"{fact.name} is declared retired in {fact.retired_in} and still reads"
    else:
        assert newest.value is not None, f"{fact.name} refuses {newest.label}: {newest.refused}"


@pytest.mark.parametrize("fact", FACTS, ids=lambda fact: fact.name)
def test_every_value_read_fits_the_model_and_holds_something(fact: Fact[Any]) -> None:
    for record in _history(fact).values.values():
        fact.validate(record)
        assert record not in ({}, [], None), f"{fact.name} read an empty record"
