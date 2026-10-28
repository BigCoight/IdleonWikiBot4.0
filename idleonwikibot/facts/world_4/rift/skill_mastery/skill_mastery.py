"""Skill Mastery and Construct Mastery, from the Rift's own lists and drawing.

Neither is in a data section. The Rift's behaviour, ``scripts.ActorEvents_481``,
builds both when it starts, as pushes onto lists of its own ``_GenINFO``,
and reads each back by index, each found by the
code that draws it:

- the line templates (``+25%_{_EXP_GAIN`` ...), ``{`` standing for the skill's
  word, put into each with the skill words;
- the total level each line needs, drawn after ``"LV_"``;
- Construct Mastery's levels, drawn before ``"_Total_Lv;"``, and its lines.

**A skill's line is what the Rift's drawing expression produces**, run for each
skill the screen can select and each line (:mod:`facts.shapes.drawn`): the
per-skill replacement for line 1, the card line some skills show instead of
line 2, and Spelunking's own seven lines are all decided inside that
expression, so none of them is re-stated here. The skills the screen can select
are ``0`` to the bound of its ``Math.min(n, ...)`` on the selected skill.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.drawn import Drawing
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The skill word the game pads its list with.
FILLER = "FILLER"


def _record(values: dict[str, Json]) -> Record:
    """Every Skill Mastery line per selectable skill, and Construct Mastery's.

    Raises:
        FactNotFound: If the templates and levels differ in count, or the
            drawing does not run.
    """
    levels, words, drawing = entries(values, "levels"), entries(values, "words"), values["line"]
    run = getattr(drawing, "run", None)
    if run is None:
        raise FactNotFound("the skill mastery line is not a drawing")
    templates = entries(values, "templates")
    if len(templates) != len(levels):
        raise FactNotFound(f"{len(templates)} templates for {len(levels)} levels")
    selected = dug(values, int, "selected")
    skills: list[Json] = [
        {
            "skill": skill,
            "word": None if skill >= len(words) or words[skill] == FILLER else words[skill],
            "line": line,
            "level": level,
            "text": run(line, {selected: skill}),
        }
        for skill in range(dug(values, int, "last") + 1)
        for line, level in enumerate(levels)
    ]
    construct: list[Json] = [
        {"line": line, "level": level, "text": text}
        for line, (level, text) in enumerate(zip(entries(values, "construct_levels"), entries(values, "construct_lines"), strict=True))
    ]
    return {"skills": skills, "construct": construct}


class SkillMasterySkill(Model):
    """One of ``SkillMasteryRecord.skills``."""

    skill: int
    word: str | None
    line: int
    level: int | float
    text: str


class SkillMasteryConstruct(Model):
    """One of ``SkillMasteryRecord.construct_``."""

    line: int
    level: int | float
    text: str


class SkillMasteryRecord(Model):
    """The ``skill_mastery`` record."""

    skills: list[SkillMasterySkill]
    construct_: list[SkillMasteryConstruct] = Field(alias="construct")


SKILL_MASTERY = Fact(
    name="skill_mastery",
    at=WHOLE_FILE,
    about="the Rift's Skill and Construct Mastery lines, as its drawing writes them",
    read=Pieces(
        anchor=Screen(named="scripts.ActorEvents_481"),
        pieces=(
            '$_.replace("" + this._GenINFO[$templates][$line], "{", "" + this._GenINFO[$words][this._GenINFO[$selected]])',
            'this._DummyText = "LV_" + this._GenINFO[$levels][$_] + ";_"',
            'this._GenINFO[$construct_levels][$_] + "_Total_Lv;"',
            'this._DummyText += "" + this._GenINFO[$construct_lines][i]',
            "this._GenINFO[$selected] = min($last, $$$)",
        ),
        holes={
            "templates": Pushed(onto=True),
            "line": Drawing(),
            "words": Pushed(onto=True),
            "selected": Int(),
            "levels": Pushed(onto=True),
            "construct_levels": Pushed(onto=True),
            "construct_lines": Pushed(onto=True),
            "last": Int(),
        },
        record=_record,
    ),
    gives=SkillMasteryRecord,
    place=Place("Rift", "Skill Mastery"),
)
