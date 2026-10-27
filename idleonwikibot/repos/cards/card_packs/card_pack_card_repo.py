"""Each card a card pack gives, with the odds of one pack giving it."""

from __future__ import annotations

import math
from collections import Counter, defaultdict
from typing import Any

from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome
from idleonwikibot.models.cards.card_packs.card_pack_card import CardPackCard
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_packs.card_pack_facts import CardPackFacts
from idleonwikibot.repos.events.event_box_facts import EventBoxFacts
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

#: Every term a pack's state tests read, at a new account's value: no card
#: levelled, every account slot 0.
NEW_ACCOUNT: dict[str, Any] = new_account.bindings("RunCodeOfTypeXforThingY(...)", "OptionsListAccount")

#: The names the code gives a pack's pass counter.
PASS_COUNTERS = ("s", "u")

#: How far a pass test is run when finding the passes it singles out: past any
#: pack's card count.
PASS_PROBE = bot_parameter(32, why="a bound, step or probe of the bot's own search, not a value of the game")

#: The item ids of card packs share this prefix; `EventBoxFacts` holds the packs
#: the inventory opens through an event-box function under it.
PACK = "CardPack"


class CardPackCardRepo(Repository[CardPackCard]):
    """One row per pack and card, keyed ``pack:card``, for a new account.

    **The odds are a new account's.** A test of the player's state -- a boss
    card's level, an account slot -- is run as the game writes it with that
    state at its starting value (0), and the pass number is bound to each pass
    in turn. A set's chance is shared evenly by its cards. ``chance`` is that
    of at least one copy from one pack, ``1 - prod(1 - p)`` over its passes:
    each pass is its own roll.

    `CardPackFacts` holds the packs the inventory opens in place, each with its
    passes; `EventBoxFacts` holds the ones it opens through an event-box
    function, whose loop it does not record. Those make one pass more than the
    highest pass a test of theirs singles out (``3!=u``: the fourth card is the
    boss card), found by running each test over the pass numbers rather than by
    reading its text.

    **Refused rather than guessed:** a card the game gives no name (``CardsF1``,
    a placeholder) has no row, and a test that reads a term this cannot bind is
    reported and its outcome counted as not given.
    """

    sections = ()
    place = Place("Card Packs")

    packs: CardPackFacts
    boxes: EventBoxFacts
    names: DisplayNameRepo

    def build(self) -> None:
        grouped: dict[str, tuple[list[RollOutcome], int | None]] = {}
        for outcome in self.packs.as_list:
            grouped.setdefault(outcome.pack, ([], int(outcome.passes)))[0].append(outcome)
        for box in self.boxes.as_list:
            if box.box.startswith(PACK):
                grouped.setdefault(box.box, ([], None))[0].append(box)
        for pack, (outcomes, passes) in sorted(grouped.items()):
            count = passes if passes is not None else self._passes_named(pack, outcomes)
            per_pass: dict[str, list[float]] = {}
            amounts: dict[str, set[float | None]] = defaultdict(set)
            for at in range(count):
                for one in outcomes:
                    cards = pack_cards(one)
                    if not cards or not self._holds(pack, one, at):
                        continue
                    for card in cards:
                        per_pass.setdefault(card, [0.0] * count)[at] += float(one.chance or 0) / len(cards)
                        amounts[card].add(
                            None if one.quantity_computed else float(one.quantity or 1)
                        )
            for card, chances in per_pass.items():
                if not any(chances) or self.names.resolved(NameSource.ITEM, card) is None:
                    continue
                stated = amounts[card]
                self.add(
                    f"{pack}:{card}",
                    CardPackCard(
                        pack=pack,
                        item=card,
                        passes=count,
                        per_pass=chances,
                        chance=1 - math.prod(1 - chance for chance in chances),
                        quantity=next(iter(stated)) if len(stated) == 1 else None,
                    ),
                )

    def _holds(self, pack: str, one: RollOutcome, at: int) -> bool:
        """Whether every state test on the outcome's path holds on pass ``at``."""
        bindings = {**NEW_ACCOUNT, **dict.fromkeys(PASS_COUNTERS, at)}
        for test in one.states:
            try:
                if not run_rule(test, bindings=bindings):
                    return False
            except RuleRefused as error:
                self.refused(f"card pack {pack} {one.index} `{test}`", error)
                return False
        return True

    def _passes_named(self, pack: str, outcomes: list[RollOutcome]) -> int:
        """One more than the highest pass a test singles out; 1 with no pass test.

        A pass test holds on every pass but a few, or on a few only; the few
        are the passes it singles out. A test whose value never moves with the
        pass number is a test of something else.
        """
        highest: int | None = None
        for one in outcomes:
            for test in one.states:
                values: dict[int, bool] = {}
                for at in range(PASS_PROBE):
                    try:
                        values[at] = bool(
                            run_rule(test, bindings={**NEW_ACCOUNT, **dict.fromkeys(PASS_COUNTERS, at)})
                        )
                    except RuleRefused:
                        # Probe: the pass test is reported where the outcome's path is run (`_holds`).
                        break
                if len(set(values.values())) < 2:
                    continue
                common = Counter(values.values()).most_common(1)[0][0]
                singled = max(at for at, value in values.items() if value != common)
                highest = singled if highest is None else max(highest, singled)
        if highest is None:
            self.version.problem(f"card pack {pack}: no pass test, so one pass is assumed")
            return 1
        return highest + 1


def pack_cards(one: RollOutcome) -> list[str]:
    """The card an outcome names, or every member of its set less the excepted."""
    if one.item:
        return [str(one.item)]
    if one.family is None or one.family_low is None or one.family_high is None:
        return []
    return [
        f"{one.family}{at}"
        for at in range(int(one.family_low), int(one.family_high) + 1)
        if f"{one.family}{at}" not in one.family_except
    ]
