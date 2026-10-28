"""The items a shop purchase counts toward a task: ``"<item>" == this._DummyText && TaskProgress(w, t, "add", n)``.

The shop's buy handler names the item bought (``this._DummyText``) and, for
an item a task counts, adds the quantity bought to task ``t`` of world ``w``
(``_customBlock_TaskProgress(w, t, "add", ...)``). Avast, Bankruptcy Ho!
(world 1, task 2) counts Golden Dubloons (``Quest19``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The item bought, and a call adding to a task's count: its world and its task.
COUNTED = 'this._DummyText == $item && TaskProgress($world, $task, "add", $$$)'


def _record(read: Json) -> Record:
    """Each item a purchase counts, with the task it counts toward.

    Raises:
        FactNotFound: If no purchase counts toward a task.
    """
    found = rows(read)
    if not found:
        raise FactNotFound("no shop purchase counts toward a task")
    return {"purchases": [{"item": one["item"], "world": one["world"], "task": one["task"]} for one in found]}


class ShopTaskPurchasesRecord(Model):
    """The ``shop_task_purchases`` record: each counted item and its task."""

    purchases: list[dict[str, int | str]]


#: The items a shop purchase counts toward a task.
SHOP_TASK_PURCHASES = Fact(
    name="shop_task_purchases",
    at=WHOLE_FILE,
    about="the items a shop purchase counts toward a task",
    read=Collect(
        COUNTED, holes={"item": Text(), "world": Int(), "task": Int()},
        anchor=Name("_customBlock_TaskProgress"), least=0, record=_record,
    ),
    gives=ShopTaskPurchasesRecord,
    place=Place("Vendors"),
)
