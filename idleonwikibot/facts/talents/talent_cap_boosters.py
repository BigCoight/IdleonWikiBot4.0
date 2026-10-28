"""The talents that raise another talent's highest level: ``SkillLevelsMAX[t] = 100 + ...``.

The game sets a raised cap in code, one assignment per talent::

    SkillLevelsMAX[10] = 100 + (GetTalentNumber(1, 81) + (GetTalentNumber(2, 143) + getbonus2(1, 51, -1)))
    SkillLevelsMAX[87] = Math.max(100 + Math.min(GetTalentNumber(1, 114), CauldronInfo[0][1]), SkillLevelsMAX[87])

so this reads each: the base and, term by term, the talent that adds and
which of its bonuses (``GetTalentNumber(k, n)``: bonus ``k`` of talent ``n``;
``getbonus2(k, n, -1)``: the same, read across the account's characters;
``Math.min(GetTalentNumber(k, n), CauldronInfo[c][b])``: the same, up to the
level of bubble ``b`` of cauldron ``c``). The same assignment written in several
places is read once.
"""

from __future__ import annotations

from typing import NotRequired, TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Terms
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.values import number, rows, table, whole
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

TALENT = {"bonus": Int(), "talent": Int()}
BUBBLE = {**TALENT, "cauldron": Int(), "bubble": Int()}

#: A raised cap: a base and the talents adding to it, each one of three kinds.
CAP = Terms(kinds=(
    ("GetTalentNumber($bonus, $talent)", TALENT),
    ("getbonus2($bonus, $talent, -1)", TALENT),
    ("min(GetTalentNumber($bonus, $talent), CauldronInfo[$cauldron][$bubble])", BUBBLE),
    ("min(CauldronInfo[$cauldron][$bubble], GetTalentNumber($bonus, $talent))", BUBBLE),
))

#: An assignment to a talent's highest level; where the code keeps the higher,
#: inside ``Math.max(..., <a floor>)``.
RAISED = (
    "SkillLevelsMAX[$raised] = $cap",
    "SkillLevelsMAX[$raised] = max($cap, $_)",
)


def _booster(term: dict[str, Json]) -> dict[str, Json]:
    found: dict[str, Json] = {"talent": term["talent"], "bonus": term["bonus"]}
    if term["kind"] == 1:
        found["account"] = True
    if number(term, "kind") >= 2:
        found.update(cauldron=term["cauldron"], bubble=term["bubble"])
    return found


def _record(read_all: Json) -> Record:
    """Each raised talent: its base and each talent adding to it.

    Raises:
        FactNotFound: If no cap is raised, or one is raised two ways.
    """
    talents: dict[str, Json] = {}
    for one in rows(read_all):
        cap = table(one["cap"])
        if cap["base"] is None or not cap["terms"]:
            continue
        read: Json = {"base": whole(cap["base"]), "boosters": [_booster(term) for term in rows(cap, "terms")]}
        raised = str(one["raised"])
        if raised in talents and talents[raised] != read:
            raise FactNotFound(f"talent {raised}'s cap is raised two different ways")
        talents[raised] = read
    if not talents:
        raise FactNotFound("no talent's cap is raised by another talent")
    return {"talents": talents}


class BoosterRow(TypedDict):
    """One of ``CapRow.boosters``."""

    talent: int
    bonus: int
    account: NotRequired[bool]
    cauldron: NotRequired[int]
    bubble: NotRequired[int]


class CapRow(TypedDict):
    """One of ``TalentCapBoostersRecord.talents``."""

    base: int
    boosters: list[BoosterRow]

class TalentCapBoostersRecord(Model):
    """The ``talent_cap_boosters`` record: each raised talent by id."""

    talents: dict[str, CapRow]


#: The talents that raise another talent's highest level.
TALENT_CAP_BOOSTERS = Fact(
    name="talent_cap_boosters",
    at=WHOLE_FILE,
    about="the talents that raise another talent's highest level",
    read=Collect(
        RAISED, holes={"raised": Int(), "cap": CAP}, anchor=Literal("SkillLevelsMAX"), record=_record,
    ),
    gives=TalentCapBoostersRecord,
    place=Place("Talents"),
)
