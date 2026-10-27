"""Skill Mastery and Construct Mastery, from the Rift's own lists and drawing.

Neither is in a data section. The Rift's behaviour, ``scripts.ActorEvents_481``,
builds both when it starts, by pushing literals onto its own ``_GenINFO``:

- ``[95]`` the seven line templates (``+25%_{_EXP_GAIN`` ...), ``{`` standing
  for the skill's word;
- ``[96]`` the skill words (``MINING`` ... ``SUMMONING``, then ``FILLER``);
- ``[97]`` the total level each line needs;
- ``[98]`` a per-skill replacement for line 1, or ``""``;
- ``[112]`` and ``[113]`` Construct Mastery's levels and lines.

**The indexes are proved by use, inside the one behaviour.** ``_GenINFO[95]`` is
something else in every other actor; here the same prototype pushes to it and
its drawing reads from it.

**A skill's line is what the Rift's drawing expression produces**, run by the
evaluator for each skill the screen can select and each line: the replacement,
the card line some skills show instead of line 2, and Spelunking's own seven
lines are all decided inside that expression, so none of them is re-stated
here. The skills the screen can select are ``0`` to the bound of its
``Math.min(n, ...)`` on ``_GenINFO[92]``.
"""

from __future__ import annotations

from typing import Any

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    literal,
    matches,
    pushed_lists,
    run_drawing,
    text_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The Rift's behaviour.
RIFT = "scripts.ActorEvents_481"

#: Its lists: templates, skill words, levels, line-1 replacements, and
#: Construct Mastery's levels and lines.
TEMPLATES, WORDS, LEVELS, REPLACEMENTS = 95, 96, 97, 98
CONSTRUCT_LEVELS, CONSTRUCT_LINES = 112, 113
LISTS = (TEMPLATES, WORDS, LEVELS, REPLACEMENTS, CONSTRUCT_LEVELS, CONSTRUCT_LINES)

#: The Rift's selected skill.
SELECTED = 92

#: The skill word the game pads its list with.
FILLER = "FILLER"


def read_mastery(root: Node, source: bytes) -> Record:
    """Every Skill Mastery line per selectable skill, and Construct Mastery's.

    Raises:
        FactNotFound: If the behaviour, a list, the selection bound or the
            drawing expression is not in the shape described.
    """
    prototype = behaviour_prototype(root, source, RIFT)
    lists = pushed_lists(prototype, source, LISTS)
    _check_read(prototype, source, LISTS)
    last_skill = _selection_bound(prototype, source)
    drawing = _drawing(prototype, source)
    line_variable = _line_variable(drawing, source)
    levels, words = lists[LEVELS], lists[WORDS]
    if len(lists[TEMPLATES]) != len(levels):
        raise FactNotFound(
            f"{len(lists[TEMPLATES])} templates for {len(levels)} levels"
        )

    lines: list[dict[str, Any]] = []
    for skill in range(last_skill + 1):
        own: dict[str, Any] = {"_GenINFO": _scratch(lists, skill), "_DummyText": ""}
        word = words[skill] if skill < len(words) else None
        for line, level in enumerate(levels):
            own["_DummyText"] = ""
            text = run_drawing(drawing, own, {line_variable: line})
            lines.append(
                {
                    "skill": skill,
                    "word": None if word in (None, FILLER) else word,
                    "line": line,
                    "level": level,
                    "text": text,
                }
            )
    construct = [
        {"line": line, "level": level, "text": text}
        for line, (level, text) in enumerate(
            zip(lists[CONSTRUCT_LEVELS], lists[CONSTRUCT_LINES], strict=True)
        )
    ]
    return {"skills": lines, "construct": construct}


def _scratch(lists: dict[int, list[Any]], skill: int) -> list[Any]:
    """A ``_GenINFO`` holding the lists at their indexes and ``skill`` selected."""
    scratch: list[Any] = [None] * (max(LISTS) + 1)
    for index, values in lists.items():
        scratch[index] = values
    scratch[SELECTED] = skill
    return scratch


def _check_read(prototype: Node, source: bytes, indexes: tuple[int, ...]) -> None:
    """Every list is read back, by index, inside the same behaviour."""
    reads = matches(
        prototype,
        "((subscript_expression object: (subscript_expression object: (member_expression"
        " object: (this) property: (property_identifier) @list) index: (number) @at))"
        ' (#eq? @list "_GenINFO"))',
    )
    read = {int(literal(one["at"], source)) for one in reads}
    missing = sorted(set(indexes) - read)
    if missing:
        raise FactNotFound(f"{RIFT} never reads _GenINFO{missing}, which it builds")


def _selection_bound(prototype: Node, source: bytes) -> int:
    """``n`` of the screen's ``this._GenINFO[92] = Math.min(n, ...)``."""
    found = matches(
        prototype,
        "((assignment_expression left: (subscript_expression object: (member_expression"
        " object: (this) property: (property_identifier) @list) index: (number) @at)"
        " right: (call_expression function: (member_expression property:"
        " (property_identifier) @min) arguments: (arguments . (number) @bound)))"
        ' (#eq? @list "_GenINFO") (#eq? @min "min"))',
    )
    bounds = {
        int(literal(one["bound"], source))
        for one in found
        if int(literal(one["at"], source)) == SELECTED
    }
    if len(bounds) != 1:
        raise FactNotFound(f"the selected skill is bounded by {sorted(bounds)}")
    return bounds.pop()


def _drawing(prototype: Node, source: bytes) -> Node:
    """The expression that builds one line's text.

    Found from its read of the templates: the outermost conditional around
    ``this._GenINFO[95][...]`` whose first test reads the selected skill.
    """
    reads = [
        one["read"]
        for one in matches(
            prototype,
            "((subscript_expression object: (subscript_expression object: (member_expression"
            " object: (this) property: (property_identifier) @list) index: (number) @at))"
            ' @read (#eq? @list "_GenINFO") (#eq? @at "95"))',
        )
    ]
    for read in reads:
        node, outermost = read, None
        while node.parent is not None and node.parent.type not in (
            "sequence_expression",
            "expression_statement",
        ):
            node = node.parent
            if node.type == "ternary_expression":
                outermost = node
        if outermost is None:
            continue
        condition = outermost.child_by_field_name("condition")
        if condition is not None and SELECTED in _scratch_reads(condition, source):
            return outermost
    raise FactNotFound("no drawing of the templates tests the selected skill")


def _line_variable(drawing: Node, source: bytes) -> str:
    """The variable the drawing indexes the templates with, ``this._GenINFO[95][_]``.

    The minifier names it afresh in each build (``_`` in 1.22, ``o`` in 1.07).
    """
    names = {
        text_of(one["line"], source)
        for one in matches(
            drawing,
            "((subscript_expression object: (subscript_expression object: (member_expression"
            " object: (this) property: (property_identifier) @list) index: (number) @at)"
            ' index: (identifier) @line) (#eq? @list "_GenINFO") (#eq? @at "95"))',
        )
    }
    if len(names) != 1:
        raise FactNotFound(f"the drawing indexes the templates by {sorted(names)}, not one variable")
    return names.pop()


def _scratch_reads(node: Node, source: bytes) -> set[int]:
    """The ``this._GenINFO[n]`` indexes an expression reads."""
    return {
        int(literal(one["at"], source))
        for one in matches(
            node,
            "((subscript_expression object: (member_expression object: (this)"
            " property: (property_identifier) @list) index: (number) @at)"
            ' (#eq? @list "_GenINFO"))',
        )
    }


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
    read=read_mastery,
    gives=SkillMasteryRecord,
)
