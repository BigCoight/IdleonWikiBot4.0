"""The Button's bonuses: which one a press raises, and what the screen calls each.

``_customBlock_Minehead("Button_Bonuses")`` totals the bonuses by replaying
every press the account has made::

    for (s = 0; s < presses; s++)
        Button_Bonsuz[floor(s/5) - 9*floor(floor(s/5)/9)] += Minehead("Button_BonusPerTime", ...)

so the bonus press ``s`` (counted from 0) raises is the loop's subscript, a rule
of ``s`` alone. The evaluator does not run the loop, so the subscript is stored
as a rule of its own (``slot``), with the loop's counter as its one input.

The names are the screen's: the Button's panel draws one comma-separated string
split by the bonus's index, ``}x_Res._XP割,}x_Minehead@薄,...``, the ``}`` filled
with the bonus as a multiplier and ``{`` with it as a number. The glyphs are
the font's pictures, kept as the game writes them.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_node
from idleonwikibot.facts.world7.table_rules import function_body
from idleonwikibot.models._core.base import Model

#: The dispatch branch that totals the bonuses, and the list it totals into.
BRANCH, TOTALS = "Button_Bonuses", "Button_Bonsuz"

#: What separates the screen's names.
SEPARATOR = ","


def read_button_bonuses(root: Node, source: bytes) -> Record:
    """``{"slot": {"inputs", "expression"}, "labels": [...]}``.

    Raises:
        FactNotFound: If the totals are not written through one subscript of
            one counter, or the screen's names are not one literal string
            drawn beside the branch.
    """
    body = function_body(root, source, "Minehead")
    return {"slot": _slot(branch_node(body, source, BRANCH), source), "labels": _labels(root, source)}


def _slot(branch: Node, source: bytes) -> dict[str, object]:
    """The subscript every press's bonus is added at, and the counter it reads."""
    subscripts = {
        text_of(one["at"], source)
        for one in matches(
            branch,
            "(assignment_expression left: (subscript_expression object: (member_expression"
            f' property: (property_identifier) @list) index: (_) @at) (#eq? @list "{TOTALS}"))',
        )
    }
    if len(subscripts) != 1:
        raise FactNotFound(f"{BRANCH} adds to {TOTALS} at {sorted(subscripts)}, not one place")
    expression = subscripts.pop()
    counters = {text_of(one["name"], source) for one in matches(
        _parsed_at(branch, source, expression), "(identifier) @name")}
    counters.discard("Math")
    if len(counters) != 1:
        raise FactNotFound(f"{TOTALS}[{expression}] reads {sorted(counters)}, not one counter")
    return {"inputs": [counters.pop()], "expression": expression}


def _parsed_at(branch: Node, source: bytes, expression: str) -> Node:
    """The subscript node whose text is ``expression``."""
    for one in matches(branch, "(subscript_expression index: (_) @at)"):
        if text_of(one["at"], source) == expression:
            return one["at"]
    raise FactNotFound(f"{TOTALS}[{expression}] is not in {BRANCH}")


def _labels(root: Node, source: bytes) -> list[str]:
    """The names the Button's panel draws, by bonus index."""
    found = []
    for one in matches(
        root,
        "(for_statement initializer: (_) @start body: (_) @body)",
    ):
        if f'"{BRANCH}"' not in text_of(one["body"], source):
            continue
        for assigned in matches(
            one["start"],
            "(assignment_expression left: (member_expression object: (this)) right: (string) @names)",
        ):
            found.append(literal(assigned["names"], source))
    if len(found) != 1 or not isinstance(found[0], str):
        raise FactNotFound(f"the Button's panel names its bonuses {len(found)} times, not once")
    labels = found[0].split(SEPARATOR)
    # The string ends with a separator; the empty name after it is no bonus.
    return labels[:-1] if labels and labels[-1] == "" else labels


class Slot(Model):
    """``ButtonBonusesRecord.slot``."""

    inputs: list[str]
    expression: str


class ButtonBonusesRecord(Model):
    """The ``button_bonuses`` record."""

    slot: Slot
    labels: list[str]


BUTTON_BONUSES = Fact(
    name="button_bonuses",
    at=WHOLE_FILE,
    about="which bonus each press of the Button raises, and the panel's names for them",
    read=read_button_bonuses,
    gives=ButtonBonusesRecord,
)
