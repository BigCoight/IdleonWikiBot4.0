"""What reading a stack of Spelunky Pages raises, which the game keeps in code.

A stack is read in the inventory's handler (``scripts.ActorEvents_38``), when a
``SPELUNKY_PAGE`` item is dropped on the reading spot::

    99.9 > ItemQuantity[slot] -> refused
    for (i = 0; i < SpelunkChapters[ch].length; i++)
        if (c.randomFloat() < Math.min(.5, (i + .5) / 4)
                && ItemQuantity[slot] >= SpelunkChapters[ch][length - (i + 1)][5]
            || 0 == Math.round(length - (i + 1))) { raise that bonus; break }

``ch`` is the page item's ``ID``. **The bonuses are tried last first**, each
with the chance the ``Math.min`` gives its try, and only where the stack holds
the bonus's own page count; **the first bonus is the fallback**, taken
whenever the loop reaches it, so its page count is never decisive.

The record keeps the try's chance as the game's expression, with the loop
variable it reads, for the repository to run; the column holding a bonus's
page count; how far from the end the first try starts; which bonus is the
fallback; and the stack size below which a read is refused. The daily limit
and the levels a read adds are the ``Spelunk`` branches beside them.
"""

from __future__ import annotations

from typing import Any

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    function_body,
    literal,
    matches,
    text_of,
    unwrapped,
    written,
)
from idleonwikibot.core.extract.code_shapes import field, operator_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record, walk
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.facts.rules import RuleBranch
from idleonwikibot.models._core.base import Model

#: The inventory's behaviour, which reads a stack.
INVENTORY = "scripts.ActorEvents_38"

#: The table of chapters and their bonuses.
CHAPTERS = "SpelunkChapters"



def _is_number(said: str) -> bool:
    return bool(said) and all(char.isdigit() or char == "." for char in said)


#: The test on the page's quantity: ``(n > c.asNumber(a.engine.getGameAttribute("ItemQuantity")``.
QUANTITY_TEST = ("(", _is_number, ">", "c", ".", "asNumber", "(", "a", ".", "engine", ".", "getGameAttribute", "(",
                 '"', "ItemQuantity")

def read_lore_page_read(root: Node, source: bytes) -> Record:
    """The rule above, as named fields.

    Raises:
        FactNotFound: If any part is missing or not the shape above.
    """
    inventory = behaviour_prototype(root, source, INVENTORY)
    spelunk = function_body(root, source, "Spelunk")
    return {
        **_test(inventory, source),
        "refused_below": _refused_below(inventory, source),
        "daily_reads": branch_rule(spelunk, source, "MaxDailyPageReads"),
        "levels_gained": branch_rule(spelunk, source, "PageReadingLVgains"),
    }


def _test(inventory: Node, source: bytes) -> dict[str, Any]:
    """The ``try || fallback`` test that picks the bonus.

    Raises:
        FactNotFound: If not exactly one test reads a chapter's page count.
    """
    found = [
        one["test"]
        for one in matches(
            inventory,
            '((binary_expression operator: "||") @test)',
        )
        if written(one["test"], source, ("c", ".", "randomFloat", "(", ")", "<"), ("SpelunkChapters",), anchored=True)
    ]
    if len(found) != 1:
        raise FactNotFound(f"{INVENTORY}: {len(found)} tests pick a lore bonus, not one")
    tried, fallback = unwrapped(field(found[0], "left")), unwrapped(field(found[0], "right"))
    shape = f"`{text_of(found[0], source)[:120]}` is not random < chance && pages >= column || 0 == index"
    if tried.type != "binary_expression" or operator_of(tried, source) != "&&":
        raise FactNotFound(shape)
    draw, pages = unwrapped(field(tried, "left")), unwrapped(field(tried, "right"))
    if draw.type != "binary_expression" or operator_of(draw, source) != "<":
        raise FactNotFound(shape)
    chance = unwrapped(field(draw, "right"))
    variable = _loop_variable(chance, source)
    column, from_end = _column(pages, variable, source)
    return {
        "try_chance": {"input": variable, "expression": text_of(chance, source)},
        "pages_column": column,
        "tried_from_end": from_end,
        "fallback_bonus": _fallback(fallback, source),
    }


