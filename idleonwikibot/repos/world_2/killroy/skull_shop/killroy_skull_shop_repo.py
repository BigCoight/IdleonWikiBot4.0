"""Killroy's Skull Shop: each offer, its tier, what it drops, and its bonus as the game runs it.

``SkullShopDesc`` holds an offer's text, its price, whether it drops an item,
the item and how many. **Column 2 is not a price step**: the shop's purchase
code tests ``"0" != column 2`` to decide whether to drop column 3, and the
price is column 1 every time. Column 3 of an offer that drops nothing is
``Timecandy1``, filler the code never reads.

The rest is code, read by the facts pass (``facts.world_2.killroy.skull_shop.killroy_shop_rules``):
the tiers, the bonus rule, what the shop prints, and every function that uses
a bonus. A bonus's curve is found by running the rule; how a reader uses it is
found by running the reader's own term. **A reader that applies another figure
than the shop prints is recorded as disagreeing**, not corrected: rows 16 and
17 print a multiplier (``1.44x``) that Masterclass drops, Research EXP and
Spelunking EXP read as a percentage (``×1.0143``). That is the game's.
"""

from __future__ import annotations

import math
from collections.abc import Callable

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.core.logic.term_names import term_name
from idleonwikibot.facts._core.rules import GameRule, RuleBranch
from idleonwikibot.facts.world_2.killroy.skull_shop.killroy_shop_rules import (
    KILLROY_SHOP,
    Candy,
    KillroyShopRecord,
    Reader,
    Shown,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.plain_values import Texts, values_of
from idleonwikibot.models.world_2.killroy.skull_shop.bonus_reading import BonusReading
from idleonwikibot.models.world_2.killroy.skull_shop.killroy_skull_shop_offer import (
    KillroyBonusReader,
    KillroyShopBonus,
    KillroyShopReward,
    KillroySkullShopOffer,
)
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import readable
from idleonwikibot.repos._core.section import Section

DESCRIPTION = section_column(0)
PRICE = section_column(1)
DROPS = section_column(2)
REWARD = section_column(3)
QUANTITY = section_column(4)


#: The purchases the examples are worked at.
EXAMPLE_PURCHASES = bot_parameter(100, why="a bound, step or probe of the bot's own search, not a value of the game")

#: Where a bonus is checked against ``base + gain · L / (half + L)``. Wide, so
#: a rule of another shape cannot agree by chance.
CHECKED_AT = bot_parameter((0, 1, 2, 7, 50, 333, 5000), why="a bound, step or probe of the bot's own search, not a value of the game")

#: The one value each tier's rule reads besides the tier before it: the Rift
#: level for the second row, the Billroy errand's step for the third.
TIER_READS: dict[str, tuple[str, int]] = {
    "KillroyXtra": ("Rift", 0),
    "KillroyXtra2": ("OptionsListAccount", 466),
}

#: The highest value searched for a tier's opening.
TIER_SEARCHED_TO = bot_parameter(10_000, why="a bound, step or probe of the bot's own search, not a value of the game")

#: How a bonus is written in a reader's term, ``v``.
BONUS_SYMBOL = "v"



def _one(*_arguments: Evaluated) -> Evaluated:
    """``RiftStuff(...)``: the rift's gate answered as open."""
    return 1

class _Counted(dict[int, float]):
    """``OptionsListAccount`` holding ``count`` in every slot, noting the slots read."""

    def __init__(self, count: float) -> None:
        super().__init__()
        self.count = count
        self.read: set[int] = set()

    def __getitem__(self, slot: int) -> float:
        self.read.add(int(slot))
        return self.count


class KillroySkullShopRepo(Repository[KillroySkullShopOffer]):
    """One row per offer, keyed by its row in ``SkullShopDesc``.

    A build extracted before the facts pass read the shop's code has the rows
    without their tier, rewards rolled out or bonus.
    """

    offers = Section(Texts, "SkullShopDesc")
    place = Place("Killroy", "Skull Shop")
    facts_optional = True

    def build(self) -> None:
        fact = self.fact(KILLROY_SHOP)
        rows = values_of(self.offers)
        tiers: dict[int, tuple[int, str | None, int | None]] = {}
        bonuses: dict[int, KillroyShopBonus] = {}
        if fact is not None:
            try:
                tiers = _tiers(fact, len(rows))
                bonuses = self._bonuses(fact, rows)
            except RuleRefused as error:
                self.refused("its rule", error)
        for index, raw in enumerate(rows):
            try:
                drops = str(raw[DROPS]) != "0"
                reward = str(raw[REWARD]) if drops else None
                tier, unlocked_by, unlocked_at = tiers.get(index, (None, None, None))
                offer = KillroySkullShopOffer.from_row(
                    raw,
                    offer=index,
                    drops_item=drops,
                    reward_id=reward,
                    quantity=raw[QUANTITY] if drops else None,
                    rewards=_rewards(reward, fact.candy if fact else None),
                    tier=tier,
                    unlocked_by=unlocked_by,
                    unlocked_at=unlocked_at,
                    bonus=bonuses.get(index),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"SkullShopDesc row {index}: {error}")
                continue
            self.add(str(index), offer)

    def _bonuses(self, fact: KillroyShopRecord, rows: list[list[str]]) -> dict[int, KillroyShopBonus]:
        """Each printed bonus, by offer.

        Raises:
            RuleRefused: If the bonus rule or a printed term cannot be run.
        """
        rule = _rule("RandomEvent.KillroyBonuses", fact.bonus)
        found: dict[int, KillroyShopBonus] = {}
        for shown in fact.shown:
            offer = int(shown.offer)
            try:
                found[offer] = _bonus(rule, shown, fact, str(rows[offer][DESCRIPTION]))
            except RuleRefused as error:
                self.refused(f"offer {offer}", error)
        return found


def _rule(name: str, record: RuleBranch) -> GameRule:
    return GameRule(
        name=name,
        inputs=tuple(record.inputs),
        statements=tuple(record.statements),
        expression=record.expression,
    )


def _tiers(fact: KillroyShopRecord, count: int) -> dict[int, tuple[int, str | None, int | None]]:
    """Each offer's tier, the key that opens it, and the least value that does.

    Raises:
        RuleRefused: If a tier's rule reads more than :data:`TIER_READS` names.
    """
    firsts = sorted((int(first), key) for key, first in fact.tier_first_offers.items())
    starts: list[tuple[int, str | None, int | None]] = [(0, None, None)]
    for first, key in firsts:
        attribute, index = TIER_READS[key]
        rule = _rule(f"RiftStuff.{key}", fact.tiers[key])

        def opens(value: int, rule: GameRule = rule, attribute: str = attribute, index: int = index) -> bool:
            bindings: dict[str, Evaluated] = {attribute: {index: value}, "RiftStuff(...)": _one}
            return rule.run(0, bindings=bindings) >= 1

        at = least_whole(opens, 0, TIER_SEARCHED_TO)
        if at is None:
            raise RuleRefused(f"RiftStuff.{key} opens at no value up to {TIER_SEARCHED_TO}")
        starts.append((first, key, at))
    found: dict[int, tuple[int, str | None, int | None]] = {}
    for tier, (first, opener, at) in enumerate(starts, start=1):
        following = starts[tier][0] if tier < len(starts) else count
        for offer in range(first, following):
            found[offer] = (tier, opener, at)
    return found


def _rewards(reward: str | None, candy: Candy | None) -> list[KillroyShopReward]:
    """The items a purchase drops, ``#`` rolled as the shop rolls it."""
    if reward is None:
        return []
    if "#" not in reward:
        return [KillroyShopReward(item=reward, share=1)]
    if candy is None:
        return []
    shares: dict[int, float] = {}
    chance = float(candy.chance)
    for weight, (low, high) in ((chance, candy.then), (1 - chance, candy.otherwise)):
        for number in range(int(low), int(high) + 1):
            shares[number] = shares.get(number, 0) + weight / (int(high) - int(low) + 1)
    return [
        KillroyShopReward(item=reward.replace("#", str(number)), share=round(share, 12))
        for number, share in sorted(shares.items())
    ]


def _bonus(rule: GameRule, shown: Shown, fact: KillroyShopRecord, description: str) -> KillroyShopBonus:
    """One offer's bonus: its curve, how the shop prints it, and its readers.

    Raises:
        RuleRefused: If the rule is not of the shape ``base + gain · L / (half + L)``,
            or the printed term is neither the bonus nor a hundredth of it.
    """
    index = int(shown.bonus)
    slots: set[int] = set()

    def value(count: float) -> float:
        counted = _Counted(count)
        found = rule.run(index, 0, bindings={"OptionsListAccount": counted})
        slots.update(counted.read)
        return found

    base, gain, half = _curve(value, index)
    if len(slots) != 1:
        raise RuleRefused(f"KillroyBonuses {index} reads slots {sorted(slots)}, not one")
    slot = slots.pop()
    example = value(EXAMPLE_PURCHASES)
    term = str(shown.term)
    printed = real(run_rule(term, (), (), {"RandomEvent(...)": lambda *_arguments: example}))
    if abs(printed - example) <= 0.01:
        divisor = 1.0
    elif abs(printed - example / 100) <= 0.01:
        divisor = 100.0
    else:
        raise RuleRefused(f"offer {shown.offer} prints {printed}, neither {example} nor a hundredth of it")
    text = str(shown.text) if shown.text else None
    mark = str(shown.mark)
    unit = _unit(text or description, mark)
    purchases = [one for one in fact.purchases if int(one.offer) == int(shown.offer)]
    rolled = [one for one in purchases if float(one.chance) < 1]
    readers = [
        _reader(one, example, base + gain, unit, divisor)
        for one in fact.readers
        if int(one.bonus) == index
    ]
    return KillroyShopBonus(
        index=index,
        slot=slot,
        base=base,
        gain=gain,
        half=half,
        cap=base + gain,
        bonus_curve=LevelCurve.decayed(gain, half, base),
        mark=mark,
        unit=unit,
        divisor=divisor,
        rounding="ceil" if term.startswith("Math.ceil") else "floor",
        text=text,
        first_line=str(shown.first_line) if shown.first_line else None,
        text_from=shown.from_count,
        purchase_chance=float(rolled[0].chance) if rolled else 1,
        roll_while_below=rolled[0].while_below if rolled else None,
        readers=readers,
        disagrees=any(one.reading == BonusReading.Disagrees for one in readers),
        example_purchases=EXAMPLE_PURCHASES,
        example_shown=printed,
    )


def _curve(value: Callable[[float], float], index: int) -> tuple[float, float, float]:
    """``base``, ``gain`` and ``half`` of ``base + gain · L / (half + L)``.

    Solved from the values at 0, 1 and 2 purchases, then checked at every count
    in :data:`CHECKED_AT`.

    Raises:
        RuleRefused: If the rule is not of that shape.
    """
    base = value(0)
    one, two = value(1) - base, value(2) - base
    if one == 0 or two == 2 * one:
        raise RuleRefused(f"KillroyBonuses {index} does not diminish with purchases")
    half = 2 * (one - two) / (two - 2 * one)
    gain = one * (half + 1)
    for count in CHECKED_AT:
        expected = base + gain * count / (half + count)
        if not math.isclose(value(count), expected, rel_tol=1e-9, abs_tol=1e-12):
            raise RuleRefused(f"KillroyBonuses {index} is not base + gain · L / (half + L) at {count}")
    return base, round(gain, 9), round(half, 6)


def _unit(text: str, mark: str) -> str:
    """What follows the mark in the text the shop fills: ``x`` or ``%``."""
    at = text.find(mark)
    following = text[at + 1 : at + 2] if at >= 0 else ""
    if following not in ("x", "%"):
        raise RuleRefused(f"`{text}` has no {mark} followed by x or %")
    return following


def _reader(
    record: Reader, example: float, cap: float, unit: str, divisor: float
) -> KillroyBonusReader:
    """One reader, and whether it applies what the shop prints.

    A multiplier printed as it is (``unit`` x, ``divisor`` 1) is applied where
    the reader's term, alone, is the bonus. A percentage, or a multiplier
    printed as a hundredth (the Gallery's ``+0.03x``), is applied where the
    bonus itself is added to a sum the game divides by 100.

    Raises:
        RuleRefused: If the reader's term cannot be run or printed.
    """
    term = str(record.term)
    summed = str(record.sum_)

    def applied(bonus: float) -> float:
        return real(run_rule(term, (), (), {"RandomEvent(...)": lambda *_arguments: bonus}))

    is_bonus = all(math.isclose(applied(one), one) for one in (1.5, example))
    # A percent sum takes the bonus as a hundredth of itself; anything else takes
    # the term's value.
    share = 100.0 if summed == "percent" else 1.0
    if summed == "none":
        reading = BonusReading.Agrees if unit == "x" and divisor == 1 and is_bonus else BonusReading.Disagrees
    elif summed == "percent":
        printed_as_share = (unit == "%" and divisor == 1) or (unit == "x" and divisor == 100)
        reading = BonusReading.Agrees if printed_as_share and is_bonus else BonusReading.Disagrees
    else:
        reading = BonusReading.Unstated
    return KillroyBonusReader(
        place=str(record.place),
        term=readable(term, _bonus_symbol(term)),
        sum=summed,
        reading=reading,
        example_applied=applied(example) / share,
        cap_applied=applied(cap) / share,
    )


def _bonus_symbol(term: str) -> dict[str, str]:
    """The term's call of the bonus rule, named :data:`BONUS_SYMBOL`."""
    from idleonwikibot.core.extract.locate import parse

    tree = parse(f"({term});".encode())
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression" and b"KillroyBonuses" in (node.text or b""):
            named = term_name(node)
            if named is not None and named.startswith("RandomEvent("):
                return {named: BONUS_SYMBOL}
        stack.extend(node.children)
    raise RuleRefused(f"`{term[:80]}` calls no KillroyBonuses")
