"""One outcome of a roll the game makes in code: a box, a pack."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.account.guild_bonuses.slot_comparison import SlotComparison


class RollRange(Model):
    """Where one draw must land for the outcome: ``start <= draw < stop``."""

    class Meta:
        whole = True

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

    class Meta:
        hide = ("slot",)


class CardTest(Model):
    """A state test on a card's level: ``level <comparison> level``, read as :class:`AccountTest` is.

    A new account holds no card, so its level of every card is 0.
    """

    #: The card's id, as ``CardStuff`` names it (``wolfC``).
    card: str
    comparison: SlotComparison
    level: Numeric


class AccountSetting(Model):
    """An account slot the outcome's path sets to a literal."""

    #: The slot of ``OptionsListAccount``.
    slot: Count
    value: Numeric

    class Meta:
        hide = ("slot",)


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
    #: The ``states`` that compare a card's level with a number, as fields.
    card_tests: list[CardTest] = []
    #: Account slots the path sets to a literal.
    account_settings: list[AccountSetting] = []

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.item or self.family or self.monster or self.item_computed)
