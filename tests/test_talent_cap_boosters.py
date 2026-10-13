"""The talents that raise another talent's highest level, read from the cap assignments.

The reader is checked on snippets written the way the minified bundle writes
them; the talents on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.talent_cap_boosters import read_talent_cap_boosters
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.talent import talent_rows

CAP = 'a.engine.getGameAttribute("SkillLevelsMAX")'


def read(body: str) -> dict[str, object]:
    source = f"function f(){{{body}}}".encode()
    return dict(read_talent_cap_boosters(parse(source).root_node, source))


def test_each_kind_of_booster() -> None:
    record = read(
        f"{CAP}[10]=100+(k._customBlock_GetTalentNumber(1,81)+p._customBlock_getbonus2(1,51,-1));"
        f"{CAP}[87]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,114),"
        f'c.asNumber(a.engine.getGameAttribute("CauldronInfo")[0][1])),{CAP}[87]);'
        f"{CAP}[10]=100+(k._customBlock_GetTalentNumber(1,81)+p._customBlock_getbonus2(1,51,-1));"
    )
    assert record == {"talents": {
        "10": {"base": 100, "boosters": [{"talent": 81, "bonus": 1}, {"talent": 51, "bonus": 1, "account": True}]},
        "87": {"base": 100, "boosters": [{"talent": 114, "bonus": 1, "cauldron": 0, "bubble": 1}]},
    }}


def test_a_term_of_no_known_kind_is_refused() -> None:
    with pytest.raises(FactNotFound, match="none of the known kinds"):
        read(f"{CAP}[10]=100+(k._customBlock_GetTalentNumber(1,81)+Lv0[3]);")


def test_fist_of_rage_is_raised_by_three_talents(extracted: Callable[[str], Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows[10]["capRaisedBy"] == ["STR Summore", "Overblown Testosterone", "Eternal Str"]
    assert rows[10]["capBase"] == 100
    assert sum("capRaisedBy" in row for row in rows.values()) == 12


def test_a_talent_lists_the_stats_its_bonuses_add_to(extracted: Callable[[str], Version]) -> None:
    rows = {row["name"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows["Brute Efficiency"]["feeds"] == [{"stat": "Cooking Efficiency", "bonus": 1},
                                                  {"stat": "Fishing Efficiency", "bonus": 1},
                                                  {"stat": "Mining Efficiency", "bonus": 1}]


def test_an_enhanced_talent_names_the_bonus_that_turns_it_on(extracted: Callable[[str], Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows[42]["enhancedAt"] == {"by": "Enhancement Eclipse", "bonus": 25}
    assert sum("enhancedAt" in row for row in rows.values()) == 10