def _loop_variable(chance: Node, source: bytes) -> str:
    """The one identifier ``Math.min(.5, (i + .5) / 4)`` reads."""
    names = {text_of(node, source) for node in walk(chance) if node.type == "identifier"} - {"Math"}
    if len(names) != 1:
        raise FactNotFound(f"`{text_of(chance, source)[:80]}` reads {sorted(names)}, not one loop variable")
    return names.pop()


def _column(pages: Node, variable: str, source: bytes) -> tuple[int, int]:
    """The page-count column, and ``k`` of the ``length - (i + k)`` bonus it is read for."""
    if pages.type != "binary_expression" or operator_of(pages, source) != ">=":
        raise FactNotFound(f"`{text_of(pages, source)[:80]}` is not a stack compared with a page count")
    count = unwrapped(field(pages, "right"))
    while count.type == "call_expression":
        count = unwrapped(field(count, "arguments").named_children[0])
    if count.type != "subscript_expression" or CHAPTERS not in text_of(count, source):
        raise FactNotFound(f"`{text_of(count, source)[:80]}` is not a {CHAPTERS} cell")
    column = literal(field(count, "index"), source)
    if not isinstance(column, int):
        raise FactNotFound(f"the page count's column {column!r} is not an index")
    return column, _from_end(field(count, "object"), variable, source)


def _from_end(row: Node, variable: str, source: bytes) -> int:
    """``k`` of the ``length - (variable + k)`` that indexes ``row``."""
    for node in walk(row):
        if node.type != "binary_expression" or operator_of(node, source) != "-":
            continue
        if not text_of(field(node, "left"), source).endswith(".length"):
            continue
        offset = unwrapped(field(node, "right"))
        if (
            offset.type == "binary_expression"
            and operator_of(offset, source) == "+"
            and text_of(unwrapped(field(offset, "left")), source) == variable
        ):
            value = literal(field(offset, "right"), source)
            if isinstance(value, int):
                return value
    raise FactNotFound(f"`{text_of(row, source)[:80]}` is not indexed from the end by `{variable}`")


def _fallback(node: Node, source: bytes) -> int:
    """``k`` of ``k == Math.round(index)``: the bonus taken whenever it is reached."""
    if node.type == "binary_expression" and operator_of(node, source) == "==":
        value = literal(field(node, "left"), source)
        if isinstance(value, int):
            return value
    raise FactNotFound(f"`{text_of(node, source)[:80]}` is not k == index")


def _refused_below(inventory: Node, source: bytes) -> float:
    """``n`` of the ``n > ItemQuantity[...]`` that refuses a page read.

    Raises:
        FactNotFound: If no bound, or two, refuse it.
    """
    found = set()
    for one in matches(
        inventory,
        "((if_statement condition: (_) @test) @if)",
    ):
        if not written(one["test"], source, QUANTITY_TEST, anchored=True):
            continue
        alternative = one["if"].child_by_field_name("alternative")
        if alternative is not None and CHAPTERS in text_of(alternative, source)[:2000]:
            found.add(literal(field(unwrapped(one["test"]), "left"), source))
    if len(found) != 1:
        raise FactNotFound(f"{INVENTORY}: {len(found)} stack bounds refuse a page read, not one")
    value = found.pop()
    if isinstance(value, str):
        raise FactNotFound(f"the page read's bound {value!r} is not a number")
    return float(value)


class TryChance(Model):
    """``LorePageReadRecord.try_chance``."""

    input_: str = Field(alias='input')
    expression: str


class LorePageReadRecord(Model):
    """The ``lore_page_read`` record."""

    try_chance: TryChance
    pages_column: int
    tried_from_end: int
    fallback_bonus: int
    refused_below: float
    daily_reads: RuleBranch
    levels_gained: RuleBranch


LORE_PAGE_READ = Fact(
    name="lore_page_read",
    at=WHOLE_FILE,
    about="what reading a stack of Spelunky Pages raises: the tries, the page counts, the fallback",
    read=read_lore_page_read,
    gives=LorePageReadRecord,
)
