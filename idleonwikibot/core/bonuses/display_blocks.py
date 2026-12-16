"""The display formatters the stat formulas reach: a block that only writes a number out as text is no stat.

The stat formulas follow every block a stat block calls, so a rule that shows a value as text
(``RunCodeOfType.CelestSkullBon`` returns ``NotateNumber(x, "MultiplierInfo") + "_Class_EXP"``)
brings in the game's number formatter. Which functions only draw is the presentation list of
``overrides/names/logic_kinds.toml``. A branch of one that could not be read is no stat's, so it is
not a problem; **a listed block whose read branch returns anything but text is**, since then it may
feed a stat after all.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import field, operator, unwrapped, walk
from idleonwikibot.core.logic.report import presentation


def _text(node: Node) -> bool:
    """Whether an expression's value is always text: a string, a sum holding one, or a choice of such."""
    node = unwrapped(node)
    if node.type in {"string", "template_string"}:
        return True
    if node.type == "ternary_expression":
        return _text(field(node, "consequence")) and _text(field(node, "alternative"))
    if node.type == "binary_expression" and operator(node) == "+":
        return _text(field(node, "left")) or _text(field(node, "right"))
    if node.type == "sequence_expression" and node.named_children:
        return _text(node.named_children[-1])
    return False


def returns_text(code: str) -> bool:
    """Whether every value a function's code returns is text; False where it returns nothing."""
    root = parse(code.encode()).root_node
    values = [one.named_children[0] for one in walk(root) if one.type == "return_statement" and one.named_children]
    return bool(values) and all(_text(one) for one in values)


def stat_refusals(formulas: Formulas) -> tuple[dict[str, str], list[str]]:
    """The refused rules that are a stat's, with the display blocks' left out; and each read branch of a
    display block that does not return text, as a problem."""
    display = frozenset(presentation())
    refused = {rule: why for rule, why in formulas.refused.items() if rule.partition(".")[0] not in display}
    problems = [
        f"stat_formulas: {rule} is listed as display only (logic_kinds) and returns other than text"
        for rule, one in sorted(formulas.rules.items())
        if rule.partition(".")[0] in display and one.expression is not None and not returns_text(one.code)
    ]
    return refused, problems
