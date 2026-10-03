"""One outcome of a roll the game makes in code: a box, a pack."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.slot_comparison import SlotComparison
from idleonwikibot.models.types import Count, Numeric


class RollRange(Model):
    """Where one draw must land for the outcome: ``start <= draw < stop``."""

    #: The draw's own bounds, as the code writes them.
    draw_low: Numeric
    draw_high: Numeric
    #: Whether the draw is a whole number (``randomInt``) or not
    #: (``randomFloatBetween``).
    whole: bool
    #: `None` where the range starts at the draw's low bound.
    start: Numeric | None
    #: `None` where the range runs to the draw's high bound.
    stop: Numeric | None


class AccountTest(Model):
    """A state test on an account slot: ``slot <comparison> value``.

    Read from the code's text of the same test, which stays in ``states``. The
    slot is always on the left, and a test the path failed is written negated.
    """

    #: The slot of ``OptionsListAccount``.
    slot: Count
    comparison: SlotComparison
    value: Numeric


class AccountSetting(Model):
    """An account slot the outcome's path sets to a literal."""

    #: The slot of ``OptionsListAccount``.
    slot: Count
    value: Numeric


class RollOutcome(Model):
    """One thing a roll can hand out, with every condition on the way to it.

    Read off the game's code by the extract stage (``core.extract.rolls``).
    :attr:`chance` is the product of the draw ranges' shares and the random
    picks' chances on the path; it is `None` where a draw's bounds are not
    literals. **A state test is not in the chance**: an outcome behind one
    (``500<=OptionsListAccount[25]``, a card level, the pass of a pack) holds
    that chance only while the test holds, and the tests are listed as the code
    writes them.
    """

    index: Count
    #: The item handed out, where the code names one.
    item: str | None = None
    #: One of a family instead (``"CardsA"`` with 0 to 15), less any member a
    #: later test took out.
    family: str | None = None
    family_low: Count | None = None
    family_high: Count | None = None
    family_except: list[str] = []
    #: What the code computes for the item, where it names none.
    item_computed: str | None = None
    #: The monster a summoning roll spawns, and whether the branch spawns one.
    monster: str | None = None
    spawns: bool = False
    #: How many monsters a spawning loop makes, each rolled afresh, where the
    #: code draws the count; the outcome is one pass's roll.
    spawn_count: Count | None = None
    #: The quantity, where the code states one; or its range; or the code.
    quantity: Numeric | None = None
    quantity_low: Numeric | None = None
    quantity_high: Numeric | None = None
    quantity_computed: str | None = None
    chance: Numeric | None = None
    ranges: list[RollRange] = []
    #: Random picks on the path, as the code writes them (``!(...)`` where the
    #: pick failed).
    picks: list[str] = []
    #: State tests on the path, as the code writes them.
    states: list[str] = []
    #: Items the path hands out by name besides this outcome.
    grants: list[str] = []
    #: The ``states`` that compare an account slot with a number, as fields.
    #: A state of any other shape has no entry here.
    account_tests: list[AccountTest] = []
    #: Account slots the path sets to a literal.
    account_settings: list[AccountSetting] = []

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.item or self.family or self.monster or self.item_computed)


def outcome_fields(leaf: dict[str, Any]) -> dict[str, Any]:
    """A roll reader's leaf as :class:`RollOutcome`'s fields, less the index."""
    fields: dict[str, Any] = {
        "monster": leaf.get("monster"),
        "spawns": bool(leaf.get("spawns")),
        "chance": leaf.get("chance"),
        "picks": list(leaf.get("picks", [])),
        "states": list(leaf.get("states", [])),
        "grants": list(leaf.get("effects", [])),
        "account_tests": list(leaf.get("account_tests", [])),
        "account_settings": list(leaf.get("account_settings", [])),
        "ranges": [
            {
                "draw_low": span["draw"]["low"],
                "draw_high": span["draw"]["high"],
                "whole": span["draw"].get("random") == "randomInt",
                "start": span["from"],
                "stop": span["below"],
            }
            for span in leaf.get("ranges", [])
            if span.get("draw")
        ],
    }
    item = leaf.get("item")
    if isinstance(item, str):
        fields["item"] = item
    elif isinstance(item, dict) and "family" in item:
        fields["family"] = item["family"]
        fields["family_low"] = item["low"]
        fields["family_high"] = item["high"]
        fields["family_except"] = list(item.get("except", []))
    elif isinstance(item, dict) and "computed" in item:
        fields["item_computed"] = item["computed"]
    spawn_count = leaf.get("spawn_count")
    if isinstance(spawn_count, (int, float)) and not isinstance(spawn_count, bool):
        fields["spawn_count"] = spawn_count
    quantity = leaf.get("quantity")
    if isinstance(quantity, (int, float)) and not isinstance(quantity, bool):
        fields["quantity"] = quantity
    elif isinstance(quantity, dict) and "random" in quantity:
        fields["quantity_low"] = quantity["low"]
        fields["quantity_high"] = quantity["high"]
    elif isinstance(quantity, dict) and "computed" in quantity:
        fields["quantity_computed"] = quantity["computed"]
    return fields
