"""A fresh account as a rule reads it: each game attribute's starting value, and the save lists the game fills
on a new save's first load."""

from __future__ import annotations

from typing import Protocol

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.initialised_lists import initialised_rows
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.plumbing.rules.new_save_lists import (
    NewSaveLists,
    NewSaveListsRecord,
)
from idleonwikibot.repos._core.rule_runs import new_save_lists, starting_values
from idleonwikibot.repos._core.version import Version

GET = 'a.engine.getGameAttribute("{}")'
SCRATCH = GET.format("DummyList2")
RESET = "t=[],(e=a.engine).gameAttributes.h.DummyList2=t"


def filled(body: str, name: str = "Sushi") -> bytes:
    return f"function f(){{if(0=={GET.format(name)}.length){{{body}}}}}".encode()


def test_each_row_is_its_loops_and_pushes_in_order() -> None:
    push = f"{GET.format('Sushi')}.push({SCRATCH})"
    source = filled(
        f"for({RESET},i=0;3>i;)i++,{SCRATCH}.push(-1);"
        f"for({push},{RESET},{SCRATCH}.push(0),{SCRATCH}.push(5),i=0;2>i;)i++,{SCRATCH}.push(1);{push}"
    )
    assert initialised_rows(parse(source).root_node, source, "Sushi") == [[-1, -1, -1], [0, 5, 1, 1]]


def test_a_push_of_anything_else_refuses_the_list() -> None:
    source = filled(f"{RESET};{GET.format('Sushi')}.push(7)")
    with pytest.raises(FactNotFound):
        initialised_rows(parse(source).root_node, source, "Sushi")


def test_a_list_the_code_never_fills_is_left_out() -> None:
    source = filled(f"{RESET};{GET.format('Other')}.push({SCRATCH})", name="Other")
    assert NewSaveLists(("Sushi", "Other"))(parse(source).root_node, source) == {"lists": {"Other": [[]]}}


class _Build(Protocol):
    """``tmp_build``: a throwaway build of the sections named."""

    def __call__(self, **sections: Json) -> Version: ...


#: Game attributes as ``_gameattributes`` holds them: a list of texts, an empty list, a number, a zero, a map.
ATTRIBUTES: list[Json] = [
        {"key": "Number2Letter", "starts": ["_", "a", "b"], "startingLength": 3},
        {"key": "Sushi", "starts": [], "startingLength": 0},
        {"key": "PlayerHP", "starts": 20.0},
        {"key": "Unset", "starts": 0.0},
        {"key": "Texts", "starts": [{"__type__": "MbsMapElement", "key": "a", "value": "1a"}]},
]


def test_attributes_start_as_the_game_declares_them(tmp_build: _Build) -> None:
    version = tmp_build(_gameattributes=ATTRIBUTES)
    # An empty list and a map are the new-account table's to answer; a zero is its own default.
    assert starting_values(version) == {"Number2Letter": ["_", "a", "b"], "PlayerHP": 20.0}


def test_a_new_saves_lists_are_its_rows() -> None:
    assert new_save_lists(NewSaveListsRecord(lists={"Sushi": [[-1, -1], [0]]})) == {"Sushi": [[-1, -1], [0]]}
    assert new_save_lists(None) == {}
