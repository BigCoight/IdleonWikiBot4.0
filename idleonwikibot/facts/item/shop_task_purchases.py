"""The items a shop purchase counts toward a task: ``"<item>" == this._DummyText && TaskProgress(w, t, "add", n)``.

The shop's buy handler names the item bought (``this._DummyText``) and, for
an item a task counts, adds the quantity bought to task ``t`` of world ``w``
(``_customBlock_TaskProgress(w, t, "add", ...)``). Avast, Bankruptcy Ho!
(world 1, task 2) counts Golden Dubloons (``Quest19``).
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: A call adding to a task's count: its world, its task and the word "add".
PATTERN = """(call_expression
  function: (member_expression property: (property_identifier) @name)
  arguments: (arguments . (number) @world . (number) @task . (string) @how)) @call"""

#: The guard naming the item bought.
BOUGHT = re.compile(r'^"(\w+)"\s*==\s*this\._DummyText$')


def read_shop_task_purchases(root: Node, source: bytes) -> Record:
    """Each item a purchase counts, with the task it counts toward.

    Raises:
        FactNotFound: If no purchase counts toward a task.
    """
    found: list[dict[str, int | str]] = []
    for one in matches(root, PATTERN):
        if text_of(one["name"], source) != "_customBlock_TaskProgress" or literal(one["how"], source) != "add":
            continue
        guard = one["call"].parent
        if guard is None or guard.type != "binary_expression" or guard.child_by_field_name("right") != one["call"]:
            continue
        left = guard.child_by_field_name("left")
        bought = BOUGHT.match(text_of(unwrapped(left), source)) if left is not None else None
        if bought is None:
            continue
        found.append({"item": bought.group(1), "world": int(literal(one["world"], source)),
                      "task": int(literal(one["task"], source))})
    if not found:
        raise FactNotFound("no shop purchase counts toward a task")
    return {"purchases": found}


class ShopTaskPurchasesRecord(Model):
    """The ``shop_task_purchases`` record: each counted item and its task."""

    purchases: list[dict[str, int | str]]


#: The items a shop purchase counts toward a task.
SHOP_TASK_PURCHASES = Fact(
    name="shop_task_purchases",
    at=WHOLE_FILE,
    about="the items a shop purchase counts toward a task",
    read=read_shop_task_purchases,
    gives=ShopTaskPurchasesRecord,
)
