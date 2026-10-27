"""The Miniature Soul Apparatus's bonuses, read from ``GamingStatType("MSA_Bonus")``.

The branch answers bonus ``t`` with one ``if`` each::

    if (1 == t && 1 == GamingStatType("SuperBitType", 13, 0))
        return 13 * Math.floor(waves / 10);

so a bonus is its number, the upgrade that turns it on (a Superbit, or a Jade
Emporium upgrade through ``Ninja("EmporiumBonus")``), and the expression of
the total waves (``_GenINFO[114]`` of the Rift's behaviour) it returns, stored
to be run.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of, unwrapped
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_node, branch_rule
from idleonwikibot.models._core.base import Model

#: The gates, by the block they call and the key they ask it.
GATES = {("GamingStatType", "SuperBitType"): "superbit", ("Ninja", "EmporiumBonus"): "emporium"}


def read_msa_bonuses(body: Node, source: bytes) -> Record:
    """``{"inputs", "bonuses": [{"index", "gate", "gate_index", "expression"}]}``.

    Raises:
        FactNotFound: If no bonus is found, or a gate is not one of ``GATES``.
    """
    inputs = branch_rule(body, source, "MSA_Bonus")["inputs"]
    node = branch_node(body, source, "MSA_Bonus")
    bonuses = []
    for one in matches(
        node,
        "(if_statement condition: (parenthesized_expression (binary_expression left: (binary_expression"
        " left: (number) @index) right: (binary_expression right: (call_expression) @gate)))"
        " consequence: (return_statement (_) @value))",
    ):
        gate = one["gate"]
        callee = gate.child_by_field_name("function")
        arguments = gate.child_by_field_name("arguments")
        name = text_of(callee.child_by_field_name("property") or callee, source) if callee else ""
        args = [unwrapped(arg) for arg in arguments.named_children] if arguments else []
        key = (name.removeprefix("_customBlock_"), text_of(args[0], source).strip('"') if args else "")
        if key not in GATES or len(args) < 2 or args[1].type != "number":
            raise FactNotFound(f"MSA bonus {text_of(one['index'], source)} is gated by `{text_of(gate, source)[:60]}`")
        bonuses.append({
            "index": int(parse_number(text_of(one["index"], source))),
            "gate": GATES[key],
            "gate_index": int(parse_number(text_of(args[1], source))),
            "expression": text_of(one["value"], source),
        })
    if not bonuses:
        raise FactNotFound("MSA_Bonus returns no bonus")
    return {"inputs": inputs, "bonuses": sorted(bonuses, key=lambda one: one["index"])}


class Bonus(Model):
    """One of ``MsaBonusesRecord.bonuses``."""

    index: int
    gate: str
    gate_index: int
    expression: str


class MsaBonusesRecord(Model):
    """The ``msa_bonuses`` record."""

    inputs: list[str]
    bonuses: list[Bonus]


MSA_BONUSES = Fact(
    name="msa_bonuses",
    at=Block("GamingStatType"),
    about="the Miniature Soul Apparatus's bonuses, their gates, and their rules of total waves",
    read=read_msa_bonuses,
    gives=MsaBonusesRecord,
)
