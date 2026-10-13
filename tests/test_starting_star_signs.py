"""The star signs a new player starts with, read from the code that unlocks them.

The reader is checked on a snippet written the way the minified bundle writes
it; the signs on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.misc.starting_star_signs import read_starting_star_signs
from idleonwikibot.repos.misc.star_sign_repo import StarSignRepo
from idleonwikibot.repos.version import Version

SIGNS = 'a.engine.getGameAttribute("StarSignsUnlocked")'


def read(body: str) -> dict[str, object]:
    source = f"function f(){{{body}}}".encode()
    return read_starting_star_signs(parse(source).root_node, source)


def test_the_signs_unlocked_for_a_player_with_none() -> None:
    record = read(f"0==D.mapCount({SIGNS})&&({SIGNS}.h.The_Buff_Guy=1,{SIGNS}.h.Flexo_Bendo=1);")
    assert record == {"signs": ["The_Buff_Guy", "Flexo_Bendo"]}


def test_no_such_run_is_refused() -> None:
    with pytest.raises(FactNotFound, match="0 different ways"):
        read(f"{SIGNS}.h.The_Buff_Guy=1;")


def test_four_signs_start_unlocked(extracted: Callable[[str], Version]) -> None:
    signs = StarSignRepo.load(extracted("1.22")).as_list
    assert sorted(str(one.name).replace("_", " ") for one in signs if one.starts_unlocked) == [
        "Flexo Bendo", "The Book Worm", "The Buff Guy", "The Fuzzy Dice"]
